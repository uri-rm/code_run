import { motion } from "motion/react";
import { useT } from "../utils/hooks/useT";

/** Consola de salida. `output` es el texto a mostrar (vacío = esperando). */
export default function OutputConsole({ output = "" }) {
    const { t } = useT();
    const lines = output ? output.split("\n") : [];

    return (
        <div className="cp-panel overflow-hidden font-mono">
            {/* Header */}
            <div className="flex items-center justify-between border-b border-cp-cyan/30 bg-black/40 px-4 py-2">
                <div className="flex items-center gap-3">
                    <div className="flex gap-1.5">
                        <span className="inline-block h-2.5 w-2.5 rounded-full bg-cp-magenta" />
                        <span className="inline-block h-2.5 w-2.5 rounded-full bg-cp-yellow" />
                        <span className="inline-block h-2.5 w-2.5 rounded-full bg-cp-green" />
                    </div>
                    <span className="text-xs uppercase tracking-widest text-cp-cyan/70">{t.game.console.title}</span>
                </div>
                <span className="border border-cp-green/40 bg-cp-green/10 px-2 py-0.5 text-[11px] text-cp-green">
                    {t.game.console.live}
                </span>
            </div>

            {/* Output */}
            <div className="cyber-scanlines min-h-[90px] px-4 py-3 text-[13px] leading-relaxed text-cyan-50">
                {lines.length === 0 ? (
                    <span className="text-cp-cyan/40">{t.game.console.waiting}</span>
                ) : (
                    // key={output}: cada nuevo resultado reaparece con una pequeña animación
                    <motion.div
                        key={output}
                        initial={{ opacity: 0, x: -10 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ duration: 0.25 }}
                    >
                        {lines.map((line, i) => (
                            <div key={i}>
                                <span className="select-none text-cp-yellow">❯ </span>
                                <span>{line}</span>
                            </div>
                        ))}
                    </motion.div>
                )}
            </div>
        </div>
    );
}
