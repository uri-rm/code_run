/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        // Paleta Cyberpunk 2077 (la misma que usa cybercore-css)
        cp: {
          yellow: "#fcee0a",
          cyan: "#00f0ff",
          magenta: "#ff2a6d",
          green: "#05ffa1",
          void: "#05060a",
        },
      },
      fontFamily: {
        display: ["Orbitron", "ui-sans-serif", "system-ui", "sans-serif"],
        mono: ['"Share Tech Mono"', "ui-monospace", "SFMono-Regular", "Menlo", "monospace"],
      },
      boxShadow: {
        "neon-cyan": "0 0 14px rgba(0, 240, 255, 0.45)",
        "neon-yellow": "0 0 14px rgba(252, 238, 10, 0.45)",
        "neon-magenta": "0 0 14px rgba(255, 42, 109, 0.5)",
      },
    },
  },
  plugins: [],
};
