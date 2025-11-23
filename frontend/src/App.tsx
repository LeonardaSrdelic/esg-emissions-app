import { useState } from "react";
import { CategorySelect } from "./components/CategorySelect";
import { ScopeChart } from "./components/ScopeChart";

const API_BASE_URL = "http://127.0.0.1:8000";

type Selection = {
  value: string;
  scope: number;
  unit: string;
};

type EmissionResult = {
  company_id: number;
  year: number;
  scope: number;
  category: string;
  unit: string;
  value: number;
  ef_value: number;
  co2e: number;
};

type ActivityAuto = {
  company_id: number;
  year: number;
  scope: number;
  category: string;
  unit: string;
  value: number;
};

type BatchResponse = {
  results: EmissionResult[];
  aggregate_by_scope: Record<string, number>;
};

function App() {
  const [companyId, setCompanyId] = useState<number>(1);
  const [year, setYear] = useState<number>(2024);
  const [amount, setAmount] = useState<number>(0);
  const [selection, setSelection] = useState<Selection | null>(null);

  const [result, setResult] = useState<EmissionResult | null>(null);
  const [activities, setActivities] = useState<ActivityAuto[]>([]);
  const [batchResult, setBatchResult] = useState<BatchResponse | null>(null);

  const [loadingSingle, setLoadingSingle] = useState(false);
  const [loadingBatch, setLoadingBatch] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const canUseSelection = () => {
    if (!selection) {
      setError("Molim odaberite kategoriju.");
      return false;
    }
    if (!amount || amount <= 0) {
      setError("Molim unesite pozitivnu količinu.");
      return false;
    }
    return true;
  };

  const handleSingleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setResult(null);

    if (!canUseSelection()) {
      return;
    }

    const payload: ActivityAuto = {
      company_id: companyId,
      year,
      scope: selection!.scope,
      category: selection!.value,
      unit: selection!.unit,
      value: amount,
    };

    try {
      setLoadingSingle(true);
      const res = await fetch(`${API_BASE_URL}/api/v1/emissions/calculate-auto`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const data = await res.json().catch(() => null);
        throw new Error(data?.detail || `Greška ${res.status}`);
      }

      const data: EmissionResult = await res.json();
      setResult(data);
    } catch (err: any) {
      setError(err.message || "Dogodila se greška.");
    } finally {
      setLoadingSingle(false);
    }
  };

  const handleAddActivity = (e: React.MouseEvent) => {
    e.preventDefault();
    setError(null);

    if (!canUseSelection()) {
      return;
    }

    const newActivity: ActivityAuto = {
      company_id: companyId,
      year,
      scope: selection!.scope,
      category: selection!.value,
      unit: selection!.unit,
      value: amount,
    };

    setActivities((prev) => [...prev, newActivity]);
    setAmount(0);
  };

  const handleBatchSubmit = async () => {
    setError(null);
    setBatchResult(null);

    if (activities.length === 0) {
      setError("Nema aktivnosti u batchu. Najprije dodajte barem jednu.");
      return;
    }

    try {
      setLoadingBatch(true);
      const res = await fetch(`${API_BASE_URL}/api/v1/emissions/calculate-batch-auto`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(activities),
      });

      if (!res.ok) {
        const data = await res.json().catch(() => null);
        throw new Error(data?.detail || `Greška ${res.status}`);
      }

      const data: BatchResponse = await res.json();
      setBatchResult(data);
    } catch (err: any) {
      setError(err.message || "Dogodila se greška.");
    } finally {
      setLoadingBatch(false);
    }
  };

  const chartData = batchResult
    ? Object.entries(batchResult.aggregate_by_scope).map(([scope, co2e]) => ({
        scopeLabel: `Scope ${scope}`,
        co2e,
      }))
    : [];

  return (
    <div className="app">
      <h1>ESG izračun emisija</h1>

      <form onSubmit={handleSingleSubmit} className="card">
        <div className="field">
          <label>ID poduzeća</label>
          <input
            type="number"
            value={companyId}
            onChange={(e) => setCompanyId(Number(e.target.value))}
          />
        </div>

        <div className="field">
          <label>Godina</label>
          <input
            type="number"
            value={year}
            onChange={(e) => setYear(Number(e.target.value))}
          />
        </div>

        <CategorySelect onChange={setSelection} />

        {selection && (
          <div className="field">
            <label>Količina ({selection.unit})</label>
            <input
              type="number"
              step="any"
              value={amount}
              onChange={(e) => setAmount(Number(e.target.value))}
            />
          </div>
        )}

        <div style={{ display: "flex", gap: "8px", marginTop: "8px" }}>
          <button type="submit" disabled={loadingSingle}>
            {loadingSingle ? "Računam..." : "Izračunaj emisije"}
          </button>

          <button onClick={handleAddActivity} type="button">
            Dodaj aktivnost u batch
          </button>
        </div>

        {error && <div className="error">{error}</div>}
      </form>

      {result && (
        <div className="card">
          <h2>Rezultat za jednu aktivnost</h2>
          <p>
            Scope: <strong>{result.scope}</strong>
          </p>
          <p>
            Kategorija: <strong>{result.category}</strong>
          </p>
          <p>
            Količina:{" "}
            <strong>
              {result.value} {result.unit}
            </strong>
          </p>
          <p>
            Faktor emisije:{" "}
            <strong>
              {result.ef_value} t CO2e po {result.unit}
            </strong>
          </p>
          <p>
            Ukupno emisija: <strong>{result.co2e.toFixed(4)} t CO2e</strong>
          </p>
        </div>
      )}

      {activities.length > 0 && (
        <div className="card">
          <h2>Batch aktivnosti</h2>
          <table>
            <thead>
              <tr>
                <th>Scope</th>
                <th>Kategorija</th>
                <th>Količina</th>
                <th>Jedinica</th>
              </tr>
            </thead>
            <tbody>
              {activities.map((act, index) => (
                <tr key={index}>
                  <td>{act.scope}</td>
                  <td>{act.category}</td>
                  <td>{act.value}</td>
                  <td>{act.unit}</td>
                </tr>
              ))}
            </tbody>
          </table>

          <button
            onClick={handleBatchSubmit}
            disabled={loadingBatch}
            style={{ marginTop: "12px" }}
          >
            {loadingBatch ? "Računam batch..." : "Izračunaj batch emisije"}
          </button>
        </div>
      )}

      {batchResult && (
        <div className="card">
          <ScopeChart data={chartData} />
        </div>
      )}
    </div>
  );
}

export default App;
