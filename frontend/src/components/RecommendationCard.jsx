export default function RecommendationCard({
  recommendations
}) {
  if (!recommendations) {
    return (
      <div className="bg-slate-800 rounded-xl p-6">
        <h2 className="text-xl mb-4">
          Recommendations
        </h2>
        <p>Loading recommendations...</p>
      </div>
    );
  }

  return (
    <div className="bg-slate-800 rounded-xl p-6">
      <h2 className="text-xl mb-4">
        Recommendations
      </h2>
      {recommendations.map((item, index) => (
        <div
          key={index}
          className="mb-3"
        >
          ✅ {item}
        </div>
      ))}
    </div>
  );
}