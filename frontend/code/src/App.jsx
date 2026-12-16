import { useEffect } from "react";
import { BrowserRouter as Router, Routes, Route, Navigate, useLocation } from "react-router-dom";
import { AnimatePresence, MotionConfig } from "motion/react";
import CodeEditor from "./views/game";
import { ProtectedRoute } from "./utils/session";
import Home from "./views/home";
import LoadingScreen from "./views/loading";
import Login from "./views/login";
import GameHistory from "./views/gameHistory";
import Footer from "./components/footer";
import MatrixRain from "./components/MatrixRain";
import { useLanguageStore } from "./store/languageStore";

// Cada página se anima al entrar y al salir (ver components/PageTransition.jsx)
function AnimatedRoutes() {
  const location = useLocation();
  return (
    <AnimatePresence mode="wait">
      <Routes location={location} key={location.pathname}>
        <Route path="/login" element={<Login />} />
        <Route path="/" element={<Navigate to="/login" />} />

        {/* Protected routes */}
        <Route element={<ProtectedRoute />}>
          <Route path="/home" element={<Home />} />
          <Route path="/game_history" element={<GameHistory />} />
          <Route path="/game" element={<CodeEditor />} />
          <Route path="/loading" element={<LoadingScreen />} />
        </Route>
      </Routes>
    </AnimatePresence>
  );
}

function App() {
  const language = useLanguageStore((state) => state.language);

  // Mantiene <html lang="..."> en sync con el idioma elegido (accesibilidad y traductores)
  useEffect(() => {
    document.documentElement.lang = language;
  }, [language]);

  return (
    // reducedMotion="user": si el sistema pide menos movimiento, motion desactiva las animaciones de transformación
    <MotionConfig reducedMotion="user">
      {/* Efecto Matrix: siempre en el fondo, en todas las pantallas */}
      <MatrixRain />
      <Router>
        <div className="flex min-h-screen flex-col">
          <div className="flex flex-1 flex-col">
            <AnimatedRoutes />
          </div>
          <Footer />
        </div>
      </Router>
    </MotionConfig>
  );
}

export default App;
