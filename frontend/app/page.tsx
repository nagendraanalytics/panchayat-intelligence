"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";

export default function Home() {
  const [code, setCode] = useState("LGD-999999");
  const router = useRouter();

  function go(e: React.FormEvent) {
    e.preventDefault();
    if (code.trim()) router.push(`/gp/${encodeURIComponent(code.trim())}`);
  }

  return (
    <main className="grid-bg" style={{ minHeight: "100vh", display: "flex", alignItems: "center", justifyContent: "center", padding: 24 }}>
      <div className="glass glow-border" style={{ width: "100%", maxWidth: 760, padding: 40 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 8 }}>
          <span className="pulse-slow" style={{ width: 10, height: 10, borderRadius: "50%", background: "#38bdf8", boxShadow: "0 0 12px #38bdf8" }} />
          <span style={{ fontSize: 12, letterSpacing: 2, color: "#38bdf8", fontWeight: 700 }}>
            GRAM PANCHAYAT INTELLIGENCE · LIVE
          </span>
        </div>

        <h1 style={{ fontSize: 38, fontWeight: 800, margin: "12px 0 6px", lineHeight: 1.15 }}>
          National Panchayat<br />
          <span style={{ background: "linear-gradient(90deg,#38bdf8,#818cf8)", WebkitBackgroundClip: "text", color: "transparent" }}>
            Assessment Command Center
          </span>
        </h1>
        <p style={{ color: "#94a3b8", fontSize: 15, marginBottom: 28 }}>
          29 Eleventh Schedule subjects · Status + Gap-Closure × Attribution · 5-year trajectory · AI copilot
        </p>

        <form onSubmit={go} style={{ display: "flex", gap: 10 }}>
          <input
            value={code}
            onChange={(e) => setCode(e.target.value)}
            placeholder="Enter GP code (e.g. LGD-999999)"
            style={{
              flex: 1, padding: "14px 16px", fontSize: 16, background: "#0a1224",
              border: "1px solid #1e2b4a", borderRadius: 10, color: "#e2e8f0", outline: "none",
            }}
          />
          <button
            type="submit"
            style={{
              padding: "14px 24px", fontSize: 15, fontWeight: 700,
              background: "linear-gradient(90deg,#38bdf8,#818cf8)",
              color: "#060913", border: 0, borderRadius: 10, cursor: "pointer",
            }}
          >
            Launch →
          </button>
        </form>

        <div style={{ marginTop: 20, display: "flex", gap: 16, fontSize: 12, color: "#64748b" }}>
          <span>● Demo GP: LGD-999999</span>
          <span>● API: /api</span>
          <span>● 29 subjects</span>
        </div>
      </div>
    </main>
  );
}