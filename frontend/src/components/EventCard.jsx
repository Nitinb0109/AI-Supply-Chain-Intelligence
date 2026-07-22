export default function EventCard({ event }) {

  if (!event) {
    return (
      <div className="bg-slate-800 rounded-xl p-6">
        <h2 className="text-xl mb-4">Current Event</h2>
        <p>Loading event data...</p>
      </div>
    );
  }

  return (

    <div className="bg-slate-800 rounded-xl p-6">

      <h2 className="text-xl mb-4">

        Current Event

      </h2>

      <p><b>Country:</b> {event.country || "N/A"}</p>

      <p><b>Route:</b> {event.route || "N/A"}</p>

      <p><b>Commodity:</b> {event.commodity || "N/A"}</p>

      <p><b>Severity:</b> {event.severity || "N/A"}</p>

    </div>

  );

}