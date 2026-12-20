**English** | [Español](README.es.md)

# CodeRun

**CodeRun** is a real-time competitive coding game. You get Python problems, write the solution in an in-browser editor, and the server runs your code inside a locked-down Docker sandbox to decide whether it passes. Two ways to play:

- **Solo (5 minutes):** solve as many problems as you can before the timer runs out.
- **1v1 duel (real time):** invite a friend with a link. You both get the same problem; the first to pass every test case scores a point, and the first to 10 wins.

> The server is the only source of truth for scores: test cases never reach the browser, the clock runs on the server, and code is always judged in the sandbox.

---

## Table of contents

1. [Features](#1-features)
2. [Tech stack](#2-tech-stack)
3. [Architecture](#3-architecture)
4. [Project structure](#4-project-structure)
5. [Quick start with Docker](#5-quick-start-with-docker)
6. [Local development (without Docker for the app)](#6-local-development-without-docker-for-the-app)
7. [Configuration reference](#7-configuration-reference)
8. [Using the app](#8-using-the-app)
9. [API reference](#9-api-reference)
10. [Testing](#10-testing)
11. [Deployment](#11-deployment)
12. [Security](#12-security)
13. [Troubleshooting](#13-troubleshooting)
14. [Upgrading from older versions](#14-upgrading-from-older-versions)

---

## 1. Features

- **179 Python challenges** (math, strings, lists, matrices, logic) loaded automatically. Expected outputs of the newer ones are computed by running a reference solution, so they are never hand-written.
- **Solo mode** with a server-side 5-minute clock, a live console, and an end-of-match summary (solved, attempts, accuracy, duration, list of solved problems) with *Play again* / *Back to menu*.
- **1v1 duels** over WebSockets with Redis Pub/Sub: invite link, waiting room, live scoreboard (0–10), opponent status, automatic problem rotation, reconnection with a grace period, surrender, and a victory/defeat/draw screen. Results are saved to history.
- **Secure code execution:** every submission runs in an ephemeral container with no network, read-only filesystem, non-root user, dropped capabilities, and CPU / memory / process / time limits.
- **Google sign-in** (OAuth popup flow) with short-lived JWTs and token revocation on logout.
- **English / Spanish UI** with a language switcher (global state in Zustand, texts in `src/data_text/`).
- **Cyberpunk look:** Matrix rain background, `motion` animations, Tailwind + `cybercore-css`.
- **Debug mode:** 30-second matches and a *Skip* button to test quickly.

---

## 2. Tech stack

### Frontend

| Technology | Role |
|---|---|
| React 19 | UI |
| Vite 7 | Dev server and bundler |
| Tailwind CSS 3 + `cybercore-css` | Styling and cyberpunk components |
| `motion` 12 | Animations and page transitions |
| Zustand 5 | Global state (language, duel state) |
| React Router 7 | Routing (protected routes, invite-link redirects) |
| Monaco Editor (`@monaco-editor/react`) | Code editor |
| Axios | HTTP client (auth header + 401 handling) |
| `@react-oauth/google` | Google sign-in popup |
| Fontsource (Orbitron, Share Tech Mono) | Self-hosted fonts |
| Node's built-in test runner | Frontend unit tests |

### Backend

| Technology | Role |
|---|---|
| Python 3.12 | Runtime |
| FastAPI + Uvicorn | REST API and WebSockets |
| SQLModel / SQLAlchemy 2 + PyMySQL | ORM and MySQL driver |
| python-jose | JWT |
| httpx | Google OAuth token exchange |
| Docker SDK for Python | Starts the sandbox containers |
| redis-py (asyncio) | Live duel state and Pub/Sub |
| Pytest | Tests |

### Data and infrastructure

| Technology | Role |
|---|---|
| MySQL 8.4 | Users, solo matches, duel results, challenges |
| Redis 7 | Volatile state of active duels + Pub/Sub events |
| Docker + Docker Compose | Packaging, orchestration, and the code sandbox (`python:3.11-slim`) |
| `tecnativa/docker-socket-proxy` | Limits what the API may do with the Docker daemon |
| nginx (unprivileged) | Serves the built frontend in the container |

---

## 3. Architecture

```
┌──────────────────────────┐
│  Browser (React SPA)     │
│  Monaco · Zustand · motion│
└────────────┬─────────────┘
             │ HTTPS REST + WebSocket
             ▼
┌──────────────────────────┐        ┌───────────────┐
│  FastAPI (Uvicorn)       │───────►│  MySQL 8      │  users, matches, duel results, challenges
│  auth · game · duels     │        └───────────────┘
│                          │        ┌───────────────┐
│                          │───────►│  Redis 7      │  live duel state + Pub/Sub
└────────────┬─────────────┘        └───────────────┘
             │ Docker API (via docker-socket-proxy)
             ▼
┌──────────────────────────┐
│  Sandbox container       │  one per submission: no network, read-only,
│  python:3.11-slim        │  non-root, CPU/RAM/PID/time limits
└──────────────────────────┘
```

**How a submission is judged**

1. The client sends only `{problem_id, code}` (solo) or `{code}` (duel). It never sends test cases or scores.
2. The server loads the test cases from MySQL and starts a sandbox container. The container receives the code and the *inputs* only, never the expected outputs.
3. A small harness inside the container calls your function with each input and prints the results after a random per-run marker.
4. The server compares the results with the expected outputs (strict types, tolerance for floats) and replies. Wrong-answer messages show your input and what you returned, never the expected value.

**Solo match flow:** `WS /game/match` → first message `{"type":"auth","token":...}` → server replies `ready` and starts **its own** 5-minute clock → submissions → on time-up the server stores the score and sends `time_up`. Leaving early saves nothing.

**1v1 duel flow:** see [Using the app → 1v1 duels](#81-1v1-duels). Redis holds the live state; every WebSocket subscribes to its room's channel, so it works with several API instances. Only the final result goes to MySQL.

---

## 4. Project structure

```
coderun/
├── docker-compose.yml        # db + redis + docker-proxy + sandbox image + backend + frontend
├── .env.example              # variables for Docker Compose
├── README.md / README.es.md
├── backend/
│   ├── main.py               # app, CORS, lifespan (tables + seed)
│   ├── config.py             # all settings, read from environment / backend/.env
│   ├── routers/              # auth, game (solo), matches, user, duels (1v1)
│   ├── duel/                 # 1v1 logic: service, Redis store, Pub/Sub bus, repositories
│   ├── security/             # JWT + Google OAuth
│   ├── utils/                # code_runner (sandbox + harness), parse
│   ├── models/               # tables and API schemas
│   ├── db/                   # connection, seed, problems.json
│   ├── scripts/              # challenge generator
│   ├── test/                 # pytest suite (fake Redis, local executor)
│   └── Dockerfile
└── frontend/code/            # Vite + React app
    ├── src/views/            # login, home, loading, game, history, duel lobby/room
    ├── src/components/       # shared UI (+ components/duel/)
    ├── src/data_text/        # translations (en.js, es.js)
    ├── src/store/            # Zustand stores and the duel reducer
    ├── src/api/              # axios client and API modules
    ├── Dockerfile · nginx.conf
    └── .env.example
```

---

## 5. Quick start with Docker

This is the recommended way to run the whole stack.

### Prerequisites

- Docker Engine / Docker Desktop with **Compose v2** (`docker compose version`).
- A Google account to create OAuth credentials (free).
- Free ports **3000** (frontend) and **8000** (API).

### Step 1: get the code and create your `.env`

```bash
cd coderun
cp .env.example .env          # Windows cmd: copy .env.example .env
```

Fill in these values in `.env` (repository root):

| Variable | How to get it |
|---|---|
| `JWT_SECRET_KEY` | `openssl rand -hex 32` or `python -c "import secrets; print(secrets.token_hex(32))"` (≥ 32 characters) |
| `DB_PASSWORD` | `openssl rand -hex 24` |
| `DB_ROOT_PASSWORD` | `openssl rand -hex 24` (different from the previous one) |
| `REDIS_PASSWORD` | `openssl rand -hex 24` |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | next step |

> Use **hex-only** passwords. Characters such as `$`, `#`, quotes, or spaces can be misread in `.env` files and URLs.

### Step 2: create Google OAuth credentials

1. Open [Google Cloud Console → APIs & Services → Credentials](https://console.cloud.google.com/apis/credentials).
2. Configure the **OAuth consent screen** if asked. While the app is in *Testing*, add your Google accounts as **test users**.
3. **Create credentials → OAuth client ID → Web application**.
4. Under **Authorized JavaScript origins** add `http://localhost:3000`.
5. Copy the **Client ID** and **Client secret** into `.env`.

The app uses the popup flow, so the redirect value is `postmessage` and no redirect URI needs to be registered.

### Step 3: start everything

```bash
docker compose up --build
```

The first run downloads images (MySQL, Redis, `python:3.11-slim` for the sandbox), builds the frontend, creates the tables, and loads the 179 challenges. It is ready when the backend log shows `Application startup complete`.

| Service | URL |
|---|---|
| App | http://localhost:3000 |
| API | http://localhost:8000 (`/docs` only when `APP_ENV=development`) |

### Everyday commands

```bash
docker compose up -d                 # start in the background
docker compose ps                    # status and health
docker compose logs -f backend       # follow API logs
docker compose restart backend       # restart one service
docker compose up -d --build frontend   # rebuild after changing VITE_* variables
docker compose down                  # stop (keeps the database)
docker compose down -v               # stop AND delete the database volume
```

> `VITE_*` variables are baked into the frontend **at build time**. After changing `VITE_API_URL` or `GOOGLE_CLIENT_ID`, rebuild with `docker compose up -d --build`.

> Changing `DB_USER`, `DB_PASSWORD`, or `DB_ROOT_PASSWORD` after the database was first created **does not update MySQL**. Recreate the volume with `docker compose down -v` (this deletes users and history).

---

## 6. Local development (without Docker for the app)

Run the backend and frontend directly on your machine for fast reloads. You still need **MySQL**, **Redis** (only used by the 1v1 mode), and a **Docker daemon** (the sandbox always uses Docker).

### Prerequisites

- Python 3.12, Node.js 22 (Vite 7 needs ≥ 20.19 or ≥ 22.12), MySQL 8, Redis 7, Docker.

### Database and Redis

```bash
# MySQL: create the database (the API creates the tables itself)
mysql -uroot -p -e "CREATE DATABASE coderun CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Redis with a password (quick option with Docker)
docker run -d --name coderun-redis -p 6379:6379 redis:7-alpine \
  redis-server --requirepass "change-me" --save "" --appendonly no

# Sandbox image
docker pull python:3.11-slim
```

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env                 # then edit it (see below)
uvicorn main:app --reload --port 8000
```

Minimum `backend/.env`:

```ini
APP_ENV=development
JWT_SECRET_KEY=<at least 32 characters>
GOOGLE_CLIENT_ID=<your client id>
GOOGLE_CLIENT_SECRET=<your client secret>
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=<your mysql password>
REDIS_PASSWORD=change-me
```

### Frontend

```bash
cd frontend/code
cp .env.example .env                 # set VITE_GOOGLE_CLIENT_ID
npm install
npm run dev                          # http://localhost:3000
```

---

## 7. Configuration reference

### 7.1 Root `.env` (Docker Compose)

Required: `JWT_SECRET_KEY`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`, `REDIS_PASSWORD`. Compose refuses to start if one is missing.

| Variable | Default | Description |
|---|---|---|
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | – | Google OAuth credentials (the ID is also used to build the frontend) |
| `APP_ENV` | `production` | `production` hides `/docs` |
| `DB_NAME`, `DB_USER` | `coderun` | MySQL database and user |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed browser origins, comma-separated |
| `ALLOWED_REDIRECT_URIS` | `postmessage,http://localhost:3000` | `redirect_uri` values accepted at login |
| `VITE_API_URL` | `http://localhost:8000` | API URL **as the browser sees it** (build-time) |
| `VITE_GOOGLE_REDIRECT_URI` | `postmessage` | Google redirect value (build-time) |
| `SANDBOX_IMAGE` | `python:3.11-slim` | Image used to run submissions |
| `DUEL_TARGET_SCORE` | `10` | Points needed to win a duel |
| `DUEL_TIME_LIMIT_SECONDS` | `900` | Duel time limit |
| `DUEL_RECONNECT_GRACE_SECONDS` | `30` | Time to reconnect before losing by disconnection |
| `DEBUG_MODE` | `false` | 30 s matches + skip button. **Never in production** |

> Compose forwards **only** the variables listed above to the backend. To change any other backend setting from section 7.2, add it under `backend → environment` in `docker-compose.yml`.

### 7.2 Backend variables (`backend/.env` or process environment)

| Variable | Default | Description |
|---|---|---|
| `APP_ENV` | `development` | `production` disables `/docs` and `/openapi.json` |
| `JWT_SECRET_KEY` | – (required) | JWT signing key, ≥ 32 characters |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `1440` | Token lifetime (24 h) |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | – | OAuth credentials (login returns 503 if missing) |
| `ALLOWED_REDIRECT_URIS` | `postmessage,http://localhost:3000,http://localhost:5173` | Accepted `redirect_uri` values |
| `CORS_ORIGINS` | `http://localhost:3000,http://localhost:5173` | Allowed browser origins |
| `DATABASE_URL` | – | Full SQLAlchemy URL (overrides the `DB_*` variables) |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | `127.0.0.1`, `3306`, `coderun`, `root`, – | MySQL connection |
| `SEED_PROBLEMS` | `true` | Sync `db/problems.json` into the database at startup |
| `SQL_ECHO` | `false` | Log every SQL statement |
| `REDIS_URL` | – | Full URL (overrides the `REDIS_*` variables) |
| `REDIS_HOST`, `REDIS_PORT`, `REDIS_PASSWORD`, `REDIS_DB` | `127.0.0.1`, `6379`, –, `0` | Redis connection |
| `MATCH_DURATION_SECONDS` | `300` | Solo match length |
| `MATCH_GRACE_SECONDS` | `2` | Latency tolerance at the end of a solo match |
| `SUBMIT_COOLDOWN_SECONDS` | `1` | Minimum time between solo submissions |
| `WS_AUTH_TIMEOUT_SECONDS` | `5` | Time to send the `auth` message after connecting |
| `MAX_CODE_LENGTH` | `5000` | Max characters per submission |
| `DEBUG_MODE` | `false` | Debug mode |
| `DEBUG_MATCH_DURATION_SECONDS` | `30` | Solo match length in debug mode |
| `DUEL_TARGET_SCORE` | `10` | Points to win |
| `DUEL_TIME_LIMIT_SECONDS` | `900` | Duel time limit |
| `DUEL_COUNTDOWN_SECONDS` | `3` | Countdown before the first problem |
| `DUEL_RECONNECT_GRACE_SECONDS` | `30` | Reconnection grace period |
| `DUEL_INVITE_TTL_SECONDS` | `1800` | Lifetime of an unused invitation |
| `DUEL_STATE_TTL_SECONDS` | `7200` | Lifetime of a duel's state in Redis |
| `DUEL_SUBMIT_COOLDOWN_SECONDS` | `2` | Minimum time between duel submissions |
| `SANDBOX_IMAGE` | `python:3.11-slim` | Sandbox image |
| `SANDBOX_TIMEOUT_SECONDS` | `10` | Per-submission time limit |
| `SANDBOX_MEMORY` | `128m` | Memory limit (swap disabled) |
| `SANDBOX_CPUS` | `0.5` | CPU limit |
| `SANDBOX_PIDS_LIMIT` | `64` | Process limit |
| `MAX_CONCURRENT_RUNS` | `4` | Concurrent sandbox runs per API instance |

### 7.3 Frontend variables (`frontend/code/.env`, build-time)

| Variable | Default | Description |
|---|---|---|
| `VITE_API_URL` | `http://localhost:8000` | API base URL. The WebSocket URL is derived from it (`http` → `ws`, `https` → `wss`) |
| `VITE_GOOGLE_CLIENT_ID` | – | Google OAuth client ID |
| `VITE_GOOGLE_REDIRECT_URI` | `postmessage` | Must be listed in the backend's `ALLOWED_REDIRECT_URIS` |

These values are public (they end up in the JavaScript bundle). Never put secrets in `VITE_*` variables.

---

## 8. Using the app

### 8.1 1v1 duels

1. **Player A:** *1v1 duel → Create duel* → copy the invite link (`/duel/CODE`) or the 8-character code.
2. **Player B:** open the link, sign in (you return to the link after login), and press *Join duel*.
3. **Player A** presses *Start* (enabled once the opponent is connected). A 3-second countdown begins.
4. Both players see **the same problem**. The first to pass **every test case** gets 1 point. Both are notified instantly and receive a **different** problem (never repeated within the match).
5. The duel ends when someone reaches the target score (10), when time runs out (more points wins; equal points is a draw), when someone surrenders, or when someone stays disconnected too long. The result is saved to the history.

**Disconnections.** The browser reconnects automatically with increasing delays and receives a full snapshot of the duel, so you continue where you left off. If a player is gone for more than `DUEL_RECONNECT_GRACE_SECONDS` (30 s) they lose by disconnection. Opening the duel in a second tab moves the session to the newest tab. If both players disconnect, the duel is not saved (its Redis state expires).

**Live opponent status.** You see whether your opponent is online, running tests, failed an attempt, or solved the problem — never their code.

### 8.2 Solo mode

Press *Start game*. The server starts its own 5-minute clock; the on-screen timer is only a display. Press *Run* to judge your code. When the time is up, a summary modal shows your results with *Play again* and *Back to menu*. *End match* abandons the run and nothing is saved.

### 8.3 Debug mode

Set `DEBUG_MODE=true` (backend) and restart the API:

- solo matches last **30 seconds** (`DEBUG_MATCH_DURATION_SECONDS`);
- a **Skip** button appears to jump to the next problem without scoring;
- a *DEBUG MODE* badge is shown.

The server decides: it sends `debug: true` in the `ready` message, and rejects `skip` messages when debug mode is off. Never enable it in production (a warning is logged if `APP_ENV=production`).

### 8.4 Language

Use the **ES | EN** switcher in the header. The choice is saved in `localStorage`; the first visit uses your browser language. Translations live in `frontend/code/src/data_text/`. To add a language, copy `en.js`, translate it, and register it in `index.js` (`TEXTS` and `LANGUAGES`). Challenge titles and descriptions come from the database and are in English.

### 8.5 Challenges

Challenges live in `backend/db/problems.json` and are synced to the database at startup (new ones are inserted, changed ones are updated; matched by title).

Test case convention: for a function with **one** parameter, `input` is that argument (even if it is a list); with **several**, `input` is the list of arguments.

To add challenges, edit the files in `backend/scripts/` (each challenge is defined with a Python reference solution; expected outputs are computed from it) and regenerate:

```bash
cd backend
python scripts/generate_problems.py     # rewrites db/problems.json and db/inserts.sql
```

---

## 9. API reference

Interactive docs are available at `/docs` when `APP_ENV=development`. All endpoints except `/health` and `POST /auth/google` require `Authorization: Bearer <token>`.

### REST

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Liveness check |
| `POST` | `/auth/google` | Exchange a Google auth code for a CodeRun JWT |
| `POST` | `/auth/logout` | Revoke the current token |
| `GET` | `/users/` | Current user |
| `GET` | `/matches/` | Your solo match history |
| `GET` | `/game/problems?limit=10&exclude=1,2` | Random challenges (test cases are never included) |
| `POST` | `/duels` | Create a duel room → `{code}` |
| `GET` | `/duels/config` | Current duel rules |
| `GET` | `/duels/history` | Your finished duels |
| `GET` | `/duels/{code}` | Validate an invitation (status, host, your role, can you join) |
| `POST` | `/duels/{code}/join` | Take the guest seat (409 if full or already started) |

### WebSocket: solo (`/game/match`)

The first message must be `{"type":"auth","token":"<jwt>"}` (the token is never put in the URL).

| Direction | Messages |
|---|---|
| Client → server | `auth`, `submit_code {data:{problem_id, code}}`, `skip` (debug only) |
| Server → client | `ready {duration, debug}`, `success` / `error {code, params, message, output, solved}`, `skipped`, `time_up {solved}` |

### WebSocket: duel (`/duels/{code}/ws`)

| Direction | Messages |
|---|---|
| Client → server | `auth`, `start` (host only), `submit {data:{code}}`, `forfeit` |
| Server → everyone (via Redis Pub/Sub) | `player_joined`, `presence`, `match_started`, `submission {user_id, status}`, `point {user_id, scores}`, `new_problem`, `match_over` |
| Server → only you | `state` (full snapshot on connect/reconnect), `result` (sandbox output), `error {code}` |

Server messages carry a stable `code` (+ `params`) so the UI can translate them.

### Redis keys (duel)

All keys live under `coderun:duel:{code}:` and have a TTL.

| Key | Type | Purpose |
|---|---|---|
| `meta` | hash | status, players, round, active problem, `starts_at`, `deadline`, result |
| `scores`, `attempts` | hash | points and submissions per player |
| `used`, `history` | set, list | problems already played, round-by-round summary |
| `round:{n}:winner` | string (`SET NX`) | decides who solved the round first (atomic) |
| `started`, `final` | string (`SET NX`) | run-once guards for start and finish |
| `presence:{uid}`, `absent:{uid}` | string | live connection heartbeat, time since absent |
| `cooldown:{uid}`, `inflight:{uid}` | string | rate limit and one evaluation at a time |
| channel `events` | Pub/Sub | room events for every API instance |

---

## 10. Testing

```bash
# Backend (no MySQL, Redis, or Docker needed: SQLite in memory, a fake Redis, and a local runner)
cd backend
pip install -r requirements-dev.txt
pytest

# Frontend (Node's built-in test runner, no dependencies)
cd frontend/code
npm test
```

The backend suite covers authentication, solo matches, the code runner (wrong answers, timeouts, forged output), the challenge data, the 1v1 service (first-solver atomicity, problem rotation, time limit, disconnection and reconnection), and REST/WebSocket integration for two players.

---

## 11. Deployment

You need a public hostname with **HTTPS** (Google sign-in and the clipboard API require a secure context outside `localhost`) and a host where Docker is available for the sandbox. The examples use `app.example.com` (frontend) and `api.example.com` (API).

### 11.1 Docker Compose on a single host (recommended)

1. **Copy the project** to the server and create `.env` with strong secrets (see [Quick start](#5-quick-start-with-docker)). Set production values:

   ```ini
   APP_ENV=production
   DEBUG_MODE=false
   CORS_ORIGINS=https://app.example.com
   ALLOWED_REDIRECT_URIS=postmessage,https://app.example.com
   VITE_API_URL=https://api.example.com
   ```

2. **Google Cloud:** add `https://app.example.com` to *Authorized JavaScript origins*.

3. **Publish the ports on localhost only**, so only the reverse proxy can reach them. In `docker-compose.yml`:

   ```yaml
   backend:
     ports: ["127.0.0.1:8000:8000"]
   frontend:
     ports: ["127.0.0.1:3000:8080"]
   ```

4. **Start:** `docker compose up -d --build`.

5. **Reverse proxy with automatic HTTPS.** With [Caddy](https://caddyserver.com) (WebSockets work out of the box):

   ```
   app.example.com {
       reverse_proxy 127.0.0.1:3000
   }
   api.example.com {
       reverse_proxy 127.0.0.1:8000
   }
   ```

6. **Check:** `curl https://api.example.com/health` → `{"status":"ok"}`, then open `https://app.example.com`.

**Updating:** pull the new code and run `docker compose up -d --build`. The API creates new tables and syncs the challenges on startup.

**Backups (MySQL):**

```bash
docker compose exec db sh -c 'mysqldump -uroot -p"$MYSQL_ROOT_PASSWORD" coderun' > backup.sql
# restore
docker compose exec -T db sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" coderun' < backup.sql
```

(In PowerShell, `>` writes UTF-16; use Git Bash / WSL, or pipe through `Out-File -Encoding utf8`.) Redis needs no backup: it only holds duels in progress.

### 11.2 Manual deployment (no Docker for the app)

Run the API as a system service and serve the built frontend with nginx. **Docker is still required** for the sandbox.

**1. Install:** Python 3.12, Node 22, MySQL 8, Redis 7, nginx, Docker Engine.

**2. MySQL**

```sql
CREATE DATABASE coderun CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'coderun'@'localhost' IDENTIFIED BY '<strong password>';
GRANT ALL PRIVILEGES ON coderun.* TO 'coderun'@'localhost';
```

**3. Redis:** in `redis.conf` set `bind 127.0.0.1`, `requirepass <strong password>`, `save ""`, and `appendonly no`.

**4. Sandbox image:** `docker pull python:3.11-slim`.

**5. Backend**

```bash
sudo useradd --system --create-home --shell /usr/sbin/nologin coderun
sudo usermod -aG docker coderun           # see the security note below
cd /opt/coderun/backend
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Create `/opt/coderun/backend/.env` (the app reads this file itself):

```ini
APP_ENV=production
JWT_SECRET_KEY=<at least 32 random characters>
GOOGLE_CLIENT_ID=<...>
GOOGLE_CLIENT_SECRET=<...>
DB_HOST=127.0.0.1
DB_NAME=coderun
DB_USER=coderun
DB_PASSWORD=<...>
REDIS_PASSWORD=<...>
CORS_ORIGINS=https://app.example.com
ALLOWED_REDIRECT_URIS=postmessage,https://app.example.com
```

`/etc/systemd/system/coderun.service`:

```ini
[Unit]
Description=CodeRun API
After=network.target mysql.service redis-server.service docker.service

[Service]
User=coderun
WorkingDirectory=/opt/coderun/backend
ExecStart=/opt/coderun/backend/.venv/bin/uvicorn main:app --host 127.0.0.1 --port 8000 --ws-max-size 65536 --proxy-headers
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now coderun
sudo journalctl -u coderun -f             # logs
```

> **Security note:** membership in the `docker` group is equivalent to root on that machine. For anything public, run the sandbox on a separate host (point `DOCKER_HOST` to it) or put a socket proxy in front of the daemon, as the Compose setup does.

**6. Frontend**

```bash
cd frontend/code
npm ci            # or: npm install
VITE_API_URL=https://api.example.com VITE_GOOGLE_CLIENT_ID=<client id> npm run build
sudo mkdir -p /var/www/coderun && sudo rsync -a --delete dist/ /var/www/coderun/
```

(PowerShell: `$env:VITE_API_URL="https://api.example.com"; npm run build`.)

**7. nginx** (`/etc/nginx/conf.d/coderun.conf`)

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 80;
    server_name app.example.com;
    root /var/www/coderun;
    index index.html;

    location /assets/ {
        try_files $uri =404;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
    location / {
        try_files $uri /index.html;          # single-page app fallback
        add_header Cache-Control "no-cache";
    }
}

server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Upgrade $http_upgrade;       # WebSockets
        proxy_set_header Connection $connection_upgrade;
        proxy_read_timeout 3600s;
    }
}
```

**8. HTTPS:** `sudo certbot --nginx -d app.example.com -d api.example.com`

### 11.3 Running several API instances

Duel state and events live in Redis, so you can run multiple API instances behind a load balancer without sticky sessions. Be aware that these are kept **per instance** (in memory): the list of revoked tokens (a token revoked on logout may still work on another instance until it expires) and the "one solo match per user" rule.

### 11.4 Production checklist

- [ ] Strong, unique values for `JWT_SECRET_KEY`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`, `REDIS_PASSWORD`; `.env` is not in version control.
- [ ] `APP_ENV=production` and `DEBUG_MODE=false`.
- [ ] HTTPS everywhere; `CORS_ORIGINS`, `ALLOWED_REDIRECT_URIS`, and the Google origins use the real `https://` URLs.
- [ ] MySQL and Redis are not exposed to the internet; ports 8000/3000 bound to localhost behind the proxy.
- [ ] Sandbox host isolated (or socket proxy in place); `SANDBOX_*` limits reviewed.
- [ ] MySQL backups scheduled.

---

## 12. Security

- **No secrets in code:** everything comes from environment variables; `.env` is git-ignored.
- **Server-side scoring:** test cases, the clock, and scores live on the server. The 1v1 point is decided atomically in Redis (`SET NX`), never by the client.
- **Sandbox:** ephemeral container, `network none`, read-only filesystem, user `nobody`, all capabilities dropped, `no-new-privileges`, memory (no swap), CPU, process, and time limits, and a cap on concurrent runs. Code is passed through environment variables (no host folders are mounted) and the container never receives the expected outputs.
- **Docker access:** in Compose the API does not mount the Docker socket; it goes through `docker-socket-proxy`, which only allows the `containers` part of the API.
- **Auth:** 24-hour JWTs with a `jti`, logout revokes the token, Google accounts must have a verified email, and `redirect_uri` is allow-listed. WebSocket tokens are sent in the first message, not in the URL.
- **Abuse limits:** one solo match per user at a time, submission cooldowns, a code-length cap, WebSocket message size cap, rate-limited duel creation, and a single evaluation in flight per duel player.
- **Network:** CORS restricted to configured origins, no credentials; `/docs` hidden in production; MySQL and Redis only on an internal Docker network; Redis protected by a password.

**Known limitations**

- The JWT is stored in `localStorage`, so an XSS bug would expose it. HttpOnly cookies are a more robust alternative.
- Revoked tokens are kept in memory (lost on restart, not shared between instances).
- `docker-socket-proxy` reduces, but does not eliminate, the risk of giving an application access to Docker. Isolate the sandbox host for public deployments.
- Redis Pub/Sub is at-most-once: a client that misses an event recovers through the reconnection snapshot.
- If an API instance dies in the milliseconds between recording a duel point and moving to the next problem, that round may not advance.
- Monaco Editor loads from the jsDelivr CDN; strict CSP or offline use requires bundling it locally.

---

## 13. Troubleshooting

Start with `docker compose ps` and `docker compose logs --tail=50 <service>`.

### Startup and Docker

| Symptom | Cause and fix |
|---|---|
| `required variable DB_PASSWORD is missing` (or `Define DB_PASSWORD en .env`) | The root `.env` is missing a required value. Fill `JWT_SECRET_KEY`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`, and `REDIS_PASSWORD` in the `.env` **at the repository root** (not `backend/.env`). |
| `Bind for 0.0.0.0:8000 failed: port is already allocated` | Another program or container uses that port. Find it: `docker ps --filter "publish=8000"`, `lsof -i :8000` (Linux/macOS) or `netstat -ano \| findstr :8000` (Windows). Stop it, or change the left side of the mapping in `docker-compose.yml` (e.g. `"8001:8000"`). If you change the API port, set `VITE_API_URL` accordingly and rebuild the frontend. If you change the frontend port, also update `CORS_ORIGINS`, `ALLOWED_REDIRECT_URIS`, and the Google origin. |
| Backend restarts in a loop with `(1045, "Access denied for user 'coderun'...")` | The MySQL volume was created with different credentials (MySQL only applies `DB_USER`/`DB_PASSWORD` the first time). Easiest fix in development: `docker compose down -v` then `docker compose up --build` (**deletes the database**). To keep the data, run `ALTER USER 'coderun'@'%' IDENTIFIED BY '<current DB_PASSWORD>';` as MySQL root. Check with: `docker compose exec db sh -c 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" -e "SELECT 1"'`. |
| `RuntimeError: JWT_SECRET_KEY no está definida o es demasiado corta` | `JWT_SECRET_KEY` is empty or shorter than 32 characters. Generate one with `openssl rand -hex 32`. |
| Backend fails to connect to MySQL at startup | The database is not ready or the host is wrong. In Compose it waits for the health check; in manual installs verify `DB_HOST`, the user, the password, and that the database exists. |
| `docker compose up` hangs on `sandbox-image` | The `python:3.11-slim` image could not be pulled. Run `docker pull python:3.11-slim` and check your network or registry access. |
| Challenges do not appear (empty list) | The seed did not run. Check that `SEED_PROBLEMS` is not `false` and look for `Seed:` lines in the backend log. |
| `/docs` returns 404 | Expected when `APP_ENV=production`. Use `APP_ENV=development` to enable it. |
| Start from scratch | `docker compose down -v --remove-orphans && docker compose up --build` (deletes the database). |

### Code execution

| Symptom | Cause and fix |
|---|---|
| "The code runner is unavailable right now" | The API cannot reach Docker or the sandbox image is missing. **Compose:** `docker compose logs docker-proxy backend`, and make sure `/var/run/docker.sock` exists on the host. **Manual:** `docker pull python:3.11-slim`; the API user must be able to use the Docker socket (see the security note in 11.2); check `DOCKER_HOST`. |
| Every submission says "Time limit exceeded" | The host is very slow or heavily loaded. Increase `SANDBOX_TIMEOUT_SECONDS` and/or `SANDBOX_CPUS`. |
| "Server busy, try again in a moment" | More concurrent runs than `MAX_CONCURRENT_RUNS`. Raise it or add capacity. |

### Google sign-in

| Symptom | Cause and fix |
|---|---|
| `redirect_uri_mismatch` | `VITE_GOOGLE_REDIRECT_URI` must be listed in the backend's `ALLOWED_REDIRECT_URIS`. The popup flow uses `postmessage`. |
| `origin_mismatch`, or the popup closes immediately | The page origin is not in *Authorized JavaScript origins* (scheme, host, and port must match exactly, e.g. `http://localhost:3000`). |
| "Access blocked: app not verified" / only test users | The OAuth consent screen is in *Testing*. Add your account under *Test users*. |
| Login returns 503 "Google login is not configured" | `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` are missing in the backend. |
| Nothing happens when pressing the Google button | Your browser blocked the popup. Allow popups for the site. |

### Browser and network

| Symptom | Cause and fix |
|---|---|
| CORS error in the console | The frontend origin must be in `CORS_ORIGINS` exactly (scheme + host + port). Restart the backend after changing it. |
| Network errors after changing `VITE_API_URL` | `VITE_*` values are compiled into the bundle: rebuild (`docker compose up -d --build frontend`). Also, an `https://` page cannot call an `http://` API (mixed content). |
| "Connection lost" when a solo match starts | You already have a match open in another tab (one per user), your session expired (re-login), or your proxy is not forwarding WebSockets (`Upgrade` / `Connection` headers). |
| Monaco editor never loads | It is fetched from the jsDelivr CDN and needs internet access. |
| The *Copy link* button does nothing | The Clipboard API needs HTTPS (or `localhost`). Select the link in the field and copy it manually, or use HTTPS. |
| Blank page / build errors | Use Node 22 (Vite 7 needs ≥ 20.19 or ≥ 22.12). Delete `node_modules` and reinstall. Check the browser console. |
| Skip button visible / 30-second matches | `DEBUG_MODE=true`. Set it to `false` and restart the API. |

### 1v1 duels

| Symptom | Cause and fix |
|---|---|
| "The realtime service is unavailable" | The API cannot use Redis. Check `docker compose ps redis`, and look for `NOAUTH` / `WRONGPASS` in `docker compose logs backend`. `REDIS_PASSWORD` must be the same for Redis and the backend. Redis is only contacted when someone uses 1v1, so solo mode keeps working without it. |
| "This duel doesn't exist or has expired" | Unused invitations last 30 minutes (`DUEL_INVITE_TTL_SECONDS`). Redis state is volatile: restarting Redis ends duels in progress. |
| The host cannot press *Start* | The opponent must have joined **and** be connected (both with the room page open). |
| "You opened this duel in another tab" | Only one connection per player is active; the newest tab wins. Close the old one. |
| Result missing from history after both players left | If both players disconnect, the duel is not saved. |
| Inspect Redis state | `docker compose exec redis sh -c 'REDISCLI_AUTH="$REDIS_PASSWORD" redis-cli --scan --pattern "coderun:duel:*"'` |

### Tests

| Symptom | Cause and fix |
|---|---|
| `ModuleNotFoundError` when running `pytest` | Run it from `backend/` after `pip install -r requirements-dev.txt`. |
| `npm test` fails to start | Needs Node ≥ 18 (the built-in test runner). |

---

## 14. Upgrading from older versions

- **Rotate secrets.** Early versions had the Google client secret and the JWT key written in the source code. Treat them as compromised: create a new Google client secret and generate a new `JWT_SECRET_KEY`.
- **Existing database:** on startup the API converts `description`, `examples`, and `test_cases` of the `problem` table to `TEXT`, creates new tables (such as `duel_matches`), and syncs the challenges. Users and match history are untouched.
- **New required variable:** `REDIS_PASSWORD` (Redis powers the 1v1 mode).
- **Dependencies:** after pulling updates run `npm install` and `pip install -r requirements.txt`, or `docker compose up --build`.
- **Frontend:** it is a Vite app now (`npm run dev`, still on port 3000); the old `package-lock.json` from Create React App was removed.
