
import { useEffect, useState } from "react";

function App() {
  const [status, setStatus] = useState("Connecting...");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/health")
      .then((response) => {
        if (!response.ok) {
          throw new Error("API request failed");
        }
        return response.json();
      })
      .then((data) => setStatus(data.status))
      .catch(() => setStatus("Connection failed"));
  }, []);

  return (
    <main style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Smart Building Energy Monitoring</h1>
      <p>Cloud Computing Project — Microsoft Azure</p>

      <h2>Backend Connection</h2>
      <p>Status: {status}</p>
    </main>
  );
}

export default App;
