import { useState, useEffect } from "react";
import FileUpload from "./components/FileUpload";
import ChatBox from "./components/ChatBox";
import QueryInput from "./components/QueryInput";
import { uploadDocument, queryDocument } from "./api/client";

export default function App() {
  const [sessionId, setSessionId] = useState(null);
  const [messages, setMessages] = useState([]);
  const [isUploading, setIsUploading] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const [theme, setTheme] = useState("light");

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
  }, [theme]);

  function toggleTheme() {
    setTheme(prev => prev === "light" ? "dark" : "light");
  }

  async function handleUpload(file) {
    setIsUploading(true);
    setError("");
    try {
      const data = await uploadDocument(file);
      setSessionId(data.session_id);
      setMessages([{
        role: "assistant",
        content: `Document uploaded! ${data.pages} pages indexed. Ask me anything!`,
      }]);
    } catch (e) {
      setError(e.message);
    } finally {
      setIsUploading(false);
    }
  }

  async function handleQuery(question) {
    setIsLoading(true);
    setError("");
    setMessages(prev => [...prev, { role: "user", content: question }]);
    try {
      const data = await queryDocument(sessionId, question);
      setMessages(prev => [...prev, { role: "assistant", content: data.answer }]);
    } catch (e) {
      setError(e.message);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div style={{
      maxWidth: 720,
      margin: "0 auto",
      padding: "40px 24px",
      fontFamily: "system-ui, sans-serif",
      color: "var(--text)",
    }}>
      <div style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        marginBottom: 24,
      }}>
        <h1 style={{ fontSize: 24, fontWeight: 700 }}>
          📚 Document Q&A
        </h1>
        <button
          onClick={toggleTheme}
          style={{
            padding: "8px 16px",
            borderRadius: 8,
            border: "1px solid var(--border)",
            background: "var(--bg-secondary)",
            color: "var(--text)",
            cursor: "pointer",
            fontSize: 14,
            fontWeight: 600,
          }}
        >
          {theme === "light" ? "🌙 Dark" : "☀️ Light"}
        </button>
      </div>

      {!sessionId ? (
        <FileUpload onUploadSuccess={handleUpload} isUploading={isUploading} />
      ) : (
        <>
          <ChatBox messages={messages} />
          <QueryInput onSubmit={handleQuery} isLoading={isLoading} />
        </>
      )}

      {error && (
        <div style={{
          marginTop: 12,
          padding: "10px 14px",
          background: "#fef2f2",
          border: "1px solid #fecaca",
          borderRadius: 8,
          color: "#dc2626",
          fontSize: 13,
        }}>
          {error}
        </div>
      )}
    </div>
  );
}