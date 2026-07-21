import { useState } from "react";
import InputForm from "./components/InputForm";
import ResultsTable from "./components/ResultsTable";
import { startScan } from "./services/api";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleScan(ip) {
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const response = await startScan(ip);
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Scan failed. Is the backend running?");
    } finally {
      setLoading(false);
    }
  }

  return <main className="app"><h1>ANISAS</h1><p>Autonomous Network Intelligence & Security Assessment System</p>
    <InputForm onScan={handleScan} loading={loading} />
    {error && <p className="error">{error}</p>}
    {result && <ResultsTable result={result} />}
  </main>;
}

export default App;
