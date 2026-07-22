import { FiShield } from "react-icons/fi";

export default function Navbar() {
  return (
    <nav className="bg-slate-900 border-b border-slate-700 px-8 py-4 flex justify-between items-center">

      <div className="flex items-center gap-3">

        <FiShield
         size={34}
         className="text-cyan-400"
        />

        <div>
          <h1 className="text-2xl font-bold text-white">
            AI Supply Chain Intelligence
          </h1>

          <p className="text-slate-400 text-sm">
            GraphRAG + FastAPI + Gemini
          </p>
        </div>

      </div>

      <div className="text-green-400 font-semibold">
        ● Backend Connected
      </div>

    </nav>
  );
}