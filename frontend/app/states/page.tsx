"use client";
import { useEffect, useState } from "react";
import Link from "next/link";

const API = process.env.NEXT_PUBLIC_API_URL || "";
const COLOR = (s: number) => (s >= 80 ? "#34d399" : s >= 60 ? "#38bdf8" : s >= 40 ? "#fbbf24" : "#f87171");

export default function StatesPage() {
  const [states, setStates] = useState<any[]>([]);
  const [q, setQ] = useState("");

  useEffect(() => {
    fetch(`${API}/api/hierarchy/states`).then((r) => r.json()).then((d) => setStates(d.states || []));
  }, []);

  const filtered = states.filter((s) => s.state_code.toLowerCase().includes(q.toLowerCase()));

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px 64px" }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 20 }}>
        <div>
          <Link href="/" style={{ color: "#64748b", fontSize: 13 }}>← Home</Link>
          <h1 style={{ fontSize: 28, fontWeight: 800, margin: "4px 0 0" }}>States — Panchayat Performance Cascade</h1>
        </div>
        <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search state code…"
          style={{ padding: "10px 14px", background: "#0a1224", border: "1px solid #1e2b4a", borderRadius: 8, color: "#e2e8f0" }} />
      </header>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))", gap: 16 }}>
        {filtered.map((s) => (
          <Link key={s.state_code} href={`/state/${s.state_code}`} style={{ textDecoration: "none", color: "inherit" }}>
            <div className="glass glow-border" style={{ padding: 20 }}>
              <div style={{ display: "flex", justifyContent: "space-between" }}>
                <span style={{ fontSize: 22, fontWeight: 800 }}>{s.state_code}</span>
                <span style={{ fontWeight: 800, color: COLOR(s.avg_performance) }}>{s.avg_performance}</span>
              </div>
              <div style={{ fontSize: 12, color: "#94a3b8", marginTop: 6 }}>
                {s.district_count} districts · {s.gp_count} GPs
              </div>
              <div style={{ fontSize: 12, color: "#64748b", marginTop: 4 }}>
                E:{s.excellent_count} G:{s.good_count} M:{s.moderate_count} P:{s.poor_count}
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
