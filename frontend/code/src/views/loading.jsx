import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { motion } from "motion/react";
import Header from "../components/header";
import PageTransition from "../components/PageTransition";
import { useT } from "../utils/hooks/useT";

const REDIRECT_MS = 2500;

export default function LoadingScreen() {
    const navigate = useNavigate();
    const { t } = useT();
    const [dots, setDots] = useState("");
    const [step, setStep] = useState(0);

    useEffect(() => {
        const dotsInterval = setInterval(() => setDots((d) => (d.length >= 3 ? "" : d + ".")), 400);
        const redirect = setTimeout(() => navigate("/game"), REDIRECT_MS);
        return () => {
            clearInterval(dotsInterval);
            clearTimeout(redirect);
        };
    }, [navigate]);

    // Recorre el array de mensajes de arranque repartido en el tiempo de carga
    useEffect(() => {
        const total = t.loading.messages.length;
        const interval = setInterval(() => setStep((s) => Math.min(s + 1, total - 1)), REDIRECT_MS / total);
        return () => clearInterval(interval);
    }, [t.loading.messages.length]);

    return (
        <PageTransition>
            <Header menu={false} />

            <div className="flex flex-1 flex-col items-center justify-center gap-6">
                <div className="cp-spinner" />

                <p className="font-display text-xl font-bold uppercase tracking-widest text-cp-yellow">
                    {t.loading.label}{dots}
                </p>

                {/* Barra de progreso */}
                <div className="h-1.5 w-64 overflow-hidden border border-cp-cyan/40">
                    <motion.div
                        className="h-full bg-cp-cyan shadow-neon-cyan"
                        initial={{ width: "0%" }}
                        animate={{ width: "100%" }}
                        transition={{ duration: REDIRECT_MS / 1000, ease: "easeInOut" }}
                    />
                </div>

                <p className="h-5 text-sm text-cp-green">
                    <span className="text-cp-yellow">&gt; </span>
                    {t.loading.messages[step]}
                </p>
            </div>
        </PageTransition>
    );
}
