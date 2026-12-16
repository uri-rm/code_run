// Variables de entorno de Vite (se definen en .env, o como build args en Docker).
const trimSlash = (url) => url.replace(/\/+$/, "");

export const API_URL = trimSlash(import.meta.env.VITE_API_URL || "http://localhost:8010");
export const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID || "";
// "postmessage" es lo que Google espera cuando el login se hace en popup
export const GOOGLE_REDIRECT_URI = import.meta.env.VITE_GOOGLE_REDIRECT_URI || "postmessage";
