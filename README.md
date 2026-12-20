# YT Local — Download music to your phone, backed up to Google Drive

A **personal-use** system: send a YouTube link from your phone to your own server; it downloads the audio, converts it to MP3 with its cover art, delivers it through a queue, and independently backs it up to your Google Drive. If you reinstall the app, you can **restore** all your music from Drive: the backend acts only as a bridge (streaming), without storing anything on disk.

> Only use this with content you have the right to download. Downloading YouTube videos may violate its Terms of Service, depending on the circumstances. This is not intended to provide a service to third parties.

## Table of Contents

1. [Overview](#1-overview)
2. [Architecture](#2-architecture)
3. [Detailed workflows](#3-detailed-workflows)
4. [Technology stack](#4-technology-stack)
5. [Repository structure](#5-repository-structure)
6. [Data model](#6-data-model)
7. [API](#7-api)
8. [Configuration (environment variables)](#8-configuration-environment-variables)
9. [Google Drive: obtaining credentials](#9-google-drive-obtaining-credentials)
10. [Deployment with Docker](#10-deployment-with-docker)
11. [Manual deployment (without Docker)](#11-manual-deployment-without-docker)
12. [Cloud deployment (Render and similar platforms)](#12-cloud-deployment-render-and-similar-platforms)
13. [Mobile app](#13-mobile-app)
14. [Tests](#14-tests)
15. [Operations and maintenance](#15-operations-and-maintenance)
16. [Troubleshooting](#16-troubleshooting)
17. [Security](#17-security)
18. [Limitations and next steps](#18-limitations-and-next-steps)

---

## 1. Overview

| I want to… | How it works |
|---|---|
| Send a link from my phone | `POST /api/v1/downloads` from the app |
| Have the server download and convert it | yt-dlp (in chunks) + ffmpeg → MP3 with embedded thumbnail |
| Receive the file even when my phone is offline | **Queue 1** in Redis: pending delivery per device (a *pull* model) |
| Keep a cloud backup | **Queue 2** in Redis + `backup-worker` → Google Drive |
| Avoid accumulating files on my PC | Local files are temporary and deleted automatically |
| Recover my music after reinstalling | “Restore from Drive”: Drive → backend (streaming) → app, 5 at a time |
| Organize songs | Groups (e.g. *J-Pop*) stored on the phone |

## 2. Architecture

```
┌─────────────────────────────┐                    ┌──────────────────────────────────────────────────────┐
│  PHONE (Expo / RN)          │                    │  SERVER (Docker Compose or manual processes)        │
│                             │                    │                                                      │
│  Add · Library ·            │── HTTP + API key ─▶│  api (FastAPI)                                       │
│  Groups · Settings          │                    │   ├─ download: yt-dlp in chunks ─▶ ffmpeg ─▶ MP3     │
│                             │◀── files ─────────│   ├─ QUEUE 1 (Redis): pending delivery to phone      │
│  Local state (AsyncStorage) │                    │   ├─ QUEUE 2 (Redis): backup to Drive                 │
│  Audio + cover art on disk  │                    │   └─ restore: Drive streaming → phone                │
└─────────────────────────────┘                    │                                                      │
                                                   │  backup-worker ── consumes QUEUE 2 ──▶ Google Drive  │
                                                   │  MongoDB  (minimal metadata)                         │
                                                   │  Redis    (queues, AOF enabled)                      │
                                                   └──────────────────────────────────────────────────────┘
```

Services in `docker-compose.yml`:

| Service | Image / source | Purpose |
|---|---|---|
| `api` | Project Dockerfile | REST API, downloads, delivery, restore |
| `backup-worker` | Same image | Uploads files to Drive by consuming queue 2 |
| `mongo` | `mongo:7` | Download records (metadata) |
| `redis` | `redis:7-alpine` | Reliable queues (with AOF persistence) |

Design principles:

- **Reliable Redis queues** (`app/queues/base.py`): an item moves atomically (`LMOVE`) from `pending` to `processing` and is removed only after `ack`. There are also `delayed` (retries with a delay) and `dead` (retry limit reached) queues. If a consumer crashes, its reserved item is returned to the queue.
- **Pull model:** the server cannot push to the phone, so the app polls (“I’m ready”) and acknowledges each received item.
- **Decoupling:** delivery to the phone and backup to Drive are independent; a Drive failure never blocks local delivery.
- **Layers:** routers → services → repository/queues/external clients; integrations (yt-dlp, ffmpeg, Drive, Mongo) are behind interfaces so they can be tested with fakes.

## 3. Detailed workflows

### 3.1 Download and delivery to the phone (queue 1)

1. The app sends `{url, device_id}` → the backend creates the record (`PENDING`) and responds with `202`.
2. In the background: yt-dlp downloads the audio in chunks (HTTP chunks + concurrent fragments) and the thumbnail; ffmpeg converts it to **MP3** (configurable bitrate) and embeds the cover art.
3. When it reaches `READY`, the file is enqueued in the device’s **delivery queue** (`ytdl:delivery:{device_id}:*`) and, if Drive is enabled, in the **backup queue**. These enqueue operations are independent.
4. When the phone connects, it calls `POST /devices/{id}/ready`: the backend reserves pending items and returns their details. The app downloads each file (`GET /downloads/{id}/file`) and acknowledges it with `POST /downloads/{id}/ack`.
5. If the `ack` does not arrive, the next `ready` call offers the item again. After `ack`, its status becomes `DELIVERED` and it is not sent again.

### 3.2 Google Drive backup (queue 2)

1. `backup-worker` takes items from `ytdl:backup:*` and uploads the file to the `GOOGLE_DRIVE_FOLDER_ID` folder (resumable chunked upload) with the name `{title} [{id8}].mp3`.
2. It saves `drive_file_id` in Mongo and marks the item as `UPLOADED`.
3. On failure, it retries with exponential backoff (`BACKUP_RETRY_BASE_SECONDS × 2^attempt`) up to `BACKUP_MAX_ATTEMPTS`; after that, it moves to `dead` and is marked `FAILED` (it can be retried with `POST /downloads/{id}/backup/retry`).

### 3.3 Local file cleanup

The `STORAGE_DIR` and `TMP_DIR` directories are used only for temporary storage. The `storage_cleaner` service deletes the local file when delivery is confirmed **and** the backup has been uploaded (or is disabled). If the backup is pending or failed, the file is kept because it would be the only copy.

### 3.4 Restore from Drive (the backend as a bridge)

1. The app calls `POST /devices/{id}/restore` with the IDs it already has.
2. The backend lists the Drive folder (metadata only), creates any missing records in Mongo, and builds a **restore queue** for the device.
3. Each `ready` call offers items up to a maximum of **5 unacknowledged items** (`RESTORE_BATCH_SIZE`): a sliding window.
4. When the app requests `GET /downloads/{id}/file`, the backend reads the file from Drive **as a stream** (supports `Range`) and forwards it to the phone. **Nothing is written to disk.**
5. The app acknowledges it with `ack` (freeing a slot) or reports a failure with `nack` (retry after a delay, up to `RESTORE_MAX_ATTEMPTS`).
6. Groups are not restored: they exist only on the phone, so restored items arrive as “No group.”

## 4. Technology stack

| Layer | Technology | Purpose |
|---|---|---|
| API | Python 3.12, FastAPI, Uvicorn, Pydantic v2 | REST, validation, HTTP errors |
| Database | MongoDB 7 + Beanie (ODM) + Motor | Download metadata |
| Queues | Redis 7 (AOF) + redis-py asyncio | Reliable delivery, backup, and restore queues |
| Downloading | yt-dlp | Chunked downloads |
| Conversion | ffmpeg | Audio → MP3 + ID3 cover art |
| Cloud | Google Drive API v3, google-auth, httpx | Uploads (official client) and streaming (httpx) |
| Containers | Docker, Docker Compose | Local orchestration |
| Testing | pytest, pytest-asyncio, fakeredis, httpx | Tests without real services |
| Mobile app | React Native + Expo SDK 54, TypeScript | Client |
| Navigation / state | React Navigation, Context + AsyncStorage | Screens and local persistence |
| Audio / files | expo-audio, expo-file-system | Playback and local storage |
| Builds | EAS Build | Android APKs |

## 5. Repository structure

```
ytbackend/
  app/
    main.py, container.py, db.py
    core/           config.py · errors.py
    domain/         models.py                  # Download entity and statuses
    repositories/   documents.py · downloads.py
    services/       downloader.py (yt-dlp) · processor.py (ffmpeg)
                    download_service.py · delivery_service.py (queue 1)
                    backup_service.py (queue 2) · restore_service.py
                    storage_cleaner.py
    queues/         base.py · delivery.py · backup.py
    backup/         drive.py                   # Drive upload, listing, and streaming
    workers/        backup_worker.py
    api/routers/    downloads.py · devices.py · health.py
    schemas/ · utils/
  scripts/get_refresh_token.py
  tests/
  Dockerfile · docker-compose.yml · requirements*.txt · .env.example

ytapp/
  App.tsx · app.json · eas.json
  src/
    api/client.ts          # REST client
    state/store.tsx        # Persistent global state
    services/              # sync.tsx · player.tsx · files.ts
    components/            # ui · SongRow · Pickers · MiniPlayer
    screens/               # Library · Add · Groups · GroupDetail · Settings
    navigation/
```

## 6. Data model

**MongoDB** (the `downloads` collection): metadata only. Fields include `id`, `title`, `device_id`, `status`, `delivery_status`, `backup_status`, `drive_file_id`, dates, and a short error message. Files are **not** stored in Mongo.

Statuses:

| Field | Values |
|---|---|
| `status` | `PENDING → DOWNLOADING → PROCESSING → READY` or `FAILED` |
| `delivery_status` | `NOT_READY → PENDING → DELIVERED` |
| `backup_status` | `DISABLED`, `QUEUED → UPLOADING → UPLOADED`, or `FAILED` |

**Redis** (`ytdl:` prefix): each queue uses the keys `…:pending`, `…:processing`, `…:delayed`, and `…:dead`.

| Queue | Scope |
|---|---|
| `ytdl:delivery:{device_id}` | Delivery, one per device |
| `ytdl:backup` | Drive backup, global |
| `ytdl:restore:{device_id}` | Restore, one per device (plus its status hash) |

## 7. API

All `/api/v1/*` routes require `X-API-Key` if you have defined `API_KEY`. Interactive documentation is available at `/docs`.

| Method and route | Description |
|---|---|
| `POST /api/v1/downloads` | Submit `{url, device_id}` (202) |
| `GET /api/v1/downloads` · `GET /api/v1/downloads/{id}` | List / retrieve |
| `GET /api/v1/downloads/{id}/file` | File (local or streamed from Drive, with `Range`) |
| `GET /api/v1/downloads/{id}/thumbnail` | Thumbnail |
| `POST /api/v1/devices/{device_id}/ready` | Reconnection signal: returns pending items |
| `POST /api/v1/downloads/{id}/ack` | Acknowledge receipt |
| `POST /api/v1/downloads/{id}/nack` | Report a failed download of a restored item |
| `POST /api/v1/downloads/{id}/backup/retry` | Retry the Drive backup |
| `POST /api/v1/devices/{device_id}/restore` | Start a restore (`have_ids` is optional) |
| `GET /api/v1/devices/{device_id}/restore` | Restore progress |
| `DELETE /api/v1/devices/{device_id}/restore` | Cancel a restore |
| `GET /health` | Service health |

Example:

```bash
curl -X POST http://localhost:8000/api/v1/downloads \
  -H "X-API-Key: YOUR_API_KEY" -H "Content-Type: application/json" \
  -d '{"url":"https://youtu.be/XXXXXXXXXXX","device_id":"my-phone"}'
```

## 8. Configuration (environment variables)

Copy `.env.example` to `.env`. **Do not commit it to any repository.**

| Variable | Description | Default |
|---|---|---|
| `API_KEY` | Key required by the API (`X-API-Key`). If empty, there is no authentication | empty |
| `MONGO_URI` / `MONGO_DB` | MongoDB connection | `mongodb://mongo:27017` / `ytdl` |
| `REDIS_URL` | Redis connection | `redis://redis:6379/0` |
| `STORAGE_DIR` / `TMP_DIR` | Temporary directories | `/data/storage` / `/data/tmp` |
| `MAX_CONCURRENT_DOWNLOADS` | Simultaneous downloads | `2` |
| `YTDLP_FORMAT` | yt-dlp format selector | `ba[ext=m4a]/ba/b` |
| `AUDIO_BITRATE_KBPS` | MP3 quality | `192` |
| `YTDLP_HTTP_CHUNK_SIZE` | Size of each chunk (bytes) | 10 MiB |
| `YTDLP_CONCURRENT_FRAGMENTS` | Concurrent fragments | `4` |
| `DELIVERY_BATCH_SIZE` | Maximum pending items per `ready` call | `20` |
| `ENABLE_DRIVE_BACKUP` | Enables backup and restore | `false` |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` / `GOOGLE_REFRESH_TOKEN` | OAuth2 credentials | — |
| `GOOGLE_DRIVE_FOLDER_ID` | Destination folder in Drive | — |
| `BACKUP_MAX_ATTEMPTS` / `BACKUP_RETRY_BASE_SECONDS` | Backup retries | `5` / `30` |
| `RESTORE_BATCH_SIZE` | Unacknowledged files at a time | `5` |
| `RESTORE_MAX_ATTEMPTS` | Retries per restored file | `3` |
| `MAX_DRIVE_STREAMS` | Simultaneous streams from Drive | `3` |
| `DRIVE_STREAM_CHUNK_KB` | Streaming chunk size | `1024` |

## 9. Google Drive: obtaining credentials

The server uses an OAuth2 **refresh token** (offline access). Generate it once on your PC; after that, the server refreshes access on its own, without a browser or redirect URL.

1. In [Google Cloud Console](https://console.cloud.google.com/), create a project and enable the **Google Drive API**.
2. In **Google Auth Platform**:
   - *Branding*: set the app name, support email, and contact email.
   - *Audience*: choose **External** and add your Gmail address as a test user.
   - *Data access*: add the `https://www.googleapis.com/auth/drive` scope.
3. Under *Clients*, create a **Desktop app** client and download the JSON file (`client_secret.json`).
4. Under *Audience*, click **Publish app** (switch to production) **before** generating the token. In *Testing* mode, the refresh token expires after 7 days.
5. On your PC, with a browser:
   ```bash
   pip install google-auth-oauthlib
   python scripts/get_refresh_token.py client_secret.json
   ```
   Authorize the app (you may see an unverified app warning: *Advanced → Go to app*). The script prints `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, and `GOOGLE_REFRESH_TOKEN`.
6. Create a folder in Drive and copy its ID (the part after `/folders/` in the URL).
7. Fill in `.env` and set `ENABLE_DRIVE_BACKUP=true`.

The full `drive` scope is used: with `drive.file`, Google may reject uploads to a folder the app did not create (404).

## 10. Deployment with Docker

Requirements: Docker Desktop (or Docker Engine + Compose v2).

```bash
cd ytbackend
cp .env.example .env          # Windows: copy .env.example .env
# edit .env (at least API_KEY; and Drive credentials if you use them)
docker compose up -d --build
```

Check:

```bash
docker compose ps
docker compose logs --tail=50 api backup-worker
curl http://localhost:8000/health        # {"status":"ok"}
```

For your phone to reach the server, use your PC’s **local IP address** (`ipconfig` on Windows; e.g. `http://192.168.1.50:8000`), with both devices on the same Wi-Fi network, and allow port 8000 through the firewall.

To update after changing code: `docker compose up -d --build` (recreates `api` and `backup-worker`; Mongo, Redis, and their data are left untouched).
If you only change `.env`: `docker compose up -d --force-recreate`.

Data is stored in **named volumes** (`mongo_data`, `redis_data`, `media`). They are removed by `docker compose down -v`, `docker volume rm/prune`, `docker system prune --volumes`, or when resetting Docker Desktop.

## 11. Manual deployment (without Docker)

Requirements: Python 3.12, ffmpeg on `PATH`, and accessible MongoDB 7 and Redis 7 (installed or managed).

```bash
cd ytbackend
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export MONGO_URI="mongodb://localhost:27017" REDIS_URL="redis://localhost:6379/0"
export STORAGE_DIR=./data/storage TMP_DIR=./data/tmp
# Windows (PowerShell): $env:MONGO_URI="..."; you can also put everything in a .env file
```

Run two processes (in separate terminals or as separate services):

```bash
# 1) API
uvicorn app.main:app --host 0.0.0.0 --port 8000

# 2) Backup worker (only if ENABLE_DRIVE_BACKUP=true)
python -m app.workers.backup_worker
```

Notes:
- Enable Redis persistence (`appendonly yes`) to avoid losing queues on restart.
- To run this as a service on Linux, create two systemd units (one per process) with `Restart=always`.
- The API and worker must share the same `STORAGE_DIR` (the worker reads the file prepared by the API).

## 12. Cloud deployment (Render and similar platforms)

**Google Auth is not an obstacle:** the refresh token is generated on your PC and stored as an environment variable, so the server does not need a redirect URL or browser. Just define `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REFRESH_TOKEN`, and `GOOGLE_DRIVE_FOLDER_ID` as secret environment variables for the service, with the Google app already published to production. Never commit `client_secret*.json` or `.env` to the repository.

The platform itself is the main deployment constraint (based on Render documentation at the time of writing; verify these details before choosing a plan):

| Topic | Implications |
|---|---|
| Ephemeral disk | Local files are lost when the service restarts, redeploys, or “sleeps.” An incomplete download is lost. Persistent disks are available only on paid plans. |
| Inactivity suspension | A free web service sleeps after 15 minutes without traffic and takes about a minute to wake up. |
| Worker | There is no free plan for *background workers*. Alternatives: a paid worker or running the consumer inside the API process. |
| Redis | The free Key Value plan is in-memory only: queues are **lost** on restart. Use a paid plan for reliable queues. |
| MongoDB | Render does not offer managed MongoDB; use MongoDB Atlas (a free tier is available) and provide its URI in `MONGO_URI`. |

Other considerations:
- **YouTube and data center IPs:** cloud providers often use IPs that YouTube is more likely to restrict or block than a home connection, so downloads may fail. This has not been verified for your specific case; test it before relying on it.
- **HTTPS:** in the cloud, the URL will be public and use HTTPS. Always define `API_KEY` and use `https://` in the app’s Settings.
- **Region and bandwidth:** restore streaming and deliveries consume the plan’s outbound bandwidth.

A typical Render setup: a *web service* (Docker, using the `Dockerfile`) for the API, a *background worker* (same Dockerfile, command `python -m app.workers.backup_worker`), a paid Key Value plan for Redis, and Atlas for Mongo. If your goal is inexpensive personal use, **keeping it on your PC (or on a small home server) is still the simplest and most reliable option**.

## 13. Mobile app

Requirements: Node.js LTS and Expo Go on your phone (or an APK).

```bash
cd ytapp
npm install
npx expo install --fix       # align versions with your SDK
npx expo start               # scan the QR code with Expo Go
```

In **Settings**, configure:
1. **Server URL**: `http://YOUR-PC-IP:8000` (in the cloud, `https://your-domain`).
2. **API key**: the same value as the backend’s `API_KEY`.
3. **Device ID**: keep it fixed. If you change it (or reinstall the app), the app will identify itself as a different device and will not see the previous device’s queue.
4. **Test connection** and **Save**.

Usage: *Add* (paste a link, choose/create a group, submit) → sync happens automatically (when opening, returning to the foreground, refreshing, or when a submitted item is ready) → *Library* (search, filter, play; long-press to select and group) → *Groups* → *Settings* → **Restore from Drive**.

Build the APK:

```bash
npm install -g eas-cli
eas login
eas build --platform android --profile preview
```

When finished, EAS provides a link/QR code to download the `.apk`. Let EAS manage the keystore: updates must be signed with the same key.

## 14. Tests

```bash
cd ytbackend
pip install -r requirements-dev.txt
pytest
```

Tests use `fakeredis`, an in-memory repository, and fakes for yt-dlp, ffmpeg, and Drive: they do not need Mongo, Redis, ffmpeg, or real credentials. They cover queues, delivery, backup and retries, restore, disk cleanup, and compatibility with older Mongo documents. In the app, run `npx tsc --noEmit`.

## 15. Operations and maintenance

| Task | Command |
|---|---|
| Check status | `docker compose ps` |
| Live logs | `docker compose logs -f api backup-worker` |
| Restart a service | `docker compose restart api` |
| View Redis queues | `docker compose exec redis redis-cli --scan --pattern "ytdl:*"` |
| Cancel a stuck restore | `DELETE /api/v1/devices/{id}/restore` |
| Check for remaining files | `docker compose exec api sh -c "find /data -type f"` |
| Update yt-dlp | `docker compose build --no-cache && docker compose up -d` |

Avoid `FLUSHALL` in Redis: it would also delete pending deliveries.

## 16. Troubleshooting

| Symptom | Cause and solution |
|---|---|
| `api` and `backup-worker` restart with `TypeError: 'function' object is not subscriptable` | `from __future__ import annotations` is missing from `app/repositories/downloads.py` (the `list` method shadows Python’s `list`). |
| Restore: `GET /file` returns 500 with `TypeError: 'NoneType' object is not callable` in `drive.py` | `creds.refresh(None)`: it should be `creds.refresh(Request())` with `from google.auth.transport.requests import Request`. |
| “The item is not reserved in a restore” | This is the `nack` error and often hides an earlier error (check the `api` log). It can also happen if the record has a different `device_id` from the one doing the restore. |
| Google: *Error 403 access_denied* | The app is in *Testing* and your email is not a test user, or the app has not been published. |
| Drive stops working after a week (`invalid_grant`) | The token was generated while the app was in *Testing*: publish the app and generate a new token. |
| Drive: 404 on upload | `GOOGLE_DRIVE_FOLDER_ID` is incorrect or the folder belongs to another account. |
| The app cannot connect | Same network, correct IP (not `localhost`), port 8000 open, and matching API keys on both sides. |
| YouTube downloads fail | Update yt-dlp; in the cloud, the IP may be blocked. |
| `npm install` fails with `ECONNRESET` or `EPERM` | Unstable network or locked folder (OneDrive/antivirus): delete `node_modules` and `package-lock.json`, then retry, preferably outside `Documents`. |
| `Cannot find module 'babel-preset-expo'` | Delete `babel.config.js` or run `npx expo install babel-preset-expo`. |
| `Unable to resolve "expo/internal/bundle-origin"` | Run `npx expo install expo@^54`, `npx expo install --fix`, then `npx expo start -c`. |

## 17. Security

- Always define `API_KEY`; do not expose the backend to the Internet without HTTPS and a reverse proxy.
- `.env`, `client_secret*.json`, and the refresh token are equivalent to a password for your Drive. Add `.env` and `client_secret*.json` to `.gitignore` and check before every `git push`. If you ever share them by mistake, create a new client secret in Google Cloud and generate another refresh token.
- Logs must not contain tokens; review anything you paste when asking for help.
- The `drive` scope grants access to your entire Drive. To limit access, use a Google account dedicated to this backup.

## 18. Limitations and next steps

- Sync only runs while the app is open or when it returns to the foreground; there are no push notifications.
- Audio does not keep playing when the screen is locked (background mode still needs to be configured).
- Groups exist only on the phone and are not restored from Drive.
- Queues are tied to one phone: changing the device ID leaves orphaned queues (they can be cancelled with `DELETE …/restore`).
- Restore depends on the PC being on and on Drive and Wi-Fi speeds.
- Ideas: store groups in Drive or the backend, purge queues when changing devices, add push notifications (FCM), add a “Share to app” action from YouTube, and add Dropbox as a second backup destination.
