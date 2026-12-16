import { motion } from "motion/react";

// Solo opacidad y desplazamiento: un `filter` o `transform` residual rompería los elementos
// `position: fixed` (modales, menú) que viven dentro de cada página.
export default function PageTransition({ children, className = "" }) {
  return (
    <motion.div
      className={`flex-1 flex flex-col ${className}`}
      initial={{ opacity: 0, y: 18 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -12 }}
      transition={{ duration: 0.35, ease: "easeOut" }}
    >
      {children}
    </motion.div>
  );
}
