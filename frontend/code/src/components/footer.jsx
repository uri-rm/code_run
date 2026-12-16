import { motion } from "motion/react";
import { useT } from "../utils/hooks/useT";

export default function Footer() {
    const { t } = useT();
    return (
        <motion.footer
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.75 }}
            className="flex justify-between border-t border-cp-cyan/20 bg-black/70 px-6 py-3 backdrop-blur-sm"
        >
            <span className="font-mono text-xs text-cp-cyan/50">{t.footer.copyright}</span>
            <span className="font-mono text-xs text-cp-cyan/50">{t.footer.slogan}</span>
        </motion.footer>
    );
}
