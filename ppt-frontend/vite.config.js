import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    // Forward API calls to FastAPI, so no CORS setup is needed in development.
    proxy: { "/generate": "http://127.0.0.1:8000" },
  },
});
