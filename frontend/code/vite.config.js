import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Puerto 3000 para mantener el origen que ya tienes registrado en Google Cloud.
export default defineConfig({
  plugins: [react()],
  server: { host: true, port: 3000, strictPort: true },
  preview: { host: true, port: 3000 },
});
