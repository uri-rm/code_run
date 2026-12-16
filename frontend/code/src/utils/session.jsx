import { Navigate, Outlet } from "react-router-dom";

const TOKEN_KEY = "accessToken";
const USER_KEY = "user";

export function getAccessToken() {
  return localStorage.getItem(TOKEN_KEY);
}

export function getUser() {
  try {
    return JSON.parse(localStorage.getItem(USER_KEY));
  } catch {
    return null;
  }
}

export function setUserSessionData(data) {
  localStorage.setItem(TOKEN_KEY, data.access_token);
  localStorage.setItem(USER_KEY, JSON.stringify(data.user));
}

export function clearSession() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
}

/** Cierra sesión localmente y manda al login. */
export function Logout() {
  clearSession();
  window.location.assign("/login");
}

/** true si el JWT ya expiró (la verificación real la hace siempre el servidor). */
export function isTokenExpired(token) {
  try {
    const payload = JSON.parse(atob(token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/")));
    return typeof payload.exp !== "number" || payload.exp * 1000 <= Date.now();
  } catch {
    return true;
  }
}

export function ProtectedRoute() {
  const token = getAccessToken();
  if (!token || !getUser() || isTokenExpired(token)) {
    clearSession();
    return <Navigate to="/login" replace />;
  }
  return <Outlet />;
}
