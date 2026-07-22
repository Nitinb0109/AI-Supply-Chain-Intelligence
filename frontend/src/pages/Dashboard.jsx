import { useEffect, useState } from "react";

import Navbar from "../components/Navbar";
import NewsInput from "../components/NewsInput";
import RiskCard from "../components/RiskCard";
import EventCard from "../components/EventCard";
import HistoricalNodes from "../components/HistoricalNodes";
import AIReport from "../components/AIReport";
import ChatPanel from "../components/ChatPanel";

import api from "../services/api";

export default function Dashboard() {
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState(null);

  // -------------------------------
  // Analyze News
  // -------------------------------
  const analyzeNews = async (article) => {
    try {
      setLoading(true);

      const response = await api.post("/analyze-news", article);

      console.log("BACKEND RESPONSE:");
      console.log(response);
      console.log(response.data);

      setData(response.data);

      setData(response.data);
    } catch (error) {
  console.error("FULL ERROR:", error);

  if (error.response) {
    console.log("STATUS:", error.response.status);
    console.log("DATA:", error.response.data);
    alert(`Status: ${error.response.status}`);
  } else if (error.request) {
    console.log("REQUEST:", error.request);
    alert("No response received from backend");
  } else {
    console.log("MESSAGE:", error.message);
    alert(error.message);
  }
    } finally {
      setLoading(false);
    }
  };

  // -------------------------------
  // Load Default News
  // -------------------------------
  useEffect(() => {
    analyzeNews({
      title: "Iran threatens to close Strait of Hormuz",
      description:
        "Iran threatens to close the Strait of Hormuz which could severely disrupt global oil shipments.",
    });
  }, []);

  // -------------------------------
  // Loading Screen
  // -------------------------------
  if (!data) {
    return (
      <div className="min-h-screen bg-slate-950 flex items-center justify-center">
        <h1 className="text-3xl text-cyan-400 animate-pulse">
          Loading Intelligence...
        </h1>
      </div>
    );
  }

  // -------------------------------
  // Dashboard
  // -------------------------------
  return (
    <div className="min-h-screen bg-slate-950 text-white">

      <Navbar />

      <div className="max-w-7xl mx-auto p-6">

        {/* News Input */}
        <NewsInput
          onAnalyze={analyzeNews}
          loading={loading}
        />

        {/* Main Layout */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">

          {/* Main Content */}
          <div className="lg:col-span-9">
            {/* Top Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

              <RiskCard risk={data.risk} />

              <EventCard event={data.event} />

              <AIReport report={data.ai_explanation} compact />

            </div>

            {/* Bottom Section */}
            <div className="grid grid-cols-1 gap-6 mt-6">

              {/* Supply Chain Graph */}
              <div>

                <HistoricalNodes
                  nodes={data.affected_nodes}
                />

              </div>

            </div>
          </div>

          {/* Right Sidebar (Chat) */}
          <div className="lg:col-span-3">
            <ChatPanel context={data} />
          </div>

        </div>

      </div>

    </div>
  );
}
