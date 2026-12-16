import { useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faCode, faBars, faTimes, faSignOutAlt, faHome, faHistory } from "@fortawesome/free-solid-svg-icons";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../utils/hooks/useAuth";
import { useT } from "../utils/hooks/useT";
import LanguageSwitcher from "./LanguageSwitcher";

export default function Header({ menu = true }) {
    const navigate = useNavigate();
    const { t } = useT();
    const [isOpen, setIsOpen] = useState(false);
    const { logout } = useAuth();

    const handleLogout = () => {
        logout();
        setIsOpen(false);
    };

    const routes = [
        { label: t.header.home, icon: faHome, path: "/home" },
        { label: t.header.history, icon: faHistory, path: "/game_history" },
    ];

    return (
        <>
            <motion.header
                initial={{ y: -40, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ type: "spring", stiffness: 260, damping: 24 }}
                className="flex items-center justify-between border-b border-cp-cyan/30 bg-black/70 px-6 py-4 backdrop-blur-sm"
            >
                <h1 className="flex items-center font-display text-2xl font-extrabold uppercase tracking-widest text-cp-yellow">
                    <FontAwesomeIcon icon={faCode} className="mr-3 text-cp-cyan" />
                    <span className="cyber-glitch" data-text="CodeRun">CodeRun</span>
                </h1>
                <div className="flex items-center gap-4">
                    <LanguageSwitcher />
                    <span className="hidden border border-cp-cyan/30 px-3 py-1 text-xs text-cp-cyan/60 sm:inline">v1.2.0</span>
                    {menu && (
                        <button
                            type="button"
                            onClick={() => setIsOpen(true)}
                            aria-label={t.header.openMenu}
                            className="text-cp-cyan/70 transition-colors hover:text-cp-cyan"
                        >
                            <FontAwesomeIcon icon={faBars} size="lg" />
                        </button>
                    )}
                </div>
            </motion.header>

            {/* Off-canvas menu */}
            <AnimatePresence>
                {isOpen && (
                    <>
                        <motion.div
                            key="overlay"
                            className="fixed inset-0 z-40 bg-black/70"
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            exit={{ opacity: 0 }}
                            onClick={() => setIsOpen(false)}
                        />
                        <motion.aside
                            key="drawer"
                            className="cp-panel fixed right-0 top-0 z-50 h-full w-64"
                            initial={{ x: "100%" }}
                            animate={{ x: 0 }}
                            exit={{ x: "100%" }}
                            transition={{ type: "spring", stiffness: 320, damping: 34 }}
                        >
                            <div className="flex items-center justify-between border-b border-cp-cyan/30 p-4">
                                <h2 className="font-display text-lg font-bold uppercase tracking-widest text-cp-yellow">{t.header.menu}</h2>
                                <button
                                    type="button"
                                    onClick={() => setIsOpen(false)}
                                    aria-label={t.common.close}
                                    className="text-cp-cyan/70 transition-colors hover:text-cp-cyan"
                                >
                                    <FontAwesomeIcon icon={faTimes} size="lg" />
                                </button>
                            </div>

                            <div className="flex flex-col gap-1 px-3 py-3">
                                {routes.map(({ label, icon, path }, i) => (
                                    <motion.button
                                        key={path}
                                        type="button"
                                        initial={{ opacity: 0, x: 24 }}
                                        animate={{ opacity: 1, x: 0 }}
                                        transition={{ delay: 0.08 + i * 0.06 }}
                                        whileHover={{ x: 4 }}
                                        onClick={() => { navigate(path); setIsOpen(false); }}
                                        className="flex w-full items-center gap-3 px-3 py-2.5 text-left text-cyan-100/80 transition-colors hover:bg-cp-cyan/10 hover:text-cp-cyan"
                                    >
                                        <FontAwesomeIcon icon={icon} className="w-4 text-cp-cyan/60" />
                                        {label}
                                    </motion.button>
                                ))}

                                <div className="mt-2 border-t border-cp-cyan/20 pt-2">
                                    <motion.button
                                        type="button"
                                        initial={{ opacity: 0, x: 24 }}
                                        animate={{ opacity: 1, x: 0 }}
                                        transition={{ delay: 0.2 }}
                                        whileHover={{ x: 4 }}
                                        onClick={handleLogout}
                                        className="flex w-full items-center gap-3 border border-cp-magenta/50 bg-cp-magenta/10 px-4 py-3 text-cp-magenta transition-colors hover:bg-cp-magenta/20"
                                    >
                                        <FontAwesomeIcon icon={faSignOutAlt} />
                                        {t.header.logout}
                                    </motion.button>
                                </div>
                            </div>
                        </motion.aside>
                    </>
                )}
            </AnimatePresence>
        </>
    );
}
