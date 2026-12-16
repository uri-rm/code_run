import { motion } from "motion/react";

const STYLES = {
    success: "border-cp-green text-cp-green shadow-[0_0_18px_rgba(5,255,161,0.35)]",
    error: "border-cp-magenta text-cp-magenta shadow-neon-magenta",
    warning: "border-cp-yellow text-cp-yellow shadow-neon-yellow",
    info: "border-cp-cyan text-cp-cyan shadow-neon-cyan",
};
const ICONS = { success: "✓", error: "✗", warning: "⚠", info: "ℹ" };

/**
 * Notificación flotante. Para que la animación de salida funcione, renderízala dentro de
 * <AnimatePresence>:  <AnimatePresence>{error && <Alert ... />}</AnimatePresence>
 */
export function Alert({ type = "info", title, message, onClose }) {
    return (
        <div className="pointer-events-none fixed inset-x-0 top-4 z-50 flex justify-center px-4">
            <motion.div
                role="alert"
                initial={{ opacity: 0, y: -24, scale: 0.96 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: -24, scale: 0.96 }}
                transition={{ type: "spring", stiffness: 380, damping: 28 }}
                className={`pointer-events-auto flex w-full max-w-md items-start gap-3 border bg-black/90 px-4 py-3 font-mono text-xs ${STYLES[type]}`}
            >
                <span className="mt-0.5 shrink-0">{ICONS[type]}</span>
                <div className="flex-1">
                    <div className="mb-0.5 font-display font-bold uppercase tracking-wider">{title}</div>
                    <div className="opacity-80">{message}</div>
                </div>
                <button
                    type="button"
                    onClick={onClose}
                    aria-label="close"
                    className="ml-2 shrink-0 text-2xl leading-none opacity-60 hover:opacity-100"
                >
                    ×
                </button>
            </motion.div>
        </div>
    );
}
