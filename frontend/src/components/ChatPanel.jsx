import { useState } from "react";
import api from "../services/api";

export default function ChatPanel({ context }) {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const askAI = async () => {
    const trimmedQuestion = question.trim();
    if (!trimmedQuestion) return;

    const userMessage = {
      role: "user",
      text: trimmedQuestion,
    };

    setMessages((prev) => [...prev, userMessage]);
    setQuestion("");
    setLoading(true);

    try {
      const response = await api.post("/chat", {
        question: trimmedQuestion,
        context,
      });

      const aiMessage = {
        role: "assistant",
        text: response.data.answer || "I could not generate a summary right now.",
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (err) {
      console.error(err);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "I could not reach the AI service. Please try again in a moment.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-slate-800 rounded-xl h-full flex flex-col">

      <div className="p-4 border-b border-slate-700">
        <h2 className="text-xl font-bold">
          AI Copilot
        </h2>
      </div>

      <div className="flex-1 overflow-y-auto p-4 space-y-3">

        {messages.length === 0 && (
          <div className="text-slate-400">
            Ask me anything about the current analysis.
          </div>
        )}

        {messages.map((msg, index) => (
          <div
            key={index}
            className={`rounded-lg p-3 ${
              msg.role === "user"
                ? "bg-cyan-600 ml-6"
                : "bg-slate-700 mr-6"
            } whitespace-pre-wrap`}
          >
            {msg.text}
          </div>
        ))}

        {loading && (
          <div className="rounded-lg p-3 bg-slate-700 mr-6 text-slate-300">
            Generating summary...
          </div>
        )}

      </div>

      <div className="p-4 border-t border-slate-700">

        <textarea
          rows={3}
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          className="w-full bg-slate-900 rounded-lg p-3 outline-none resize-none"
          placeholder="Ask about the supply chain..."
        />

        <button
          onClick={askAI}
          disabled={loading}
          className="w-full mt-3 bg-cyan-500 hover:bg-cyan-600 rounded-lg py-3 font-semibold"
        >
          {loading ? "Thinking..." : "Send"}
        </button>

      </div>

    </div>
  );
}
