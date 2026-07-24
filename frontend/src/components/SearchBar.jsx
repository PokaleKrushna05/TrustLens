import { useState } from "react";

export default function SearchBar({ onAnalyze, loading }) {

  const [url, setUrl] = useState("");

  return (

    <div className="bg-white rounded-xl shadow-md p-6">

      <h2 className="text-xl font-semibold mb-4">
        Analyze Product
      </h2>

      <div className="flex gap-3">

        <input
          type="text"
          className="flex-1 border rounded-lg p-3"
          placeholder="Paste Flipkart Product URL..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />

        <button
          onClick={() => onAnalyze(url)}
          disabled={loading}
          className="bg-blue-700 hover:bg-blue-800 text-white px-6 rounded-lg"
        >
          {loading ? "Analyzing..." : "Analyze"}
        </button>

      </div>

    </div>

  );
}