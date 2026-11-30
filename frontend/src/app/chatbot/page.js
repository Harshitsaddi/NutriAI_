
"use client";

import { apiFetch } from "@/lib/api";

import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import Link from "next/link";

const STORAGE_KEY = "nutriai_chat_history";

const suggestions = [
  "How much protein should I eat daily?",
  "Suggest a healthy Indian breakfast.",
  "How many calories are in 2 rotis?",
  "What are the best vegetarian protein sources?",
];

export default function ChatbotPage() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef(null);

  useEffect(() => {
    try {
      const saved = sessionStorage.getItem(STORAGE_KEY);
      // Restore the chat from this browser session (intentional sync on mount)
      // eslint-disable-next-line react-hooks/set-state-in-effect
      if (saved) setMessages(JSON.parse(saved));
    } catch {
      sessionStorage.removeItem(STORAGE_KEY);
    }
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  useEffect(() => {
    if (messages.length > 0) {
      sessionStorage.setItem(STORAGE_KEY, JSON.stringify(messages));
    }
  }, [messages]);

  async function sendMessage(text = input) {
    const message = text.trim();
    if (!message || loading) return;

    const previousMessages = messages;
    const updatedMessages = [
      ...previousMessages,
      { role: "user", content: message },
    ];

    setMessages(updatedMessages);
    setInput("");
    setLoading(true);
    setError("");

    try {
      const response = await apiFetch(`/chatbot/message`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message,
          history: previousMessages.slice(-12),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to get a response.");
      }

      setMessages([
        ...updatedMessages,
        { role: "assistant", content: data.reply },
      ]);
    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  function clearChat() {
    setMessages([]);
    setError("");
    sessionStorage.removeItem(STORAGE_KEY);
  }

  function handleSubmit(e) {
    e.preventDefault();
    sendMessage();
  }

  return (
    <main style={styles.page}>
      <div style={styles.container}>
        <header style={styles.header}>
          <div style={styles.brand}>
            <div style={styles.logo}>N</div>
            <div>
              <h1 style={styles.heading}>NutriAI Assistant</h1>
              <p style={styles.subtitle}>
                Your personal nutrition companion
              </p>
            </div>
          </div>

          <div style={styles.headerActions}>
            <Link href="/" style={styles.dashboardButton}>
              <span>←</span> Dashboard
            </Link>

            <button onClick={clearChat} style={styles.clearButton}>
              Clear chat
            </button>
          </div>
        </header>

        <section style={styles.chatBox}>
          <div style={styles.messages}>
            {messages.length === 0 && (
              <div style={styles.welcome}>
                <div style={styles.welcomeIcon}>🥗</div>

                <h2 style={styles.welcomeTitle}>
                  Hello! Welcome to NutriAI.
                </h2>

                <p style={styles.welcomeText}>
                  Ask me anything about nutrition, calories, healthy eating
                  and meal planning. Let&apos;s work towards your health goals!
                </p>

                <h3 style={styles.suggestionHeading}>Try asking me</h3>

                <div style={styles.suggestions}>
                  {suggestions.map((question) => (
                    <button
                      key={question}
                      style={styles.suggestion}
                      onClick={() => sendMessage(question)}
                      disabled={loading}
                    >
                      {question} →
                    </button>
                  ))}
                </div>
              </div>
            )}

            {messages.map((msg, index) => (
              <div
                key={index}
                style={{
                  ...styles.messageRow,
                  justifyContent:
                    msg.role === "user" ? "flex-end" : "flex-start",
                }}
              >
                {msg.role === "assistant" && (
                  <div style={styles.botAvatar}>N</div>
                )}

                <div
                  style={{
                    ...styles.bubble,
                    ...(msg.role === "user"
                      ? styles.userBubble
                      : styles.botBubble),
                  }}
                >
                  {msg.role === "assistant" ? (
                    <div className="chat-markdown" style={styles.messageText}>
                      <ReactMarkdown>{msg.content}</ReactMarkdown>
                    </div>
                  ) : (
                    <div style={styles.messageText}>{msg.content}</div>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div style={styles.messageRow}>
                <div style={styles.botAvatar}>N</div>
                <div style={styles.typing}>
                  NutriAI is thinking...
                  <span style={styles.dots}> ● ● ●</span>
                </div>
              </div>
            )}

            {error && <p style={styles.error}>{error}</p>}

            <div ref={bottomRef} />
          </div>

          <form onSubmit={handleSubmit} style={styles.inputArea}>
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask NutriAI anything about nutrition..."
              style={styles.input}
              disabled={loading}
            />

            <button
              type="submit"
              disabled={!input.trim() || loading}
              style={{
                ...styles.sendButton,
                opacity: !input.trim() || loading ? 0.5 : 1,
              }}
            >
              Send ↑
            </button>
          </form>

          <p style={styles.disclaimer}>
            NutriAI provides general nutrition information, not medical
            diagnosis or treatment.
          </p>
        </section>
      </div>

      <style jsx global>{`
        .chat-markdown p {
          margin: 0 0 12px;
        }
        .chat-markdown p:last-child {
          margin-bottom: 0;
        }
        .chat-markdown h1,
        .chat-markdown h2,
        .chat-markdown h3 {
          color: #285e3c;
          margin: 18px 0 10px;
          line-height: 1.4;
        }
        .chat-markdown h1 { font-size: 21px; }
        .chat-markdown h2 { font-size: 18px; }
        .chat-markdown h3 { font-size: 16px; }
        .chat-markdown ul,
        .chat-markdown ol {
          padding-left: 23px;
          margin: 10px 0 15px;
        }
        .chat-markdown li {
          margin-bottom: 8px;
        }
        .chat-markdown strong {
          color: #285e3c;
          font-weight: 700;
        }
        .chat-markdown blockquote {
          border-left: 3px solid #6aaf83;
          margin: 12px 0;
          padding: 8px 14px;
          background: #eaf2eb;
        }
        .chat-markdown code {
          background: #e9eee9;
          padding: 2px 5px;
          border-radius: 4px;
        }
      `}</style>
    </main>
  );
}

const styles = {
  page: {
    minHeight: "100vh",
    background: "#f5f8f5",
    padding: "35px 18px",
    color: "#26352b",
  },
  container: {
    maxWidth: "950px",
    margin: "0 auto",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    flexWrap: "wrap",
    gap: "15px",
    marginBottom: "25px",
  },
  headerActions: {
    display: "flex",
    alignItems: "center",
    gap: "10px",
    flexWrap: "wrap",
  },
  brand: {
    display: "flex",
    alignItems: "center",
    gap: "13px",
  },
  logo: {
    width: "48px",
    height: "48px",
    borderRadius: "15px",
    background: "#247447",
    color: "white",
    display: "grid",
    placeItems: "center",
    fontSize: "23px",
    fontWeight: "bold",
  },
  heading: {
    fontSize: "23px",
    margin: 0,
    fontWeight: "700",
  },
  subtitle: {
    margin: "5px 0 0",
    color: "#77847a",
    fontSize: "13px",
  },
  dashboardButton: {
    background: "#247447",
    color: "white",
    textDecoration: "none",
    padding: "12px 20px",
    borderRadius: "9px",
    fontSize: "14px",
    fontWeight: "600",
    display: "inline-flex",
    alignItems: "center",
    justifyContent: "center",
    gap: "7px",
    minHeight: "42px",
    boxSizing: "border-box",
    cursor: "pointer",
  },
  clearButton: {
    background: "white",
    border: "1px solid #dce5dd",
    padding: "12px 17px",
    borderRadius: "9px",
    cursor: "pointer",
    color: "#526457",
    minHeight: "42px",
  },
  chatBox: {
    background: "white",
    border: "1px solid #e3ebe4",
    borderRadius: "18px",
    overflow: "hidden",
    boxShadow: "0 8px 30px rgba(30,70,40,0.05)",
  },
  messages: {
    height: "65vh",
    minHeight: "400px",
    overflowY: "auto",
    padding: "25px",
  },
  welcome: {
    maxWidth: "570px",
    margin: "30px auto",
    textAlign: "center",
  },
  welcomeIcon: {
    fontSize: "48px",
    marginBottom: "15px",
  },
  welcomeTitle: {
    fontSize: "25px",
    margin: "0 0 12px",
    color: "#285e3c",
  },
  welcomeText: {
    color: "#78847b",
    lineHeight: 1.7,
    fontSize: "14px",
  },
  suggestionHeading: {
    marginTop: "30px",
    fontSize: "14px",
  },
  suggestions: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(210px, 1fr))",
    gap: "10px",
    marginTop: "15px",
  },
  suggestion: {
    background: "#f4f8f4",
    border: "1px solid #e1ebe2",
    color: "#315d3e",
    borderRadius: "10px",
    padding: "13px",
    textAlign: "left",
    cursor: "pointer",
    fontSize: "13px",
  },
  messageRow: {
    display: "flex",
    alignItems: "flex-end",
    gap: "10px",
    marginBottom: "20px",
  },
  botAvatar: {
    width: "32px",
    height: "32px",
    minWidth: "32px",
    borderRadius: "50%",
    background: "#247447",
    color: "white",
    display: "grid",
    placeItems: "center",
    fontWeight: "bold",
    fontSize: "13px",
  },
  bubble: {
    maxWidth: "78%",
    padding: "14px 17px",
    borderRadius: "15px",
    lineHeight: 1.7,
    fontSize: "14px",
    whiteSpace: "normal",
    overflowWrap: "anywhere",
  },
  userBubble: {
    background: "#247447",
    color: "white",
    borderBottomRightRadius: "4px",
    whiteSpace: "pre-wrap",
  },
  botBubble: {
    background: "#f1f5f1",
    color: "#344438",
    borderBottomLeftRadius: "4px",
  },
  messageText: {
    lineHeight: 1.8,
    overflowWrap: "anywhere",
  },
  typing: {
    background: "#f1f5f1",
    borderRadius: "12px",
    padding: "13px 16px",
    color: "#637468",
    fontSize: "13px",
  },
  dots: {
    color: "#247447",
  },
  error: {
    color: "#b42318",
    fontSize: "13px",
    textAlign: "center",
  },
  inputArea: {
    display: "flex",
    gap: "10px",
    padding: "17px",
    borderTop: "1px solid #edf0ed",
  },
  input: {
    flex: 1,
    minWidth: 0,
    border: "1px solid #dce5dd",
    borderRadius: "11px",
    padding: "14px",
    outline: "none",
    fontSize: "14px",
    color: "#26352b",
  },
  sendButton: {
    background: "#247447",
    color: "white",
    border: "none",
    borderRadius: "10px",
    padding: "0 23px",
    fontWeight: "600",
    cursor: "pointer",
  },
  disclaimer: {
    textAlign: "center",
    color: "#929d94",
    fontSize: "11px",
    padding: "0 10px 15px",
    margin: 0,
  },
};
