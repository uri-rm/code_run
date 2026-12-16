import { motion } from "motion/react";
import { LANGUAGES } from "../data_text";
import { useT } from "../utils/hooks/useT";

/** Selector ES | EN. El idioma vive en el store global de zustand (store/languageStore.js). */
export default function LanguageSwitcher() {
  const { t, language, setLanguage } = useT();

  return (
    <div
      role="group"
      aria-label={t.header.language}
      className="flex border border-cp-cyan/40 font-display text-xs"
    >
      {LANGUAGES.map(({ code, label, name }) => {
        const active = language === code;
        return (
          <button
            key={code}
            type="button"
            onClick={() => setLanguage(code)}
            aria-pressed={active}
            title={name}
            className="relative px-2.5 py-1 tracking-widest"
          >
            {active && (
              <motion.span
                layoutId="language-pill"
                className="absolute inset-0 bg-cp-cyan shadow-neon-cyan"
                transition={{ type: "spring", stiffness: 420, damping: 34 }}
              />
            )}
            <span className={`relative ${active ? "font-bold text-black" : "text-cp-cyan/70 hover:text-cp-cyan"}`}>
              {label}
            </span>
          </button>
        );
      })}
    </div>
  );
}
