import { useEffect, useState } from "react";

function HistoryPage() {
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      setError("Please login to view your prediction history.");
      return;
    }

    fetch("http://localhost:8000/history", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then(async (response) => {
        if (!response.ok) {
          const data = await response.json();
          throw new Error(data.detail || "Unable to load history");
        }
        return response.json();
      })
      .then((data) => setHistory(data.history))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="rounded-xl bg-white p-6 shadow-sm">
      <h2 className="text-2xl font-semibold">Prediction History</h2>
      {error ? (
        <p className="mt-4 text-slate-600">{error}</p>
      ) : (
        <div className="mt-4 space-y-4">
          {history.length === 0 ? (
            <p className="text-slate-600">No predictions found.</p>
          ) : (
            history.map((item) => (
              <div key={item.id} className="rounded-xl border border-slate-200 p-4">
                <p><strong>Prediction:</strong> {item.prediction_text}</p>
                <p><strong>Confidence:</strong> {(item.confidence * 100).toFixed(1)}%</p>
                <p><strong>When:</strong> {new Date(item.created_at).toLocaleString()}</p>
              </div>
            ))
          )}
        </div>
      )}
    </div>
  );
}

export default HistoryPage;
