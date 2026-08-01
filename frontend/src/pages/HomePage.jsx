import { useState } from "react";

const initialValues = {
  age: 45,
  sex: 0,
  chest_pain_type: 1,
  resting_bp: 130,
  cholesterol: 220,
  fasting_bs: 0,
  rest_ecg: 1,
  max_hr: 150,
  exercise_angina: 0,
  st_depression: 1.0,
  st_slope: 1,
  num_vessels: 0,
  thal: 1,
};

function HomePage() {
  const [formValues, setFormValues] = useState(initialValues);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const onChange = (event) => {
    const { name, value } = event.target;
    setFormValues((current) => ({
      ...current,
      [name]: event.target.type === "number" ? Number(value) : value,
    }));
  };

  const submit = async (event) => {
    event.preventDefault();
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://localhost:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formValues),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed");
      }
      setResult(data);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="space-y-6">
      <section className="rounded-xl bg-white p-6 shadow-sm">
        <h2 className="text-2xl font-semibold">Predict Risk from Health Metrics</h2>
        <p className="mt-2 text-sm text-slate-600">Enter metrics and symptoms to get a demo prediction. This is not medical advice.</p>
      </section>

      <form onSubmit={submit} className="grid gap-4 rounded-xl bg-white p-6 shadow-sm md:grid-cols-2">
        {Object.entries(formValues).map(([key, value]) => (
          <label key={key} className="flex flex-col gap-2">
            <span className="font-medium text-slate-700">{key.replace(/_/g, " ")}</span>
            <input
              name={key}
              value={value}
              onChange={onChange}
              type={typeof value === "number" ? "number" : "text"}
              className="rounded border border-slate-300 bg-slate-50 px-3 py-2 text-slate-900"
            />
          </label>
        ))}
        <button type="submit" className="col-span-full rounded bg-slate-900 px-4 py-3 text-white hover:bg-slate-700">Predict</button>
      </form>

      {error && <div className="rounded-xl bg-rose-50 p-4 text-rose-700">{error}</div>}

      {result && (
        <div className="rounded-xl bg-emerald-50 p-6 shadow-sm">
          <h3 className="text-xl font-semibold">Prediction result</h3>
          <p className="mt-2">Label: <strong>{result.label}</strong></p>
          <p>Confidence: <strong>{(result.confidence * 100).toFixed(1)}%</strong></p>
          <p className="mt-2 text-sm text-slate-600">{result.details}</p>
        </div>
      )}
    </div>
  );
}

export default HomePage;
