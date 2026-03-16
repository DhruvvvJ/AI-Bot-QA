import { useState } from "react";
import PropTypes from "prop-types";

export default function QueryInput({ onSubmit, isLoading }) {
  const [question, setQuestion] = useState("");

  function handleSubmit() {
    if (!question.trim() || isLoading) return;
    onSubmit(question);
    setQuestion("");
  }

  return (
    <div style={{
      display: "flex",
      gap: 8,
      padding: "12px 0",
    }}>
      <input
        type="text"
        value={question}
        onChange={e => setQuestion(e.target.value)}
        onKeyDown={e => e.key === "Enter" && handleSubmit()}
        placeholder="Ask anything about your document..."
        style={{
          flex: 1,
          padding: "12px 16px",
          borderRadius: 8,
          border: "1px solid #ddd",
          fontSize: 14,
          outline: "none",
        }}
      />
      <button
        onClick={handleSubmit}
        disabled={!question.trim() || isLoading}
        style={{
          padding: "12px 20px",
          borderRadius: 8,
          border: "none",
          background: isLoading ? "#ccc" : "#1a1a1a",
          color: "#fff",
          fontWeight: 600,
          cursor: isLoading ? "default" : "pointer",
        }}
      >
        {isLoading ? "..." : "Send"}
      </button>
    </div>
  );
}

QueryInput.propTypes = {
  onSubmit: PropTypes.func.isRequired,
  isLoading: PropTypes.bool.isRequired,
};