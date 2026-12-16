import { motion } from "motion/react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faCalendar, faHashtag } from "@fortawesome/free-solid-svg-icons";
import { useT } from "../utils/hooks/useT";

function ScoreBadge({ score, label }) {
    const color =
        score >= 4 ? "border-cp-green/60 bg-cp-green/10 text-cp-green" :
        score >= 2 ? "border-cp-yellow/60 bg-cp-yellow/10 text-cp-yellow" :
                     "border-cp-magenta/60 bg-cp-magenta/10 text-cp-magenta";
    return (
        <span className={`border px-2 py-0.5 font-mono text-xs tracking-widest ${color}`}>
            {label}
        </span>
    );
}

export default function GameCard({ game, index }) {
    const { t } = useT();
    // La fecha llega en ISO (UTC) y se formatea con el idioma actual
    const date = game.date ? new Date(game.date).toLocaleString(t.locale) : t.history.unknownDate;

    return (
        <motion.div
            initial={{ opacity: 0, x: -28 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: Math.min(index, 10) * 0.06, type: "spring", stiffness: 260, damping: 26 }}
            whileHover={{ x: 6, borderColor: "rgba(0, 240, 255, 0.7)" }}
            className="cp-panel flex items-center gap-4 px-5 py-4"
        >
            <span className="w-10 font-mono text-xs text-cp-cyan/50">
                <FontAwesomeIcon icon={faHashtag} className="text-xs" />{game.id}
            </span>

            <span className="flex items-center gap-1.5 font-mono text-xs text-cyan-100/60">
                <FontAwesomeIcon icon={faCalendar} className="text-cp-cyan/50" />
                {date}
            </span>

            <div className="flex-1" />

            <ScoreBadge score={game.score} label={t.history.solved(game.score)} />
        </motion.div>
    );
}
