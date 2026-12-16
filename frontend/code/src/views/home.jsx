import { useEffect, useState } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import { AnimatePresence, motion } from "motion/react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faCode, faClock, faChevronRight, faTerminal } from "@fortawesome/free-solid-svg-icons";
import { Alert } from "../components/alerts";
import Header from "../components/header";
import PageTransition from "../components/PageTransition";
import { useT } from "../utils/hooks/useT";

const STAT_ICONS = [faClock, faCode];

// Aparición escalonada de los bloques de la pantalla
const container = { hidden: {}, show: { transition: { staggerChildren: 0.12, delayChildren: 0.1 } } };
const item = {
    hidden: { opacity: 0, y: 24 },
    show: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 220, damping: 24 } },
};

export default function Home() {
    const navigate = useNavigate();
    const location = useLocation();
    const { t } = useT();
    const [typed, setTyped] = useState("");
    const [ready, setReady] = useState(false);
    const [starting, setStarting] = useState(false);
    const [showSuccess, setShowSuccess] = useState(location.state?.justLoggedIn || false);

    /* Typewriter: se reinicia si cambias de idioma */
    useEffect(() => {
        const tagline = t.home.tagline;
        setTyped("");
        setReady(false);
        let i = 0;
        let doneTimer;
        const interval = setInterval(() => {
            i += 1;
            setTyped(tagline.slice(0, i));
            if (i >= tagline.length) {
                clearInterval(interval);
                doneTimer = setTimeout(() => setReady(true), 300);
            }
        }, 38);
        return () => {
            clearInterval(interval);
            clearTimeout(doneTimer);
        };
    }, [t.home.tagline]);

    const handleStart = () => {
        setStarting(true);
        setTimeout(() => navigate("/loading"), 600);
    };

    return (
        <PageTransition>
            <Header />

            <AnimatePresence>
                {showSuccess && (
                    <Alert
                        type="success"
                        title={t.home.welcomeTitle}
                        message={t.home.welcomeMessage}
                        onClose={() => setShowSuccess(false)}
                    />
                )}
            </AnimatePresence>

            <motion.div
                variants={container}
                initial="hidden"
                animate="show"
                className="flex flex-1 flex-col items-center justify-center px-6"
            >
                <motion.div variants={item} className="mb-6">
                    <span className="cp-tag">{t.home.badge}</span>
                </motion.div>

                <motion.div variants={item} className="mb-4 text-center">
                    <h1 className="font-display text-6xl font-extrabold uppercase leading-none tracking-tighter text-white sm:text-7xl">
                        <span className="cyber-glitch" data-text="Code">Code</span>
                        <span className="cp-glow-cyan">Run</span>
                    </h1>
                </motion.div>

                <motion.div variants={item} className="mb-10 h-6">
                    <p className="text-sm tracking-wide text-cp-cyan/70">
                        {typed}
                        <span className="cp-cursor">▌</span>
                    </p>
                </motion.div>

                <motion.div variants={item} className="cp-panel mb-12 grid w-full max-w-lg grid-cols-2">
                    {t.home.stats.map((stat, i) => (
                        <div
                            key={stat.label}
                            className={`flex flex-col items-center px-4 py-4 ${i === 0 ? "border-r border-cp-cyan/20" : ""}`}
                        >
                            <FontAwesomeIcon icon={STAT_ICONS[i]} className="mb-2 text-sm text-cp-yellow" />
                            <span className="font-display text-xl font-bold text-white">{stat.value}</span>
                            <span className="mt-0.5 text-xs uppercase tracking-widest text-cp-cyan/50">{stat.label}</span>
                        </div>
                    ))}
                </motion.div>

                <motion.div variants={item}>
                    <motion.button
                        type="button"
                        onClick={handleStart}
                        disabled={!ready || starting}
                        whileHover={!ready || starting ? undefined : { scale: 1.06 }}
                        whileTap={{ scale: 0.95 }}
                        animate={ready && !starting ? { boxShadow: ["0 0 0 rgba(252,238,10,0)", "0 0 22px rgba(252,238,10,0.55)", "0 0 0 rgba(252,238,10,0)"] } : {}}
                        transition={{ duration: 2, repeat: Infinity }}
                        className="cyber-btn group flex items-center gap-3 px-10 py-4 text-base font-bold tracking-wider disabled:cursor-not-allowed disabled:opacity-40"
                    >
                        <FontAwesomeIcon icon={faTerminal} />
                        {starting ? t.home.starting : t.home.start}
                        <FontAwesomeIcon icon={faChevronRight} className="text-xs opacity-60 transition-transform group-hover:translate-x-1" />
                    </motion.button>
                </motion.div>

                <motion.div variants={item} className="mt-5">
                    <p className="text-xs uppercase tracking-widest text-cp-cyan/30">{t.home.hint}</p>
                </motion.div>
            </motion.div>
        </PageTransition>
    );
}
