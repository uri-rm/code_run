import { useLanguageStore, selectTexts } from "../../store/languageStore";

/**
 * const { t, language, setLanguage } = useT();
 * t.home.tagline  →  texto en el idioma actual (se re-renderiza solo al cambiar de idioma)
 */
export function useT() {
  const t = useLanguageStore(selectTexts);
  const language = useLanguageStore((state) => state.language);
  const setLanguage = useLanguageStore((state) => state.setLanguage);
  return { t, language, setLanguage };
}
