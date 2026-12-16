import Editor from "@monaco-editor/react";
import { AnimatePresence, motion } from "motion/react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { faPlay, faClock, faCode, faStop, faForward } from "@fortawesome/free-solid-svg-icons";
import { useEffect, useMemo, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import Button from "../components/buttons";
import { Alert } from "../components/alerts";
import { Modal } from "../components/modals";
import OutputConsole from "../components/console";
import TimesUpModal from "../components/timesUpModal";
import PageTransition from "../components/PageTransition";
import { connect_to_match, fetch_problems } from "../api/game";
import { getAccessToken } from "../utils/session";
import { useT } from "../utils/hooks/useT";

/*
 * Protocolo con el servidor (ver backend/routers/game.py):
 *   -> {type:"auth", token}                         primer mensaje
 *   <- {type:"ready", duration, debug}              el servidor arranca su reloj
 *   -> {type:"submit_code", data:{problem_id, code}}
 *   <- {type:"success"|"error", code, params, ...}  `code` + `params` se traducen en el cliente
 *   -> {type:"skip"} / <- {type:"skipped"}          solo en modo debug
 *   <- {type:"time_up", solved}                     el servidor guarda la partida y cierra
 * El reloj de esta pantalla es solo visual: la fuente de verdad es el servidor.
 */

// Tema del editor a juego con el resto de la interfaz
const defineCyberTheme = (monaco) => {
    monaco.editor.defineTheme("coderun-cyber", {
        base: "vs-dark",
        inherit: true,
        rules: [],
        colors: {
            "editor.background": "#070a11",
            "editorLineNumber.foreground": "#2b6f7a",
            "editorLineNumber.activeForeground": "#00f0ff",
            "editor.lineHighlightBackground": "#0e1622",
            "editorCursor.foreground": "#fcee0a",
            "editor.selectionBackground": "#00f0ff33",
        },
    });
};

const panelIn = (delay) => ({
    initial: { opacity: 0, y: 20 },
    animate: { opacity: 1, y: 0 },
    transition: { delay, type: "spring", stiffness: 220, damping: 26 },
});

export default function CodeEditor() {
    const navigate = useNavigate();
    const { t } = useT();

    // Websocket
    const ws = useRef(null);
    const closedByUs = useRef(false);
    const matchOver = useRef(false);
    const endsAt = useRef(null);
    const [phase, setPhase] = useState("connecting"); // connecting | playing | over
    const [debug, setDebug] = useState(false);
    const [noConnection, setNoConnection] = useState(false);
    const [running, setRunning] = useState(false);

    // Modals
    const [showStopModal, setShowStopModal] = useState(false);

    // Problems and code state
    const [problems, setProblems] = useState([]);
    const [current, setCurrent] = useState(0);
    const [time, setTime] = useState(null);
    const [error, setError] = useState(false);
    const [code, setCode] = useState("");
    const [solved, setSolved] = useState(0);
    // Lo que muestra la consola se guarda como datos y se convierte a texto al pintar,
    // así cambia de idioma al instante si el usuario usa el selector durante la partida.
    const [consoleState, setConsoleState] = useState({ kind: "idle" });

    const fetchingMore = useRef(false);
    const exhausted = useRef(false);

    // Fetch first batch of problems
    useEffect(() => {
        fetch_problems()
            .then((response) => setProblems(response.data))
            .catch(() => setError(true));
    }, []);

    // Prefetch more problems when the player is about to run out
    useEffect(() => {
        if (problems.length === 0 || exhausted.current || fetchingMore.current) return;
        if (problems.length - current > 2) return;
        fetchingMore.current = true;
        fetch_problems({ exclude: problems.map((p) => p.id) })
            .then((response) => {
                if (response.data.length === 0) exhausted.current = true;
                else setProblems((prev) => [...prev, ...response.data]);
            })
            .catch(() => {})
            .finally(() => { fetchingMore.current = false; });
    }, [problems, current]);

    // Starter code for the current problem
    useEffect(() => {
        if (problems[current]) {
            setCode(`def ${problems[current].function}:\n    pass`);
        }
    }, [current, problems]);

    // Visual countdown, based on the moment the server said the match started
    useEffect(() => {
        if (phase !== "playing") return;
        const tick = () => setTime(Math.max(0, Math.ceil((endsAt.current - Date.now()) / 1000)));
        tick();
        const timer = setInterval(tick, 250);
        return () => clearInterval(timer);
    }, [phase]);

    // WebSocket connection
    useEffect(() => {
        const socket = new WebSocket(connect_to_match());
        ws.current = socket;

        socket.onopen = () => {
            // The token goes in the first message, never in the URL (URLs end up in logs)
            socket.send(JSON.stringify({ type: "auth", token: getAccessToken() }));
        };

        socket.onmessage = (event) => {
            let data;
            try { data = JSON.parse(event.data); } catch { return; }

            switch (data.type) {
                case "ready":
                    endsAt.current = Date.now() + data.duration * 1000;
                    setDebug(Boolean(data.debug));
                    setPhase("playing");
                    break;
                case "success":
                    setRunning(false);
                    setSolved(data.solved);
                    setConsoleState({ kind: "server", data, next: true });
                    setCurrent((prev) => prev + 1);
                    break;
                case "error":
                    setRunning(false);
                    setConsoleState({ kind: "server", data });
                    break;
                case "skipped":
                    setRunning(false);
                    setConsoleState({ kind: "skipped" });
                    setCurrent((prev) => prev + 1);
                    break;
                case "time_up":
                    matchOver.current = true;
                    setRunning(false);
                    setSolved(data.solved);
                    setTime(0);
                    setPhase("over");
                    break;
                default:
                    break;
            }
        };

        socket.onclose = () => {
            if (!closedByUs.current && !matchOver.current) setNoConnection(true);
        };

        return () => {
            closedByUs.current = true;
            socket.close();
        };
    }, []);

    const handleStopConfirm = () => navigate("/home");

    const handleRunCode = () => {
        const problem = problems[current];
        if (!problem || phase !== "playing" || running) return;
        if (!code.trim()) {
            setConsoleState({ kind: "empty" });
            return;
        }
        setRunning(true);
        setConsoleState({ kind: "running" });
        ws.current.send(JSON.stringify({
            type: "submit_code",
            data: { problem_id: problem.id, code },
        }));
    };

    // Solo existe en modo debug (el servidor también lo comprueba)
    const handleSkip = () => {
        if (!debug || phase !== "playing") return;
        ws.current.send(JSON.stringify({ type: "skip" }));
    };

    const problem = problems[current];
    const outOfProblems = problems.length > 0 && current >= problems.length;
    const lowTime = time !== null && time <= 10 && phase === "playing";
    const clock = time === null
        ? "--:--"
        : `${Math.floor(time / 60).toString().padStart(2, "0")}:${(time % 60).toString().padStart(2, "0")}`;

    // Texto de la consola en el idioma actual
    const outputText = useMemo(() => {
        const g = t.game;
        switch (consoleState.kind) {
            case "running": return g.console.running;
            case "empty": return g.server.empty_code({});
            case "skipped": return g.skipped;
            case "server": {
                const { data, next } = consoleState;
                const format = g.server[data.code];
                let text = format ? format(data.params || {}) : (data.output || data.message || g.genericError);
                if (data.stdout) text += `\n--- ${g.yourOutput} ---\n${data.stdout}`;
                if (next) text += `\n${g.nextProblem}`;
                return text;
            }
            default: return "";
        }
    }, [consoleState, t]);

    return (
        <PageTransition>
            {/* Connection lost */}
            <Modal
                open={noConnection}
                onClose={() => navigate("/home")}
                title={t.game.connectionLost.title}
                danger
                footer={
                    <>
                        <Button text={t.game.connectionLost.home} onClick={() => navigate("/home")} type="error"/>
                        <Button text={t.game.connectionLost.retry} onClick={() => window.location.reload()} type="none"/>
                    </>
                }
            >
                <p className="mb-3 text-sm">{t.game.connectionLost.body}</p>
            </Modal>

            {/* Error alert*/}
            <AnimatePresence>
                {error && (
                    <Alert
                        type="error"
                        title={t.game.errorTitle}
                        message={t.game.fetchError}
                        onClose={() => setError(false)}
                    />
                )}
            </AnimatePresence>

            {/* Navbar */}
            <motion.div
                initial={{ y: -30, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                className="flex items-center justify-between border-b border-cp-cyan/30 bg-black/70 px-6 py-4 backdrop-blur-sm"
            >
                <h1 className="font-display text-3xl font-extrabold uppercase tracking-widest text-cp-yellow">
                    <FontAwesomeIcon icon={faCode} className="mr-3 text-cp-cyan" />
                    CodeRun
                </h1>
                <div className="flex items-center gap-4">
                    {debug && (
                        <motion.span
                            animate={{ opacity: [1, 0.4, 1] }}
                            transition={{ duration: 1.4, repeat: Infinity }}
                            className="border border-cp-magenta bg-cp-magenta/15 px-2 py-1 font-display text-xs font-bold uppercase tracking-widest text-cp-magenta"
                        >
                            {t.game.debugBadge}
                        </motion.span>
                    )}
                    <span className="font-display text-lg text-cp-green">
                        {t.game.solved}: <motion.span key={solved} initial={{ scale: 1.6 }} animate={{ scale: 1 }} className="inline-block font-bold">{solved}</motion.span>
                    </span>
                    <motion.div
                        animate={lowTime ? { scale: [1, 1.08, 1] } : { scale: 1 }}
                        transition={lowTime ? { duration: 0.8, repeat: Infinity } : {}}
                        className={`border px-3 py-2 font-display text-3xl font-bold ${
                            lowTime
                                ? "border-cp-magenta bg-cp-magenta/15 text-cp-magenta shadow-neon-magenta"
                                : "border-cp-green/60 bg-cp-green/10 text-cp-green"
                        }`}
                    >
                        <FontAwesomeIcon icon={faClock} className="mr-2" />
                        {clock}
                    </motion.div>
                </div>
            </motion.div>

            {/* Toolbar */}
            <div className="flex items-center justify-between gap-3 border-b border-cp-cyan/20 bg-black/60 px-4 py-2 backdrop-blur-sm">
                <div className="flex justify-center gap-2">
                    <Button
                        text={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faStop} className="mr-2" />{t.game.endMatch}</span>}
                        textRunning={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faStop} className="mr-2" />{t.game.ending}</span>}
                        type="error"
                        onClick={() => setShowStopModal(true)}
                    />
                </div>
                <div className="flex items-center gap-2">
                    {/* Botón de depuración: solo aparece si el servidor está en modo debug */}
                    {debug && (
                        <Button
                            onClick={handleSkip}
                            disabled={phase !== "playing" || !problem}
                            type="warning"
                            text={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faForward} className="mr-2" />{t.game.skip}</span>}
                            textRunning={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faForward} className="mr-2" />{t.game.skipping}</span>}
                        />
                    )}
                    <Button
                        onClick={handleRunCode}
                        disabled={phase !== "playing" || running || !problem}
                        text={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faPlay} className="mr-2" />{t.game.run}</span>}
                        textRunning={<span className="flex items-center justify-center font-bold"><FontAwesomeIcon icon={faPlay} className="mr-2" />{t.game.running}</span>}
                    />
                </div>
            </div>

            <div className="grid flex-1 grid-cols-5 gap-4 p-4">

                <motion.div {...panelIn(0.1)} className="cp-panel col-span-2 p-4 text-cyan-50">
                    <div>
                        <h1 className="mb-4 font-display text-2xl font-bold uppercase tracking-wider text-cp-yellow">
                            {outOfProblems ? t.game.allSolved : problem?.title || t.game.loadingProblem}
                        </h1>
                        <p className="mb-4 text-cyan-100/80">
                            {outOfProblems ? t.game.waitTimer : problem?.description || ""}
                        </p>
                    </div>
                    <AnimatePresence mode="wait">
                        {problem && (
                            <motion.div
                                key={problem.id}
                                initial={{ opacity: 0, x: 20 }}
                                animate={{ opacity: 1, x: 0 }}
                                exit={{ opacity: 0, x: -20 }}
                                transition={{ duration: 0.2 }}
                            >
                                <h2 className="mb-2 font-display text-lg font-bold uppercase tracking-widest text-cp-cyan">{t.game.example}</h2>
                                <p className="mb-2 border border-cp-cyan/30 bg-black/40 p-4">
                                    {problem.examples?.split("Output:")[0] || "—"}
                                </p>
                                <p className="mb-2 border border-cp-cyan/30 bg-black/40 p-4">
                                    {t.game.outputLabel}{problem.examples?.split("Output:")[1] || "—"}
                                </p>
                            </motion.div>
                        )}
                    </AnimatePresence>
                </motion.div>

                <motion.div {...panelIn(0.2)} className="col-span-3 flex flex-col gap-4">
                    <div className="cp-panel overflow-hidden">
                        <div>
                            <p className="border-b border-cp-cyan/30 bg-black/40 py-1 text-center font-display text-lg font-bold uppercase tracking-widest text-cp-yellow">{t.game.pythonVersion}</p>
                            <p className="bg-black/40 py-1 text-center text-sm font-light text-cp-cyan/70">{t.game.writeHint}</p>
                        </div>
                        <Editor
                            height="300px"
                            defaultLanguage="python"
                            onChange={(value) => setCode(value ?? "")}
                            value={code}
                            beforeMount={defineCyberTheme}
                            theme="coderun-cyber"
                            options={{
                                fontSize: 14,
                                minimap: { enabled: false },
                                scrollBeyondLastLine: false,
                                lineNumbers: "on",
                                renderLineHighlight: "all",
                                wordWrap: "on",
                                padding: { top: 16, bottom: 16 },
                            }}
                        />
                    </div>

                    {/* Output console */}
                    <OutputConsole output={outputText} />
                </motion.div>
            </div>

            {/* Modals */}
            <Modal
                open={showStopModal}
                onClose={() => setShowStopModal(false)}
                title={t.game.stopModal.title}
                danger
                footer={
                    <>
                        <Button text={t.game.stopModal.cancel} onClick={() => setShowStopModal(false)} type="none"/>
                        <Button text={t.game.stopModal.confirm} type="error" onClick={handleStopConfirm}/>
                    </>
                }
            >
                <p className="mb-3 text-sm">{t.game.stopModal.body}</p>
            </Modal>

            <TimesUpModal open={phase === "over"} solved={solved} onHome={() => navigate("/home")} />
        </PageTransition>
    );
}
