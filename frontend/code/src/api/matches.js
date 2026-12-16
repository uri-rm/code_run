import api from "./client";

// Las partidas las guarda el servidor al terminar el tiempo: aquí solo se leen.
export function fetch_matches() {
  return api.get("/matches/");
}
