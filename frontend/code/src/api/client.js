import axios from "axios";
import { API_URL } from "../config";
import { clearSession, getAccessToken } from "../utils/session";

const api = axios.create({ baseURL: API_URL, timeout: 15000 });

api.interceptors.request.use((config) => {
  const token = getAccessToken();
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Token vencido o revocado: limpiar la sesión y volver al login.
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const isLoginCall = error.config?.url?.includes("/auth/google");
    if (error.response?.status === 401 && !isLoginCall) {
      clearSession();
      window.location.assign("/login");
    }
    return Promise.reject(error);
  }
);

export default api;
