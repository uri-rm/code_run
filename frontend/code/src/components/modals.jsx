import { AnimatePresence, motion } from "motion/react";
import { useT } from "../utils/hooks/useT";

export function Modal({ open, onClose, title, badge, danger, children, footer }) {
  const { t } = useT();

  return (
    <AnimatePresence>
      {open && (
        <motion.div
          key="overlay"
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/80 p-4"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={(e) => e.target === e.currentTarget && onClose()}
        >
          <motion.div
            role="dialog"
            aria-modal="true"
            className={`cp-panel w-full max-w-md ${danger ? "cp-panel--danger" : ""}`}
            initial={{ opacity: 0, scale: 0.9, y: 24 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.92, y: 16 }}
            transition={{ type: "spring", stiffness: 360, damping: 28 }}
          >
            {/* Header */}
            <div className={`flex items-center justify-between border-b px-4 py-3 ${danger ? "border-cp-magenta/40" : "border-cp-cyan/30"}`}>
              <div className="flex items-center gap-2">
                <span className={`font-display text-sm font-bold uppercase tracking-widest ${danger ? "text-cp-magenta" : "text-cp-yellow"}`}>
                  {title}
                </span>
                {badge && <span className="cp-tag">{badge}</span>}
              </div>
              <button
                type="button"
                onClick={onClose}
                aria-label={t.common.close}
                className="text-2xl leading-none text-cp-cyan/60 hover:text-cp-cyan"
              >
                ×
              </button>
            </div>

            {/* Body */}
            <div className="p-4 font-mono text-sm text-cyan-100/70">{children}</div>

            {/* Footer */}
            {footer && <div className="flex justify-end gap-2 border-t border-cp-cyan/20 px-4 py-3">{footer}</div>}
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
