import { useEffect, useRef, useState } from "react";

const WS_URL = "ws://127.0.0.1:8765";

function formatTimestamp(value) {
  if (!value) return new Date().toLocaleTimeString();
  const parsed = new Date(value);
  if (Number.isNaN(parsed.getTime())) return String(value);
  return parsed.toLocaleTimeString();
}

function formatEvent(payload) {
  const timestamp = formatTimestamp(payload.timestamp);
  const type = payload.event_type || "UNKNOWN";
  const target = payload.target_file || "-";
  const served = Number.isFinite(payload.fake_records_served)
    ? payload.fake_records_served
    : 0;

  return `[${timestamp}] ${type} :: ${target} :: fake_records_served=${served}`;
}

export default function App() {
  const [events, setEvents] = useState([]);
  const [totalFakeRecords, setTotalFakeRecords] = useState(0);
  const [connected, setConnected] = useState(false);
  const feedRef = useRef(null);
  const socketRef = useRef(null);
  const reconnectRef = useRef(null);

  useEffect(() => {
    let isMounted = true;

    const connect = () => {
      if (!isMounted) {
        return;
      }

      const socket = new WebSocket(WS_URL);
      socketRef.current = socket;

      socket.onopen = () => {
        if (isMounted) {
          setConnected(true);
        }
      };

      socket.onmessage = (message) => {
        try {
          const payload = JSON.parse(message.data);
          if (!isMounted) {
            return;
          }

          setEvents((current) => [...current, payload]);

          if (Number.isFinite(payload.fake_records_served)) {
            setTotalFakeRecords(payload.fake_records_served);
          }
        } catch {
          if (!isMounted) {
            return;
          }

          setEvents((current) => [
            ...current,
            {
              timestamp: new Date().toISOString(),
              event_type: "UNKNOWN",
              target_file: "-",
              fake_records_served: totalFakeRecords,
            },
          ]);
        }
      };

      socket.onclose = () => {
        if (!isMounted) {
          return;
        }

        setConnected(false);
        reconnectRef.current = window.setTimeout(connect, 2000);
      };

      socket.onerror = () => {
        if (socket.readyState === WebSocket.OPEN || socket.readyState === WebSocket.CONNECTING) {
          socket.close();
        }
      };
    };

    connect();

    return () => {
      isMounted = false;
      if (reconnectRef.current) {
        window.clearTimeout(reconnectRef.current);
      }
      if (socketRef.current) {
        socketRef.current.close();
      }
      socketRef.current = null;
    };
  }, []);

  useEffect(() => {
    const node = feedRef.current;
    if (node) {
      node.scrollTop = node.scrollHeight;
    }
  }, [events]);

  const deceptionScore = `${totalFakeRecords} / 0`;

  return (
    <div
      style={{
        minHeight: "100vh",
        background: "#0a0a0a",
        color: "#ffffff",
        fontFamily:
          'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace',
        padding: "24px",
        boxSizing: "border-box",
      }}
    >
      <div
        style={{
          maxWidth: "1200px",
          margin: "0 auto",
          border: "1px solid #ffffff",
          borderRadius: "0px",
          padding: "20px",
          background: "#0a0a0a",
        }}
      >
        <header
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "flex-end",
            gap: "16px",
            borderBottom: "1px solid #ffffff",
            paddingBottom: "16px",
            marginBottom: "20px",
          }}
        >
          <div>
            <div style={{ fontSize: "12px", letterSpacing: "0.18em" }}>
              OPAQUE / LIVE DECEPTION DASHBOARD
            </div>
            <h1
              style={{
                margin: "10px 0 0",
                fontSize: "clamp(40px, 9vw, 110px)",
                lineHeight: 0.9,
                fontWeight: 900,
                textTransform: "uppercase",
              }}
            >
              Deception Score
            </h1>
          </div>

          <div style={{ textAlign: "right" }}>
            <div style={{ fontSize: "12px", letterSpacing: "0.18em" }}>
              SOCKET STATUS
            </div>
            <div style={{ fontSize: "18px", marginTop: "8px" }}>
              {connected ? "CONNECTED" : "DISCONNECTED"}
            </div>
          </div>
        </header>

        <section
          style={{
            border: "1px solid #ffffff",
            borderRadius: "0px",
            padding: "18px",
            marginBottom: "20px",
          }}
        >
          <div style={{ fontSize: "14px", letterSpacing: "0.16em" }}>
            FAKE RECORDS SERVED VS REAL FILES COMPROMISED
          </div>
          <div
            style={{
              marginTop: "12px",
              fontSize: "clamp(36px, 8vw, 96px)",
              lineHeight: 1,
              fontWeight: 900,
            }}
          >
            {deceptionScore}
          </div>
          <div style={{ marginTop: "10px", fontSize: "12px" }}>
            Real files compromised is hardcoded to 0.
          </div>
        </section>

        <section
          style={{
            border: "1px solid #ffffff",
            borderRadius: "0px",
            padding: "0",
            overflow: "hidden",
          }}
        >
          <div
            style={{
              padding: "12px 16px",
              borderBottom: "1px solid #ffffff",
              letterSpacing: "0.16em",
              fontSize: "12px",
            }}
          >
            LIVE TERMINAL FEED
          </div>
          <div
            ref={feedRef}
            style={{
              height: "60vh",
              overflowY: "auto",
              padding: "16px",
              background: "#0a0a0a",
            }}
          >
            <div style={{ whiteSpace: "pre-wrap", fontSize: "14px", lineHeight: 1.6 }}>
              {events.length === 0
                ? "[waiting for websocket events...]"
                : events.map((event, index) => (
                    <div key={`${event.timestamp || index}-${index}`}>
                      {formatEvent(event)}
                    </div>
                  ))}
            </div>
          </div>
        </section>
      </div>
    </div>
  );
}