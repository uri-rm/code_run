# CodeRun

Juego de programación competitiva: tienes **5 minutos** para resolver todos los retos de Python que puedas. El servidor ejecuta tu código en un sandbox, cuenta tus aciertos y guarda la partida en tu historial.

- **Backend:** FastAPI + SQLModel + MySQL, login con Google, partidas por WebSocket.
- **Frontend:** React 19 + Vite + Tailwind + Monaco Editor, con estética cyberpunk (efecto Matrix de fondo, animaciones con `motion` y componentes de `cybercore-css`), interfaz en **español e inglés** (estado global con `zustand`).
- **Sandbox:** cada envío corre en un contenedor Docker efímero, sin red y con límites de CPU, RAM, procesos y tiempo.
- **Retos:** 179 (funciones simples de matemáticas, strings, listas, matrices y lógica), cargados automáticamente.

---

## Inicio rápido con Docker (recomendado)

Requisitos: Docker con Compose v2.

```bash
cp .env.example .env
# edita .env: JWT_SECRET_KEY, DB_PASSWORD, DB_ROOT_PASSWORD, GOOGLE_CLIENT_ID y GOOGLE_CLIENT_SECRET
docker compose up --build
```

| Servicio | URL |
|---|---|
| Frontend | http://localhost:3000 |
| API | http://localhost:8010 (`/docs` solo si `APP_ENV=development`) |

Genera los secretos con:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

La primera vez, Compose descarga `python:3.11-slim` (imagen del sandbox), crea las tablas y carga los retos. Los datos de MySQL viven en el volumen `db_data` (`docker compose down -v` lo borra).

> Las variables `VITE_*` se incrustan en el frontend **al construirlo**. Si cambias `VITE_API_URL` o `GOOGLE_CLIENT_ID`, vuelve a ejecutar `docker compose up --build`.

### Configurar Google OAuth

