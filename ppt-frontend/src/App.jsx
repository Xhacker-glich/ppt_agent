import { useEffect, useRef, useState } from "react";
import { generatePresentation } from "./api.js";

const EXAMPLES = ["Renewable energy in India", "Basics of machine learning", "Time management for students"];

export default function App() {
  const [topic, setTopic] = useState("");
  const [slideCount, setSlideCount] = useState(5);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [file, setFile] = useState(null);
  const controller = useRef(null);

  const canSubmit = topic.trim().length >= 3 && !loading;

  // Free the old download URL when it is replaced or the page closes.
  useEffect(() => () => file && URL.revokeObjectURL(file.url), [file]);

  async function handleSubmit(event) {
    event.preventDefault();
    if (!canSubmit) return;

    setLoading(true);
    setError("");
    setFile(null);
    controller.current = new AbortController();

    try {
      const { blob, filename } = await generatePresentation(
        topic.trim(),
        slideCount,
        controller.current.signal
      );
      const url = URL.createObjectURL(blob);
      setFile({ url, filename });

      const link = document.createElement("a");
      link.href = url;
      link.download = filename;
      link.click();
    } catch (err) {
      if (err.name !== "AbortError") {
        setError(
          err instanceof TypeError
            ? "Could not reach the server. Check that FastAPI is running."
            : err.message
        );
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="card">
      <h1>AI PowerPoint Generator</h1>
      <p className="subtitle">Enter a topic and download a ready-made presentation.</p>

      <form onSubmit={handleSubmit}>
        <label htmlFor="topic">Topic</label>
        <textarea
          id="topic"
          rows="3"
          maxLength={200}
          placeholder="What should the presentation be about?"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          disabled={loading}
        />
        <div className="hint">
          <span>At least 3 characters</span>
          <span>{topic.length}/200</span>
        </div>

        <div className="examples">
          {EXAMPLES.map((example) => (
            <button type="button" key={example} onClick={() => setTopic(example)} disabled={loading}>
              {example}
            </button>
          ))}
        </div>

        <label htmlFor="slides">
          Number of slides: <strong>{slideCount}</strong>
        </label>
        <input
          id="slides"
          type="range"
          min="3"
          max="15"
          value={slideCount}
          onChange={(e) => setSlideCount(Number(e.target.value))}
          disabled={loading}
        />

        <button type="submit" className="primary" disabled={!canSubmit}>
          {loading ? "Generating..." : "Generate presentation"}
        </button>
      </form>

      <div aria-live="polite">
        {loading && (
          <div className="status">
            <span className="spinner" />
            <span>Creating your slides. Please wait.</span>
            <button type="button" onClick={() => controller.current.abort()}>Cancel</button>
          </div>
        )}
        {error && <div className="status error" role="alert">{error}</div>}
        {file && (
          <div className="status success">
            <span>Your presentation is ready.</span>
            <a href={file.url} download={file.filename}>Download {file.filename}</a>
          </div>
        )}
      </div>
    </main>
  );
}
