import { useState } from "react";
import { motion } from "motion/react";

// Variantes de cybercore-css (cyber-btn). `type` conserva los nombres anteriores.
const VARIANTS = {
    success: "cyber-btn--green",
    error: "cyber-btn--magenta",
    warning: "",
    info: "cyber-btn--outline",
    none: "cyber-btn--outline",
};

export default function Button({ text, textRunning, type = "success", onClick, className = "", ...props }) {
    const [clicked, setClicked] = useState(false);

    const handleClick = (event) => {
        setClicked(true);
        setTimeout(() => setClicked(false), 2000);
        if (onClick) onClick(event);
    };

    return (
        <motion.button
            whileHover={props.disabled ? undefined : { scale: 1.04 }}
            whileTap={props.disabled ? undefined : { scale: 0.95 }}
            transition={{ type: "spring", stiffness: 400, damping: 20 }}
            {...props}
            onClick={handleClick}
            className={`cyber-btn ${VARIANTS[type] ?? ""} disabled:cursor-not-allowed disabled:opacity-40 ${className}`}
        >
            {clicked && textRunning ? textRunning : text}
        </motion.button>
    );
}
