import { useEffect, useState } from "react";

interface CounterResponse {
  value: number;
}

function App() {
  const [count, setCount] = useState<number>(0);

  // Fetch initial value from backend
  useEffect(() => {
    fetch("http://backend:8000/counter")
      .then((res) => res.json() as Promise<CounterResponse>)
      .then((data) => setCount(data.value))
      .catch((err) => console.error("Error fetching counter:", err));
  }, []);

  const increment = async (): Promise<void> => {
    try {
      const res = await fetch(
        "http://backend:8000/counter/increment",
        { method: "POST" }
      );
      const data: CounterResponse = await res.json();
      setCount(data.value);
    } catch (err) {
      console.error("Error incrementing counter:", err);
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Vite Counter (PostgreSQL)</h1>
      <button onClick={increment}>
        count is {count}
      </button>
    </div>
  );
}

export default App;
