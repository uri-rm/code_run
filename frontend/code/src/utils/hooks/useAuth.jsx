import { useState, useCallback } from "react";
import api from "../../api/client";
import { GOOGLE_REDIRECT_URI } from "../../config";
import { setUserSessionData, getUser, Logout } from "../session";

export function useAuth() {
  const [user, setUser] = useState(() => getUser());

  const loginWithGoogle = useCallback(async (googleResponse) => {
    // googleResponse.code viene del popup de Google
    const { data } = await api.post("/auth/google", {
      code: googleResponse.code,
      redirect_uri: GOOGLE_REDIRECT_URI,
    });
    setUserSessionData(data);
    setUser(data.user);
    return data.user;
  }, []);

  const logout = useCallback(async () => {
    try {
      await api.post("/auth/logout"); // revoca el token en el servidor
    } catch {
      /* si falla, igualmente cerramos sesión localmente */
    }
    setUser(null);
    Logout();
  }, []);

  return { user, loginWithGoogle, logout };
}
