import { useState } from "react";
import { motion } from "framer-motion";
import ReactMarkdown from "react-markdown";
import ScrollToBottom from "react-scroll-to-bottom";
import {
  Send,
  Moon,
  Sun,
  BrainCircuit,
  Database,
  Cloud,
  Code2,
  ShieldCheck,
  ServerCog,
  FileCode2,
  Activity,
} from "lucide-react";

function App() {
  const [darkMode, setDarkMode] = useState(true);
  const [pregunta, setPregunta] = useState("");
  const [loading, setLoading] = useState(false);

  const [mensajes, setMensajes] = useState([
    {
      tipo: "ia",
      texto:
        "Hola, soy **Beara**, tu Arquitecto IA para sistemas bancarios digitales. Puedo ayudarte con arquitectura, código, infraestructura, trazabilidad e impacto.",
    },
  ]);

  const enviarPregunta = async () => {
    if (!pregunta.trim() || loading) return;

    const textoPregunta = pregunta.trim();

    setMensajes((prev) => [
      ...prev,
      { tipo: "user", texto: textoPregunta },
    ]);

    setPregunta("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/preguntar", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          pregunta: textoPregunta,
        }),
      });

      const data = await response.json();

      setMensajes((prev) => [
        ...prev,
        {
          tipo: "ia",
          texto: data.respuesta || "Beara no devolvió respuesta.",
        },
      ]);
    } catch (error) {
      setMensajes((prev) => [
        ...prev,
        {
          tipo: "ia",
          texto: "Error conectando con Beara: " + error.message,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const theme = darkMode
    ? "bg-[#030303] text-white"
    : "bg-[#f7f3ea] text-[#17120b]";

  return (
    <div className={`min-h-screen ${theme} overflow-hidden`}>
      <div className="absolute inset-0 pointer-events-none bg-[radial-gradient(circle_at_top,rgba(212,175,55,0.18),transparent_35%)]" />

      <div className="relative grid grid-cols-[310px_1fr_360px] min-h-screen">

        {/* SIDEBAR */}
        <aside className="border-r border-yellow-700/20 p-6 flex flex-col justify-between bg-black/40 backdrop-blur-xl">
          <div>
            <motion.div
              initial={{ opacity: 0, y: -25 }}
              animate={{ opacity: 1, y: 0 }}
              className="rounded-[32px] border border-yellow-600/30 bg-gradient-to-br from-yellow-900/20 to-black p-6 shadow-[0_0_80px_rgba(212,175,55,0.10)]"
            >
              <img
                src="/logo.png"
                alt="Beara Logo"
                className="w-44 h-44 object-cover mx-auto rounded-full border border-yellow-500/40 shadow-[0_0_60px_rgba(212,175,55,0.25)]"
              />

              <h1 className="text-center mt-5 text-4xl tracking-[12px] font-bold text-yellow-400">
                BEARA
              </h1>

              <p className="text-center text-sm text-zinc-400 mt-2">
                Arquitecto IA
              </p>
            </motion.div>

            <nav className="mt-8 space-y-3">
              <MenuItem icon={<BrainCircuit size={19} />} text="Chat Arquitecto" />
              <MenuItem icon={<Database size={19} />} text="Diccionario de Datos" />
              <MenuItem icon={<Cloud size={19} />} text="Infraestructura" />
              <MenuItem icon={<Code2 size={19} />} text="Código Fuente" />
              <MenuItem icon={<ShieldCheck size={19} />} text="Trazabilidad" />
            </nav>
          </div>

          <div className="rounded-3xl border border-yellow-700/20 bg-black/50 p-5">
            <h3 className="text-yellow-400 font-bold mb-4 flex gap-2 items-center">
              <Activity size={18} /> Estado del Sistema
            </h3>

            <Status label="Groq" value="Activo" />
            <Status label="ChromaDB" value="Activo" />
            <Status label="FastAPI" value="Online" />
            <Status label="React" value="Conectado" />
          </div>
        </aside>

        {/* CENTRO */}
        <main className="p-8 flex flex-col">
          <header className="flex justify-between items-center border-b border-yellow-700/20 pb-6">
            <div>
              <h1 className="text-6xl font-bold tracking-[18px] text-yellow-400 drop-shadow">
                BEARA
              </h1>
              <p className="text-yellow-200/70 mt-2 tracking-wide">
                Arquitecto IA para Sistemas Bancarios Digitales
              </p>
            </div>

            <button
              onClick={() => setDarkMode(!darkMode)}
              className="flex items-center gap-2 px-5 py-3 rounded-2xl border border-yellow-700/30 bg-black/40 text-yellow-300 hover:bg-yellow-500/10 transition"
            >
              {darkMode ? <Sun size={18} /> : <Moon size={18} />}
              {darkMode ? "Modo claro" : "Modo oscuro"}
            </button>
          </header>

          <section className="mt-7 flex-1 rounded-[34px] border border-yellow-700/25 bg-black/45 backdrop-blur-xl p-6 shadow-[0_0_100px_rgba(212,175,55,0.06)] flex flex-col">
            <div className="flex items-center gap-4 mb-5">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-yellow-500 to-yellow-800 flex items-center justify-center shadow-[0_0_30px_rgba(212,175,55,0.35)]">
                🐻
              </div>

              <div>
                <h2 className="text-2xl font-bold text-yellow-300">
                  Chat con Beara
                </h2>
                <p className="text-sm text-zinc-400">
                  Arquitectura · Datos · Infraestructura · Código · Trazabilidad
                </p>
              </div>
            </div>

            <ScrollToBottom className="flex-1 overflow-y-auto pr-3">
              <div className="space-y-6">
                {mensajes.map((msg, index) => (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, y: 18 }}
                    animate={{ opacity: 1, y: 0 }}
                    className={`flex ${
                      msg.tipo === "user" ? "justify-end" : "justify-start"
                    }`}
                  >
                    <div
                      className={`max-w-[78%] rounded-3xl px-6 py-4 leading-7 border ${
                        msg.tipo === "user"
                          ? "bg-gradient-to-br from-yellow-400 to-yellow-700 text-black border-yellow-300 font-semibold"
                          : "bg-zinc-950/90 text-zinc-100 border-yellow-700/20"
                      }`}
                    >
                      <ReactMarkdown>{msg.texto}</ReactMarkdown>
                    </div>
                  </motion.div>
                ))}

                {loading && (
                  <motion.div
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="inline-block rounded-3xl border border-yellow-700/20 bg-zinc-950 px-6 py-4 text-yellow-300"
                  >
                    Beara está analizando arquitectura...
                  </motion.div>
                )}
              </div>
            </ScrollToBottom>

            <div className="mt-6 flex gap-4 rounded-3xl border border-yellow-700/25 bg-black/60 p-3">
              <input
                value={pregunta}
                onChange={(e) => setPregunta(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter") enviarPregunta();
                }}
                placeholder="Haz una pregunta técnica sobre arquitectura, código, datos o infraestructura..."
                className="flex-1 bg-transparent outline-none px-4 text-white placeholder:text-zinc-500"
              />

              <button
                onClick={enviarPregunta}
                disabled={loading}
                className="w-14 h-14 rounded-2xl bg-gradient-to-br from-yellow-400 to-yellow-700 text-black flex items-center justify-center hover:scale-105 transition disabled:opacity-50"
              >
                <Send />
              </button>
            </div>
          </section>
        </main>

        {/* PANEL DERECHO */}
        <aside className="border-l border-yellow-700/20 p-6 space-y-6 bg-black/30 backdrop-blur-xl">
          <RightCard title="Fuentes Cargadas" icon={<FileCode2 />}>
            <Source label="Código Fuente Git" value="Activo" />
            <Source label="Diagramas Draw.io / PNG" value="Activo" />
            <Source label="Diccionario Excel" value="Activo" />
            <Source label="Documentación MD / PDF" value="Activo" />
            <Source label="Docker / Kubernetes" value="Activo" />
          </RightCard>

          <RightCard title="Tecnologías" icon={<ServerCog />}>
            <div className="flex flex-wrap gap-3">
              {[
                "React",
                "Tailwind",
                "FastAPI",
                "Groq",
                "ChromaDB",
                "LangChain",
                "Docker",
                "Kubernetes",
              ].map((t) => (
                <span
                  key={t}
                  className="px-4 py-2 rounded-xl border border-yellow-700/25 bg-yellow-900/10 text-yellow-300 text-sm"
                >
                  {t}
                </span>
              ))}
            </div>
          </RightCard>

          <RightCard title="Casos rápidos" icon={<BrainCircuit />}>
            <Quick
              text="Trazabilidad de campo"
              setPregunta={setPregunta}
              pregunta="¿En qué archivos se usa el campo ClienteId?"
            />
            <Quick
              text="Explicación de arquitectura"
              setPregunta={setPregunta}
              pregunta="Explica la arquitectura del sistema bancario digital."
            />
            <Quick
              text="Análisis de impacto"
              setPregunta={setPregunta}
              pregunta="¿Qué impacto tendría modificar la entidad Cliente?"
            />
          </RightCard>

          <div className="rounded-[28px] border border-yellow-700/20 bg-gradient-to-br from-yellow-900/10 to-black p-6">
            <p className="text-yellow-200/80 italic">
              “Analizamos el presente, diseñamos el futuro y trazamos cada cambio con confianza.”
            </p>
            <p className="mt-4 text-yellow-400 font-bold">— BEARA</p>
          </div>
        </aside>
      </div>
    </div>
  );
}

function MenuItem({ icon, text }) {
  return (
    <button className="w-full flex items-center gap-3 px-5 py-4 rounded-2xl border border-yellow-700/15 bg-black/40 hover:bg-yellow-500/10 hover:border-yellow-500/30 transition text-zinc-200 hover:text-yellow-300">
      {icon}
      {text}
    </button>
  );
}

function Status({ label, value }) {
  return (
    <div className="flex justify-between text-sm py-2 text-zinc-300">
      <span>{label}</span>
      <span className="text-green-400">{value}</span>
    </div>
  );
}

function RightCard({ title, icon, children }) {
  return (
    <motion.div
      initial={{ opacity: 0, x: 25 }}
      animate={{ opacity: 1, x: 0 }}
      className="rounded-[28px] border border-yellow-700/20 bg-black/45 p-6 shadow-[0_0_70px_rgba(212,175,55,0.05)]"
    >
      <h3 className="flex items-center gap-3 text-yellow-300 font-bold mb-5">
        {icon}
        {title}
      </h3>
      {children}
    </motion.div>
  );
}

function Source({ label, value }) {
  return (
    <div className="flex justify-between border-b border-white/5 py-3 text-sm">
      <span className="text-zinc-200">{label}</span>
      <span className="text-green-400">{value}</span>
    </div>
  );
}

function Quick({ text, pregunta, setPregunta }) {
  return (
    <button
      onClick={() => setPregunta(pregunta)}
      className="w-full text-left mb-3 px-4 py-3 rounded-xl border border-yellow-700/25 bg-yellow-900/10 text-yellow-200 hover:bg-yellow-500/15 transition"
    >
      {text}
    </button>
  );
}

export default App;