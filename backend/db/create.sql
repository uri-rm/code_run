-- Opcional: con Docker Compose la base de datos se crea sola.
-- Las tablas las crea la API al arrancar y los retos se cargan solos (db/seed.py).
CREATE DATABASE IF NOT EXISTS coderun CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