En [Google Cloud Console → Credenciales](https://console.cloud.google.com/apis/credentials) crea un *ID de cliente de OAuth* tipo **Aplicación web** y agrega `http://localhost:3000` en **Orígenes autorizados de JavaScript** (y tu dominio si lo despliegas). El login usa el flujo *popup*, por eso el `redirect_uri` es `postmessage`.

---

## Desarrollo local (sin Docker para la app)

Necesitas MySQL 8 y Docker (para el sandbox) corriendo en tu máquina.

**Backend**

```bash
cd backend
python -m venv .venv && source .venv/bin/activate      # en Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env                                   # completa los valores
docker pull python:3.11-slim                           # imagen del sandbox
uvicorn main:app --reload --port 8010
```

**Frontend**

```bash
cd frontend/code
cp .env.example .env                                   # completa VITE_GOOGLE_CLIENT_ID
npm install
npm run dev                                            # http://localhost:3000
```

**Tests del backend** (no necesitan MySQL ni Docker: usan SQLite en memoria y un ejecutor local)

```bash
cd backend
pytest
```

---

## Variables de entorno

Backend (`backend/.env`, o el `.env` de la raíz con Compose):

| Variable | Descripción | Por defecto |
|---|---|---|
| `JWT_SECRET_KEY` | Firma de los JWT (≥ 32 caracteres). **Obligatoria** | – |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | Credenciales OAuth | – |
| `DB_HOST` `DB_PORT` `DB_NAME` `DB_USER` `DB_PASSWORD` | Conexión a MySQL (o `DATABASE_URL` completa) | `127.0.0.1:3306/coderun` |
| `CORS_ORIGINS` | Orígenes permitidos (separados por coma) | `http://localhost:3000,http://localhost:5173` |
| `ALLOWED_REDIRECT_URIS` | `redirect_uri` aceptados en el login | `postmessage,http://localhost:3000,...` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Duración del token | `1440` (24 h) |
| `MATCH_DURATION_SECONDS` | Duración de una partida | `300` |
| `MAX_CODE_LENGTH` | Máximo de caracteres por envío | `5000` |
| `SANDBOX_IMAGE` `SANDBOX_TIMEOUT_SECONDS` `SANDBOX_MEMORY` `SANDBOX_CPUS` `SANDBOX_PIDS_LIMIT` `MAX_CONCURRENT_RUNS` | Límites del sandbox | `python:3.11-slim`, 10 s, 128m, 0.5, 64, 4 |
| `DEBUG_MODE` | Modo debug (ver abajo). **Nunca en producción** | `false` |
| `DEBUG_MATCH_DURATION_SECONDS` | Duración de la partida en modo debug | `30` |
| `APP_ENV` | `production` oculta `/docs` | `development` |
| `SEED_PROBLEMS` | Cargar retos al arrancar | `true` |

Frontend (`frontend/code/.env`): `VITE_API_URL`, `VITE_GOOGLE_CLIENT_ID`, `VITE_GOOGLE_REDIRECT_URI`.

---

## Cómo funciona una partida

1. El frontend pide retos por REST (`GET /game/problems`). **No incluyen los test cases.**
2. Abre el WebSocket `/game/match` y manda como primer mensaje `{"type":"auth","token":"…"}`. El token **no** va en la URL.
3. El servidor responde `ready` y arranca **su** reloj de 5 minutos.
4. Cada envío es `{problem_id, code}`. El servidor busca los test cases en la BD, ejecuta el código en el sandbox y responde `success` o `error`.
5. Al terminar el tiempo, el servidor guarda la partida con **su** conteo y manda `time_up`. Si sales antes, no se guarda.

Por eso `POST /matches/` ya no existe: el cliente no puede enviar un puntaje inventado.

---

## Retos de programación

Están en `backend/db/problems.json` y se sincronizan con la BD al arrancar (se insertan los nuevos y se actualizan los modificados, identificándolos por título).

Convención de los test cases: si la función tiene **un** parámetro, `input` es ese argumento (aunque sea una lista); si tiene **varios**, `input` es la lista de argumentos.

Para añadir más retos, edita los archivos de `backend/scripts/` y regenera:

```bash
cd backend
python scripts/generate_problems.py     # reescribe db/problems.json y db/inserts.sql
```

Cada reto nuevo se define con una **solución de referencia** en Python; los `output` de los tests se calculan ejecutándola, así que no hay respuestas esperadas escritas a mano. `db/inserts.sql` es opcional (equivalente al seed, idempotente).

---

## Idioma (ES / EN)

El selector **ES | EN** está en la cabecera (también en el login). El idioma elegido se guarda en `localStorage` y, la primera vez, se toma del navegador.

- **Estado global:** `frontend/code/src/store/languageStore.js` (zustand + `persist`).
- **Textos:** `frontend/code/src/data_text/` → `en.js`, `es.js` e `index.js`. Cada archivo exporta un objeto con todos los textos; los que dependen de datos (plurales, mensajes con números) son funciones, y las listas (p. ej. los mensajes de la pantalla de carga) son arrays.
- **En un componente:**

```jsx
import { useT } from "../utils/hooks/useT";
const { t } = useT();
<p>{t.home.tagline}</p>
```

- **Añadir un idioma:** copia `en.js` (p. ej. a `fr.js`), tradúcelo y regístralo en `data_text/index.js` (`TEXTS` y `LANGUAGES`). Las claves deben ser las mismas en todos los archivos.
- **Mensajes del servidor** (respuesta incorrecta, error de ejecución, etc.): el backend envía un `code` y `params` junto al texto en inglés, y el cliente arma el mensaje con `t.game.server[code]`, así se traducen y cambian al instante si cambias de idioma en plena partida.
- **Los enunciados de los retos** (título, descripción y ejemplos) vienen de la base de datos y siguen en inglés.

---

## Estilo cyberpunk

- **Efecto Matrix:** `components/MatrixRain.jsx`, un `<canvas>` fijo detrás de todas las pantallas. Se pausa cuando la pestaña no está visible y respeta `prefers-reduced-motion`.
- **Animaciones:** `motion` (antes Framer Motion): transiciones entre páginas, aparición escalonada, modales, menú lateral, botones, contador que pulsa en los últimos 10 s.
- **Tailwind:** paleta `cp-*` (amarillo, cian, magenta, verde) y fuentes Orbitron / Share Tech Mono (autoalojadas con `@fontsource`) definidas en `tailwind.config.js`; clases propias `.cp-panel`, `.cp-tag`, etc. en `src/index.css`.
- **Librería:** [`cybercore-css`](https://www.npmjs.com/package/cybercore-css) (botones `cyber-btn`, efecto `cyber-glitch`, `cyber-scanlines`). Se importa desde `index.css`; su CSS usa `@layer`, así que Tailwind siempre tiene prioridad si hay conflicto.

---

## Modo debug

Para probar sin esperar 5 minutos, activa en el `.env`:

```
DEBUG_MODE=true
```

y reinicia la API (`docker compose up -d` o `uvicorn`). En modo debug:

- la partida dura **30 segundos** (`DEBUG_MATCH_DURATION_SECONDS`);
- aparece un botón **SALTAR / SKIP** para pasar al siguiente reto sin resolverlo (no suma puntos);
- se muestra la etiqueta **DEBUG MODE** en la partida.

La variable la lee **solo el backend**: el servidor decide la duración y es quien acepta o rechaza el salto, y le informa al cliente en el mensaje `ready`. Con `DEBUG_MODE=false`, un cliente que mande `skip` recibe un error. Si la API arranca con `DEBUG_MODE=true` y `APP_ENV=production`, escribe una advertencia en el log.

---

## Seguridad

- **Secretos fuera del código:** todo sale de variables de entorno; `.env` está en `.gitignore`.
- **Sandbox:** contenedor efímero con `network none`, FS de solo lectura, usuario `nobody`, `cap_drop ALL`, `no-new-privileges`, límites de RAM (sin swap), CPU y PIDs, timeout y máximo de ejecuciones simultáneas. El código entra por variables de entorno (sin montar carpetas del host) y el contenedor nunca recibe las respuestas esperadas: la comparación se hace fuera.
- **Docker socket:** en Compose, la API no monta el socket; usa `docker-socket-proxy`, que solo permite la parte `containers` de la API.
- **Puntajes server-side:** test cases, conteo de aciertos y guardado de partidas viven en el servidor.
- **Auth:** JWT de 24 h con `jti`, logout que revoca el token, token del WebSocket enviado en un mensaje (no en la URL), solo usuarios con email verificado en Google, `redirect_uri` con lista blanca.
- **Abuso:** una partida por usuario a la vez, 1 s mínimo entre envíos, límite de tamaño de código y de mensajes WebSocket.
- **CORS:** solo los orígenes configurados, sin credenciales; `/docs` oculto en producción; nginx del frontend sin root y con cabeceras de seguridad.

Limitaciones conocidas:

- El JWT se guarda en `localStorage` (vulnerable a XSS si algún día se añade HTML sin sanear). Una alternativa más robusta son cookies `HttpOnly`.
- La lista de tokens revocados está en memoria: se pierde al reiniciar la API (los tokens expiran solos a las 24 h).
- `docker-socket-proxy` reduce, pero no elimina, el riesgo de dar acceso a Docker a la API. Para un despliegue público, ejecuta el sandbox en un host aparte o con un runtime aislado (gVisor, Firecracker).
- Monaco Editor se descarga del CDN de jsDelivr; si quieres una CSP estricta o uso sin internet, empaquétalo localmente.

---

## Estructura

```
coderun/
├── docker-compose.yml
├── .env.example
├── backend/
│   ├── main.py  config.py
│   ├── routers/    auth, game (REST + WebSocket), matches, user
│   ├── security/   JWT + Google OAuth
│   ├── utils/      code_runner (sandbox), parse
│   ├── models/     tablas y schemas
│   ├── db/         conexión, seed, problems.json
│   ├── scripts/    generador de retos
│   └── test/
└── frontend/code/  (Vite + React)
    ├── src/views  src/components  src/api  src/utils
    ├── src/data_text   textos por idioma (en.js, es.js)
    ├── src/store       estado global (zustand)
    └── Dockerfile  nginx.conf
```

---

## Si vienes de la versión anterior

1. **Rota los secretos.** El `GOOGLE_CLIENT_SECRET` y la clave del JWT estaban escritos en el código: considera ambos comprometidos. Crea un nuevo secret en Google Cloud y genera una `JWT_SECRET_KEY` nueva.
2. **Base de datos existente:** al arrancar, la API convierte `description`, `examples` y `test_cases` de `problem` a `TEXT` y sincroniza los retos (inserta los nuevos y actualiza los corregidos), sin tocar tus partidas ni usuarios.
3. **Frontend:** ahora se arranca con `npm run dev` (Vite); el puerto sigue siendo 3000. Se eliminó `package-lock.json` (era de Create React App): `npm install` generará uno nuevo. Hay dependencias nuevas (`zustand`, `motion`, `cybercore-css`, `@fontsource/*`), así que vuelve a ejecutar `npm install` o `docker compose up --build`.

## Problemas frecuentes

- **`JWT_SECRET_KEY no está definida`** → completa `.env`.
- **"The code runner is unavailable"** → la API no llega a Docker o falta la imagen: `docker pull python:3.11-slim`; con Compose revisa `docker compose logs docker-proxy backend`.
- **`redirect_uri_mismatch` al iniciar sesión** → el valor de `VITE_GOOGLE_REDIRECT_URI` debe estar en `ALLOWED_REDIRECT_URIS`, y el origen del frontend registrado en Google Cloud.
- **"Connection lost" al empezar una partida** → ya tienes otra partida abierta con tu usuario (en otra pestaña) o el token expiró.
