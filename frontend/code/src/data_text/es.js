// Textos de la interfaz en español. Debe tener las mismas claves que en.js.
const es = {
  code: "es",
  locale: "es-ES",

  header: {
    home: "Inicio",
    history: "Historial de partidas",
    menu: "Menú",
    logout: "Cerrar sesión",
    language: "Idioma",
    openMenu: "Abrir menú",
  },

  footer: {
    copyright: "CodeRun © 2026",
    slogan: "resuelve rápido. piensa más rápido.",
  },

  common: {
    close: "Cerrar",
  },

  login: {
    title: "Entrar o registrarse",
    button: "Continuar con Google",
    signingIn: "Iniciando sesión...",
    errorTitle: "Error de inicio de sesión",
    authFailed: "La autenticación falló. Inténtalo de nuevo.",
    googleFailed: "La autenticación con Google falló. Revisa tu conexión e inténtalo de nuevo.",
  },

  home: {
    badge: "◉ programación competitiva",
    tagline: "5 minutos. todos los retos que puedas.",
    stats: [
      { label: "tiempo límite", value: "5:00" },
      { label: "lenguaje", value: "Py" },
    ],
    start: "$ iniciar_juego",
    starting: "cargando...",
    hint: "haz clic para empezar",
    welcomeTitle: "Sesión iniciada",
    welcomeMessage: "¡Bienvenido a CodeRun! ¿Listo para programar?",
  },

  loading: {
    label: "cargando",
    messages: [
      "iniciando sandbox...",
      "compilando retos...",
      "sincronizando enlace neuronal...",
      "encendiendo la matrix...",
      "listo.",
    ],
  },

  history: {
    back: "volver al inicio",
    titleA: "Historial",
    titleB: "de partidas",
    tagline: "tus partidas anteriores. cada reto. cada resultado.",
    stats: { total: "partidas totales", best: "mejor partida" },
    solved: (n) => `${n} ${n === 1 ? "resuelto" : "resueltos"}`,
    loading: "cargando...",
    failed: "no se pudieron cargar las partidas.",
    retry: "reintentar →",
    empty: "aún no has jugado ninguna partida.",
    startFirst: "$ iniciar_primera_partida →",
    unknownDate: "desconocida",
  },

  game: {
    solved: "Resueltos",
    endMatch: "TERMINAR",
    ending: "Terminando....",
    run: "EJECUTAR",
    running: "Ejecutando...",
    skip: "SALTAR",
    skipping: "Saltando...",
    debugBadge: "MODO DEBUG",
    pythonVersion: "Python 3.11",
    writeHint: "¡¡¡Escribe tu solución dentro de la función!!!",
    loadingProblem: "Cargando reto...",
    allSolved: "¡Resolviste todos los retos disponibles!",
    waitTimer: "Espera a que termine el tiempo para guardar tu partida.",
    example: "Ejemplo",
    outputLabel: "Salida:",
    fetchError: "No se pudieron cargar los retos. Recarga la partida e inténtalo de nuevo.",
    errorTitle: "Error",
    genericError: "Algo salió mal",
    yourOutput: "tu salida",
    nextProblem: "Pasando al siguiente reto...",
    skipped: "Reto saltado (modo debug).",
    console: {
      title: "consola de salida",
      live: "● en vivo",
      waiting: "Esperando salida...",
      running: "Ejecutando...",
    },
    stopModal: {
      title: "¿Terminar la partida?",
      body: "¿Seguro que quieres terminar esta partida? Tu progreso no se guardará.",
      cancel: "Cancelar",
      confirm: "Terminar partida",
    },
    connectionLost: {
      title: "Conexión perdida",
      body: "No se pudo mantener la conexión con el servidor (o ya tienes una partida abierta en otra pestaña). Vuelve al inicio o reintenta.",
      home: "Volver al inicio",
      retry: "Reintentar",
    },
    timesUp: {
      title: "¡Se acabó el tiempo!",
      intro: "La partida terminó. Resolviste",
      unit: (n) => (n === 1 ? "reto" : "retos"),
      saved: "Tu partida se guardó en tu historial.",
      home: "Volver al inicio",
    },
    // Mensajes del servidor, indexados por el `code` que envía el backend.
    server: {
      ok: ({ count }) => `Los ${count} tests pasaron`,
      wrong_answer: ({ test, call, got }) => `Respuesta incorrecta en el test ${test}: ${call} devolvió ${got}`,
      runtime_error: ({ test, call, error }) => `Error de ejecución en el test ${test}: ${call} -> ${error}`,
      error: ({ error }) => error || "El programa terminó sin devolver un resultado.",
      timeout: ({ seconds }) => `Tiempo límite excedido (${seconds} s). Revisa si hay bucles infinitos.`,
      killed: () => "Proceso terminado (límite de memoria excedido).",
      empty_code: () => "Escribe algo de código",
      code_too_long: ({ max }) => `Código demasiado largo (máximo ${max} caracteres)`,
      unknown_problem: () => "Reto desconocido",
      invalid_message: () => "Mensaje inválido",
      rate_limited: () => "Más despacio: espera un segundo entre envíos",
      unavailable: () => "El ejecutor de código no está disponible en este momento",
      debug_only: () => "Saltar retos solo está disponible en modo debug",
    },
  },
};

export default es;
