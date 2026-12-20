"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import {
  Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis,
  ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip,
  CartesianGrid, BarChart, Bar, Cell,
} from "recharts";
import { getGP, askChat, type GPFull } from "../../../lib/api";

const COLOR = (score: number) =>
  score >= 80 ? "#34d399" : score >= 60 ? "#38bdf8" : score >= 40 ? "#fbbf24" : "#f87171";

export default function GPCommandCenter() {
  const params = useParams();
  const code = decodeURIComponent(params.code as string);

  const [gp, setGp] = useState<GPFull | null>(null);
  const [err, setErr] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    getGP(code)
      .then(setGp)
      .catch((e) => setErr(e.message))
      .finally(() => setLoading(false));
  }, [code]);

  if (loading)
    return (
      <div className="grid-bg" style={{ minHeight: "100vh", display: "flex", alignItems: "center", justifyContent: "center" }}>
        <div className="glass" style={{ padding: 32, textAlign: "center" }}>
          <div className="pulse-slow" style={{ fontSize: 14, color: "#38bdf8" }}>LOADING GP INTELLIGENCE…</div>
        </div>
      </div>
    );

  if (err || !gp)
    return (
      <div className="grid-bg" style={{ minHeight: "100vh", padding: 40 }}>
        <div className="glass" style={{ maxWidth: 600, margin: "0 auto", padding: 32 }}>
          <h2>Error loading {code}</h2>
          <p style={{ color: "#f87171" }}>{err}</p>
          <Link href="/" style={{ color: "#38bdf8" }}>← Back</Link>
        </div>
      </div>
    );

  const subjects = gp.subjects ?? [];
  const history = gp.history ?? [];
  const attribution = gp.attribution ?? [];
  const weakest = [...subjects].sort((a, b) => a.score - b.score).slice(0, 5);

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px 64px" }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 24 }}>
        <div>
          <div style={{ display: "flex", gap: 14, alignItems: "center" }}>
            <Link href="/" style={{ color: "#64748b", fontSize: 13 }}>← All GPs</Link>
            <Link href="/map" style={{ color: "#38bdf8", fontSize: 13 }}>National Map</Link>
          </div>
          <h1 style={{ fontSize: 28, fontWeight: 800, margin: "4px 0 0" }}>
            {gp.gp_code}
            <span style={{ marginLeft: 12, fontSize: 13, color: "#64748b", fontWeight: 500 }}>
              {gp.name ? `${gp.name} · ` : ""}Cycle {gp.cycle_year}
            </span>
          </h1>
        </div>
        <div style={{ display: "flex", gap: 8 }}>
          <span style={{ padding: "6px 12px", borderRadius: 999, background: "#0f1b33", border: "1px solid #1e2b4a", fontSize: 12, color: "#38bdf8" }}>
            ● LIVE
          </span>
          <span style={{ padding: "6px 12px", borderRadius: 999, background: "#0f1b33", border: "1px solid #1e2b4a", fontSize: 12, color: "#94a3b8" }}>
            {subjects.length || 29} subjects
          </span>
        </div>
      </header>

      <section style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 16 }}>
        <KPI title="Performance Score" value={gp.performance} sub={gp.class} accent={COLOR(gp.performance)} />
        <KPI title="Status Score (S)" value={gp.status} sub="Current position 0–100" accent="#38bdf8" />
        <KPI title="Improvement (I)" value={gp.improvement} sub="GCR × Attribution" accent="#818cf8" />
        <KPI title="Trajectory" value={gp.quadrant} sub="Leader · Rising · Stagnant · Lagging" accent="#34d399" isText />
      </section>

      <section style={{ display: "grid", gridTemplateColumns: "1.2fr 1fr", gap: 16, marginTop: 16 }}>
        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", margin: "0 0 12px", textTransform: "uppercase", letterSpacing: 1 }}>
            5-Year Performance Trajectory
          </h3>
          <ResponsiveContainer width="100%" height={260}>
            <LineChart data={history}>
              <CartesianGrid stroke="#1e2b4a" strokeDasharray="3 3" />
              <XAxis dataKey="cycle_year" stroke="#64748b" />
              <YAxis domain={[0, 100]} stroke="#64748b" />
              <Tooltip contentStyle={{ background: "#0d1425", border: "1px solid #1e2b4a", borderRadius: 8 }} />
              <Line type="monotone" dataKey="performance" stroke="#38bdf8" strokeWidth={3} dot={{ fill: "#38bdf8", r: 5 }} />
              <Line type="monotone" dataKey="status" stroke="#818cf8" strokeWidth={2} strokeDasharray="4 4" dot={false} />
              <Line type="monotone" dataKey="improvement" stroke="#34d399" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", margin: "0 0 12px", textTransform: "uppercase", letterSpacing: 1 }}>
            29-Subject Radar
          </h3>
          <ResponsiveContainer width="100%" height={260}>
            <RadarChart data={subjects.slice(0, 12)}>
              <PolarGrid stroke="#1e2b4a" />
              <PolarAngleAxis dataKey="subject_no" tick={{ fill: "#94a3b8", fontSize: 11 }} />
              <PolarRadiusAxis domain={[0, 100]} tick={{ fill: "#64748b", fontSize: 10 }} />
              <Radar dataKey="score" stroke="#38bdf8" fill="#38bdf8" fillOpacity={0.25} />
            </RadarChart>
          </ResponsiveContainer>
        </div>
      </section>

      <section className="glass" style={{ padding: 20, marginTop: 16 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", margin: 0, textTransform: "uppercase", letterSpacing: 1 }}>
            All 29 Subjects — Click Any Tile to Drill Down to Indicators
          </h3>
          <span style={{ fontSize: 12, color: "#64748b" }}>GP → Subject → Sub-component → Indicator</span>
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(160px, 1fr))", gap: 10 }}>
          {subjects.map((s) => (
            <Link
              key={s.subject_no}
              href={`/gp/${encodeURIComponent(gp.gp_code)}/subject/${s.subject_no}`}
              style={{ textDecoration: "none", color: "inherit" }}
            >
              <div
                title={`${s.name} — score ${s.score} (click to drill down)`}
                style={{
                  padding: 12,
                  borderRadius: 10,
                  background: "#0a1224",
                  border: `1px solid ${COLOR(s.score)}55`,
                  boxShadow: `inset 0 0 20px ${COLOR(s.score)}18`,
                  cursor: "pointer",
                  transition: "transform 120ms ease",
                }}
              >
                <div style={{ fontSize: 11, color: "#64748b" }}>#{s.subject_no} · T{s.tier}</div>
                <div style={{ fontSize: 22, fontWeight: 800, color: COLOR(s.score), marginTop: 2 }}>{s.score}</div>
                <div style={{ fontSize: 11, color: "#94a3b8", marginTop: 4, lineHeight: 1.3, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                  {s.name}
                </div>
                <div style={{ marginTop: 6, fontSize: 10, color: "#38bdf8" }}>Drill down →</div>
              </div>
            </Link>
          ))}
        </div>
      </section>

      <section style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginTop: 16 }}>
        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", margin: "0 0 12px", textTransform: "uppercase", letterSpacing: 1 }}>
            Binding Constraints (Weakest 5)
          </h3>
          <ResponsiveContainer width="100%" height={200}>
            <BarChart data={weakest} layout="vertical" margin={{ left: 20 }}>
              <XAxis type="number" domain={[0, 100]} stroke="#64748b" />
              <YAxis type="category" dataKey="subject_no" stroke="#64748b" width={40} />
              <Tooltip contentStyle={{ background: "#0d1425", border: "1px solid #1e2b4a", borderRadius: 8 }} />
              <Bar dataKey="score" radius={[0, 6, 6, 0]}>
                {weakest.map((s, i) => (
                  <Cell key={i} fill={COLOR(s.score)} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", margin: "0 0 12px", textTransform: "uppercase", letterSpacing: 1 }}>
            What the Government Improved (Attribution)
          </h3>
          {attribution.length === 0 ? (
            <div style={{ color: "#64748b", fontSize: 13 }}>No attribution records yet.</div>
          ) : (
            <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
              {attribution.slice(0, 6).map((a, i) => (
                <div key={i} style={{ display: "flex", justifyContent: "space-between", alignItems: "center", padding: 10, background: "#0a1224", borderRadius: 8 }}>
                  <span style={{ fontSize: 13 }}>{a.scheme || `Subject ${a.subject_no}`}</span>
                  <span style={{ fontSize: 12, color: "#38bdf8", fontWeight: 700 }}>
                    A = {a.evidence_tier?.toFixed(2) ?? "—"}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>

      <section className="glass glow-border" style={{ padding: 20, marginTop: 16 }}>
        <h3 style={{ fontSize: 14, color: "#94a3b8", margin: "0 0 12px", textTransform: "uppercase", letterSpacing: 1 }}>
          AI Copilot — Ask about {gp.gp_code}
        </h3>
        <ChatPanel gpCode={gp.gp_code} />
      </section>
    </div>
  );
}

function KPI({ title, value, sub, accent, isText }: { title: string; value: any; sub?: string; accent: string; isText?: boolean }) {
  return (
    <div className="glass glow-border" style={{ padding: 20 }}>
      <div style={{ fontSize: 11, color: "#64748b", textTransform: "uppercase", letterSpacing: 1 }}>{title}</div>
      <div style={{ fontSize: isText ? 24 : 36, fontWeight: 800, color: accent, marginTop: 6 }}>
        {isText ? String(value) : Number(value).toFixed(1)}
      </div>
      {sub && <div style={{ fontSize: 12, color: "#94a3b8", marginTop: 4 }}>{sub}</div>}
    </div>
  );
}

function ChatPanel({ gpCode }: { gpCode: string }) {
  const [q, setQ] = useState("");
  const [busy, setBusy] = useState(false);
  const [answer, setAnswer] = useState("");
  const [err, setErr] = useState("");

  async function ask(e: React.FormEvent) {
    e.preventDefault();
    if (!q.trim()) return;
    setBusy(true);
    setErr("");
    setAnswer("");
    try {
      const d = await askChat(q, gpCode, `ui-${gpCode}`);
      setAnswer(d.answer || "No answer returned.");
    } catch (e: any) {
      setErr(e.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <form onSubmit={ask} style={{ display: "flex", gap: 10 }}>
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="e.g. How has this GP improved in 5 years? Where are the weak spots?"
          style={{
            flex: 1, padding: "12px 14px", background: "#0a1224",
            border: "1px solid #1e2b4a", borderRadius: 10, color: "#e2e8f0", fontSize: 14,
          }}
        />
        <button
          disabled={busy}
          style={{
            padding: "12px 22px", background: "linear-gradient(90deg,#38bdf8,#818cf8)",
            color: "#060913", border: 0, borderRadius: 10, fontWeight: 700, cursor: "pointer",
            opacity: busy ? 0.6 : 1,
          }}
        >
          {busy ? "…" : "Ask"}
        </button>
      </form>
      {err && <div style={{ marginTop: 12, color: "#f87171", fontSize: 13 }}>Error: {err}</div>}
      {answer && (
        <pre style={{
          marginTop: 14, padding: 16, background: "#0a1224", border: "1px solid #1e2b4a",
          borderRadius: 10, whiteSpace: "pre-wrap", fontSize: 14, color: "#e2e8f0", lineHeight: 1.6,
        }}>
          {answer}
        </pre>
      )}
    </div>
  );
}
