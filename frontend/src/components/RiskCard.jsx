export default function RiskCard({ risk }) {
  if (!risk) {
    return (
      <div className="bg-slate-800 rounded-xl p-6 flex items-center justify-center h-52">
        <p className="text-slate-400">Loading Risk...</p>
      </div>
    );
  }

  const getColor = () => {
    switch (risk.risk_level?.toLowerCase()) {
      case "low":
        return "text-green-500";
      case "medium":
        return "text-yellow-400";
      case "high":
        return "text-orange-500";
      case "critical":
        return "text-red-500";
      default:
        return "text-cyan-400";
    }
  };

  return (
    <div className="bg-slate-800 rounded-xl p-6 shadow-lg hover:shadow-cyan-500/20 transition-all duration-300">

      <p className="text-slate-400 text-lg mb-4">
        Risk Score
      </p>

      <h1 className={`text-7xl font-bold ${getColor()}`}>
        {risk.risk_score}
      </h1>

      <p className={`text-xl mt-3 font-semibold ${getColor()}`}>
        {risk.risk_level}
      </p>

    </div>
  );
}