import en from "./en";
import es from "./es";

// Para añadir un idioma: crea su archivo (copia en.js), impórtalo aquí y agrégalo a TEXTS y LANGUAGES.
export const TEXTS = { en, es };

export const LANGUAGES = [
  { code: "es", label: "ES", name: "Español" },
  { code: "en", label: "EN", name: "English" },
];

export const DEFAULT_LANGUAGE = "en";
