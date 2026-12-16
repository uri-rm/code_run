import { create } from "zustand";
import { persist } from "zustand/middleware";
import { DEFAULT_LANGUAGE, LANGUAGES, TEXTS } from "../data_text";

const isSupported = (code) => LANGUAGES.some((language) => language.code === code);

/** Idioma inicial: el del navegador si lo soportamos; si no, el de por defecto. */
function detectLanguage() {
  const preferred = (navigator.language || "").slice(0, 2).toLowerCase();
  return isSupported(preferred) ? preferred : DEFAULT_LANGUAGE;
}

// Estado global del idioma. `persist` lo guarda en localStorage, así se recuerda entre visitas.
export const useLanguageStore = create(
  persist(
    (set) => ({
      language: detectLanguage(),
      setLanguage: (language) => {
        if (isSupported(language)) set({ language });
      },
    }),
    {
      name: "coderun-language",
      partialize: (state) => ({ language: state.language }),
    }
  )
);

/** Textos del idioma actual (con respaldo por si en localStorage quedó un valor inválido). */
export const selectTexts = (state) => TEXTS[state.language] ?? TEXTS[DEFAULT_LANGUAGE];
