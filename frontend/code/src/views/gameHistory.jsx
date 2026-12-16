import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { motion } from "motion/react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faBolt, faChevronLeft, faTrophy } from "@fortawesome/free-solid-svg-icons";
import Header from "../components/header";
import GameCard from "../components/gameCard";
import PageTransition from "../components/PageTransition";
import { fetch_matches } from "../api/matches";
import { useT } from "../utils/hooks/useT";

const fadeUp = (delay = 0) => ({
    initial: { opacity: 0, y: 16 },
    animate: { opacity: 1, y: 0 },
    transition: { delay, type: "spring", stiffness: 240, damping: 26 },
});

export default function GameHistory() {
    const navigate = useNavigate();
    const { t } = useT();
    const [games, setGames] = useState([]);
    const [typed, setTyped] = useState("");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(false);

    /* Typewriter (se reinicia al cambiar de idioma) */
    useEffect(() => {
        const tagline = t.history.tagline;
        setTyped("");
        let i = 0;
        const interval = setInterval(() => {
            i += 1;
            setTyped(tagline.slice(0, i));
            if (i >= tagline.length) clearInterval(interval);
        }, 32);
        return () => clearInterval(interval);
    }, [t.history.tagline]);

    /* Fetch matches */
    useEffect(() => {
        const loadMatches = async () => {
            try {
                setLoading(true);
                setError(false);
                const response = await fetch_matches();
                setGames(
                    response.data.map((match) => ({
                        id: match?.id ?? crypto.randomUUID(),
                        date: match?.date ?? null, // ISO en UTC; se formatea al pintar (según el idioma)
                        score: match?.amount_problems_solved ?? 0,
                    }))
                );
            } catch (err) {
                // 401 lo gestiona el interceptor de axios (limpia la sesión y vuelve al login)
                setError(true);
            } finally {
                setLoading(false);
            }
        };
        loadMatches();
    }, []);

    const bestGame = games.reduce((best, g) => (g.score > (best?.score ?? -1) ? g : best), null);

    const stats = [
        { icon: faBolt, label: t.history.stats.total, value: games.length },
        { icon: faTrophy, label: t.history.stats.best, value: bestGame ? t.history.solved(bestGame.score) : "—" },
    ];

    return (
        <PageTransition>
            <Header />

            <div className="mx-auto flex w-full max-w-3xl flex-1 flex-col items-center gap-0 px-6 py-10">
                <motion.div {...fadeUp(0)} className="mb-8 w-full">
                    <button
                        type="button"
                        onClick={() => navigate("/home")}
                        className="flex items-center gap-2 text-xs uppercase tracking-widest text-cp-cyan/60 transition-colors hover:text-cp-yellow"
                    >
                        <FontAwesomeIcon icon={faChevronLeft} />
                        {t.history.back}
                    </button>
                </motion.div>

                <motion.div {...fadeUp(0.05)} className="mb-2 w-full">
                    <h1 className="font-display text-4xl font-extrabold uppercase tracking-tighter text-white">
                        {t.history.titleA} <span className="cp-glow-cyan">{t.history.titleB}</span>
                    </h1>
                </motion.div>

                <motion.div {...fadeUp(0.1)} className="mb-8 h-5 w-full">
                    <p className="text-xs tracking-wide text-cp-cyan/60">
                        {typed}
                        <span className="cp-cursor">▌</span>
                    </p>
                </motion.div>

                <motion.div {...fadeUp(0.15)} className="cp-panel mb-8 grid w-full grid-cols-2">
                    {stats.map((stat, i) => (
                        <div key={stat.label} className={`flex flex-col items-center px-4 py-4 ${i === 0 ? "border-r border-cp-cyan/20" : ""}`}>
                            <FontAwesomeIcon icon={stat.icon} className="mb-2 text-sm text-cp-yellow" />
                            <span className="font-display text-lg font-bold text-white">{stat.value}</span>
                            <span className="mt-0.5 text-xs uppercase tracking-widest text-cp-cyan/50">{stat.label}</span>
                        </div>
                    ))}
                </motion.div>

                <div className="flex w-full flex-col gap-2">
                    {loading && (
                        <motion.div {...fadeUp(0)} className="cp-panel py-16 text-center">
                            <p className="animate-pulse text-sm text-cp-cyan/60">{t.history.loading}</p>
                        </motion.div>
                    )}

                    {!loading && error && (
                        <motion.div {...fadeUp(0)} className="cp-panel cp-panel--danger py-16 text-center">
                            <p className="text-sm text-cp-magenta">{t.history.failed}</p>
                            <button
                                type="button"
                                onClick={() => window.location.reload()}
                                className="mt-4 text-xs text-cp-magenta/80 hover:text-cp-magenta"
                            >
                                {t.history.retry}
                            </button>
                        </motion.div>
                    )}

                    {!loading && !error && games.length === 0 && (
                        <motion.div {...fadeUp(0)} className="cp-panel py-16 text-center">
                            <p className="text-sm text-cp-cyan/50">{t.history.empty}</p>
                            <button
                                type="button"
                                onClick={() => navigate("/loading")}
                                className="mt-4 text-xs uppercase tracking-widest text-cp-yellow transition-colors hover:text-white"
                            >
                                {t.history.startFirst}
                            </button>
                        </motion.div>
                    )}

                    {!loading && !error && games.map((game, i) => (
                        <GameCard key={game.id} game={game} index={i} />
                    ))}
                </div>
            </div>
        </PageTransition>
    );
}
