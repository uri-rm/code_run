// Textos de la interfaz en inglés. Para añadir un idioma: copia este archivo,
// tradúcelo y regístralo en ./index.js.
const en = {
  code: "en",
  locale: "en-US",

  header: {
    home: "Home",
    history: "Game history",
    menu: "Menu",
    logout: "Logout",
    language: "Language",
    openMenu: "Open menu",
  },

  footer: {
    copyright: "CodeRun © 2026",
    slogan: "solve fast. think faster.",
  },

  common: {
    close: "Close",
  },

  login: {
    title: "Login or Register",
    button: "Continue with Google",
    signingIn: "Signing in...",
    errorTitle: "Login Error",
    authFailed: "Authentication failed. Please try again.",
    googleFailed: "Google authentication failed. Please check your connection and try again.",
  },

  home: {
    badge: "◉ competitive coding",
    tagline: "5 minutes. as many problems as you can.",
    stats: [
      { label: "time limit", value: "5:00" },
      { label: "language", value: "Py" },
    ],
    start: "$ start_game",
    starting: "loading...",
    hint: "click to begin",
    welcomeTitle: "Login Successful",
    welcomeMessage: "Welcome to CodeRun! Ready to start coding?",
  },

  loading: {
    label: "loading",
    messages: [
      "booting sandbox...",
      "compiling problem set...",
      "syncing neural link...",
      "spinning up the matrix...",
      "ready.",
    ],
  },

  history: {
    back: "back to home",
    titleA: "Game",
    titleB: "History",
    tagline: "your past runs. every problem. every output.",
    stats: { total: "total games", best: "best run" },
    solved: (n) => `${n} solved`,
    loading: "loading...",
    failed: "failed to load matches.",
    retry: "retry →",
    empty: "no games played yet.",
    startFirst: "$ start_first_game →",
    unknownDate: "unknown",
  },

  game: {
    solved: "Solved",
    endMatch: "END MATCH",
    ending: "Ending....",
    run: "RUN",
    running: "Running...",
    skip: "SKIP",
    skipping: "Skipping...",
    debugBadge: "DEBUG MODE",
    pythonVersion: "Python 3.11",
    writeHint: "Write your solution in the function!!!",
    loadingProblem: "Loading problem...",
    allSolved: "You solved every problem available!",
    waitTimer: "Wait for the timer to finish to save your run.",
    example: "Example",
    outputLabel: "Output:",
    fetchError: "Failed to fetch problems. Reload match and try again.",
    errorTitle: "Error",
    genericError: "Something went wrong",
    yourOutput: "your output",
    nextProblem: "Moving to the next problem...",
    skipped: "Problem skipped (debug mode).",
    console: {
      title: "output console",
      live: "● live",
      waiting: "Waiting for output...",
      running: "Running...",
    },
    stopModal: {
      title: "End game?",
      body: "Are you sure to end this match? Your progress won't be saved.",
      cancel: "Cancel",
      confirm: "End match",
    },
    connectionLost: {
      title: "Connection lost",
      body: "Could not keep the connection to the server (or you already have a match open in another tab). Please return to home or retry.",
      home: "Return to home",
      retry: "Retry",
    },
    timesUp: {
      title: "Time's up!",
      intro: "The match has ended. You solved",
      unit: (n) => (n === 1 ? "problem" : "problems"),
      saved: "Your run was saved to your game history.",
      home: "Return to home",
    },
    // Mensajes del servidor, indexados por el `code` que envía el backend.
    server: {
      ok: ({ count }) => `All ${count} tests passed`,
      wrong_answer: ({ test, call, got }) => `Wrong answer on test ${test}: ${call} returned ${got}`,
      runtime_error: ({ test, call, error }) => `Runtime error on test ${test}: ${call} -> ${error}`,
      error: ({ error }) => error || "The program ended without returning a result.",
      timeout: ({ seconds }) => `Time limit exceeded (${seconds}s). Check for infinite loops.`,
      killed: () => "Process killed (memory limit exceeded).",
      empty_code: () => "Type some code",
      code_too_long: ({ max }) => `Code too long (max ${max} characters)`,
      unknown_problem: () => "Unknown problem",
      invalid_message: () => "Invalid message",
      rate_limited: () => "Slow down: wait a second between submissions",
      unavailable: () => "The code runner is unavailable right now",
      debug_only: () => "Skipping is only available in debug mode",
    },
  },
};

export default en;
