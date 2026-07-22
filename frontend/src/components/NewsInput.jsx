import { useState } from "react";

export default function NewsInput({ onAnalyze, loading }) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  return (
    <div className="bg-slate-800 rounded-xl p-6 mb-6">

      <h2 className="text-2xl font-semibold mb-4">
        Analyze News
      </h2>

      <input
        className="w-full rounded-lg bg-slate-900 p-3 mb-4 outline-none"
        placeholder="News title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
      />

      <textarea
        rows={5}
        className="w-full rounded-lg bg-slate-900 p-3 outline-none"
        placeholder="Paste the news article..."
        value={description}
        onChange={(e) => setDescription(e.target.value)}
      />

      <button
        onClick={() =>
          onAnalyze({
            title,
            description,
          })
        }
        disabled={loading}
        className="mt-4 bg-cyan-500 hover:bg-cyan-600 px-6 py-3 rounded-lg font-semibold"
      >
        {loading ? "Analyzing..." : "Analyze"}
      </button>
    </div>
  );
}