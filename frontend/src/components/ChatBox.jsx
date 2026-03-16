import PropTypes from "prop-types";

export default function ChatBox({ messages }) {
  return (
    <div style={{
      display: "flex",
      flexDirection: "column",
      gap: 12,
      padding: "16px 0",
    }}>
      {messages.map((msg, i) => (
        <div key={i} style={{
          display: "flex",
          justifyContent: msg.role === "user" ? "flex-end" : "flex-start",
        }}>
          <div style={{
            maxWidth: "75%",
            padding: "12px 16px",
            borderRadius: 12,
            background: msg.role === "user" ? "#1a1a1a" : "#f0f0f0",
            color: msg.role === "user" ? "#fff" : "#1a1a1a",
            fontSize: 14,
            lineHeight: 1.6,
          }}>
            {msg.content}
          </div>
        </div>
      ))}
    </div>
  );
}

ChatBox.propTypes = {
  messages: PropTypes.arrayOf(
    PropTypes.shape({
      role: PropTypes.string.isRequired,
      content: PropTypes.string.isRequired,
    })
  ).isRequired,
};

