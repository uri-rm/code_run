import { useEffect, useRef } from "react";

const GLYPHS = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789<>/{}[]=+*#$%&";
// Sobre todo cian y verde neón; de vez en cuando magenta o amarillo
const PALETTE = ["#00f0ff", "#00f0ff", "#00f0ff", "#05ffa1", "#05ffa1", "#ff2a6d", "#fcee0a"];
const BACKGROUND = "5, 6, 10";

const pick = (list) => list[Math.floor(Math.random() * list.length)];

/**
 * Lluvia de código estilo Matrix. Va fija detrás de toda la app (z-0), no recibe clics,
 * se pausa cuando la pestaña no está visible y respeta `prefers-reduced-motion`
 * (en ese caso dibuja un fotograma estático).
 */
export default function MatrixRain({ fontSize = 16, frameMs = 55, opacity = 0.5 }) {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    const ctx = canvas?.getContext("2d");
    if (!canvas || !ctx) return undefined;

    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let width = 0;
    let height = 0;
    let columns = 0;
    let drops = [];
    let colors = [];
    let rafId = 0;
    let last = 0;

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = `rgb(${BACKGROUND})`;
      ctx.fillRect(0, 0, width, height);
      columns = Math.ceil(width / fontSize);
      drops = Array.from({ length: columns }, () => -Math.floor(Math.random() * (height / fontSize)));
      colors = Array.from({ length: columns }, () => pick(PALETTE));
    };

    const step = () => {
      // Velo translúcido: deja la "estela" de cada letra
      ctx.fillStyle = `rgba(${BACKGROUND}, 0.1)`;
      ctx.fillRect(0, 0, width, height);
      ctx.font = `${fontSize}px "Share Tech Mono", monospace`;
      for (let i = 0; i < columns; i += 1) {
        const y = drops[i] * fontSize;
        if (y > 0) {
          ctx.fillStyle = colors[i];
          ctx.fillText(pick(GLYPHS), i * fontSize, y);
        }
        if (y > height && Math.random() > 0.975) {
          drops[i] = 0;
          colors[i] = pick(PALETTE);
        }
        drops[i] += 1;
      }
    };

    const loop = (time) => {
      rafId = requestAnimationFrame(loop);
      if (time - last < frameMs) return;
      last = time;
      step();
    };

    const onVisibility = () => {
      cancelAnimationFrame(rafId);
      if (!document.hidden && !reduceMotion) rafId = requestAnimationFrame(loop);
    };

    resize();
    if (reduceMotion) {
      for (let n = 0; n < 80; n += 1) step();
    } else {
      rafId = requestAnimationFrame(loop);
    }
    window.addEventListener("resize", resize);
    document.addEventListener("visibilitychange", onVisibility);

    return () => {
      cancelAnimationFrame(rafId);
      window.removeEventListener("resize", resize);
      document.removeEventListener("visibilitychange", onVisibility);
    };
  }, [fontSize, frameMs]);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      className="fixed inset-0 z-0 h-full w-full pointer-events-none"
      style={{ opacity }}
    />
  );
}
