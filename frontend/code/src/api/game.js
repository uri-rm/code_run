import { API_URL } from "../config";
import api from "./client";

/** URL del WebSocket de la partida. El token NO va en la URL: se envía como primer mensaje. */
export function connect_to_match() {
  return API_URL.replace(/^http/, "ws") + "/game/match";
}

export function fetch_problems({ limit = 10, exclude = [] } = {}) {
  return api.get("/game/problems", { params: { limit, exclude: exclude.join(",") } });
}
