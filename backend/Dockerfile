FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Usuario sin privilegios
RUN useradd --system --uid 10001 --no-create-home app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
USER app

EXPOSE 8010
HEALTHCHECK --interval=15s --timeout=5s --start-period=30s --retries=5 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8010/health', timeout=3)"

# --ws-max-size: límite de 64 KB por mensaje de WebSocket (el código del usuario está limitado a 5000 caracteres)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8010", "--ws-max-size", "65536", "--proxy-headers"]
