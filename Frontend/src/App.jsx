import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);
      const res = await axios.post(
        "http://127.0.0.1:8000/upload-audio",
        formData
      );
      setData(res.data);
    } catch (err) {
      console.error(err);
      alert("Error uploading file");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1 className="title">AI Meeting Assistant</h1>

      <div className="upload-section">
        <input
          type="file"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button onClick={handleUpload}>
          {loading ? "Processing..." : "Upload"}
        </button>
      </div>

      {data && (
        <div className="result">
          <h2>Transcript</h2>
          <p>{data.transcript}</p>

          <h2>Summary</h2>
          <p>{data.summary}</p>

          <h2>Action Items</h2>
          <ul>
            {data.action_items.map((a, i) => (
              <li key={i}>
                <strong>Task:</strong> {a.task} <br />
                <strong>Owner:</strong> {a.owner} <br />
                <strong>Deadline:</strong> {a.deadline}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;