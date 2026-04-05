import React, { useState } from 'react';
import axios from 'axios';

const App = () => {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyze = async () => {
    if (!file) return;
    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);
    try {
      const response = await axios.post("http://localhost:8000/analyze", formData);
      setResult(response.data);
    } catch (e) {
      alert("Error: Ensure backend is running!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container p-12 max-w-6xl mx-auto">
      <h1 className="text-4xl font-bold mb-8">Food Intelligence</h1>
      <div className="glass-card mb-8">
        <input type="file" onChange={(e) => setFile(e.target.files[0])} />
        <button onClick={analyze} className="btn-primary ml-4">
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </div>
      {result && (
        <div className="glass-card">
          <h2 className="text-2xl font-bold mb-4">Results</h2>
          <div className="grid grid-cols-2 gap-4">
            <div>Total Calories: {result.totals.calories} kcal</div>
            <div>Total Weight: {result.totals.weight} g</div>
          </div>
        </div>
      )}
    </div>
  );
};
export default App;
