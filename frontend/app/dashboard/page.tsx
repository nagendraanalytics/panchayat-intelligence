"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import dynamic from "next/dynamic";

const API = process.env.NEXT_PUBLIC_API_URL || "";

const IndiaMapDynamic = dynamic(
  () =>
    import("indiamap")
      .then((m: any) => m.IndiaMap || m.default || null)
      .catch(() => null),
  { ssr: false, loading: () => <div style={{ color: "#38bdf8", padding: 24 }}>Loading India map…</div> }
);

const CLASS_COLOR: Record<string, string> = {
  Excellent: "#10b981",
  Good: "#38bdf8",
  Moderate: "#f59e0b",
  Poor: "#ef4444",
  Unrated: "#64748b",
};

function classOf(score: number) {
  if (score >= 80) return "Excellent";
  if (score >= 60) return "Good";
  if (score >= 40) return "Moderate";
  if (score > 0) return "Poor";
  return "Unrated";
}

// Full India states + UTs codes (matches LGD state codes / short names)
const INDIA_STATES_SVG: { code: string; name: string; d: string }[] = [
  { code: "JK", name: "Jammu & Kashmir", d: "M180,20 L240,25 L250,60 L210,70 L170,55 Z" },
  { code: "LA", name: "Ladakh", d: "M240,25 L310,35 L320,75 L280,95 L250,60 Z" },
  { code: "HP", name: "Himachal Pradesh", d: "M200,70 L250,60 L280,95 L250,110 L210,100 Z" },
  { code: "PB", name: "Punjab", d: "M170,55 L210,70 L210,100 L175,110 Z" },
  { code: "HR", name: "Haryana", d: "M175,110 L210,100 L220,135 L185,145 Z" },
  { code: "UK", name: "Uttarakhand", d: "M220,95 L265,105 L270,130 L225,135 Z" },
  { code: "RJ", name: "Rajasthan", d: "M120,130 L185,145 L220,135 L235,185 L180,210 L110,180 Z" },
  { code: "GJ", name: "Gujarat", d: "M80,210 L140,205 L170,235 L160,275 L90,270 L60,245 Z" },
  { code: "UP", name: "Uttar Pradesh", d: "M225,135 L310,130 L350,165 L330,205 L260,200 L235,185 Z" },
  { code: "MP", name: "Madhya Pradesh", d: "M180,210 L235,185 L285,205 L330,205 L325,250 L265,265 L195,250 Z" },
  { code: "MH", name: "Maharashtra", d: "M135,255 L195,250 L255,275 L240,320 L170,325 L120,295 Z" },
  { code: "BR", name: "Bihar", d: "M325,205 L380,200 L390,240 L340,245 Z" },
  { code: "JH", name: "Jharkhand", d: "M320,245 L375,250 L370,290 L325,285 Z" },
  { code: "WB", name: "West Bengal", d: "M375,225 L405,230 L410,290 L380,310 L365,285 Z" },
  { code: "OD", name: "Odisha", d: "M315,285 L370,295 L380,335 L330,350 L290,315 Z" },
  { code: "CG", name: "Chhattisgarh", d: "M255,255 L320,245 L330,330 L285,335 L260,295 Z" },
  { code: "TG", name: "Telangana", d: "M225,320 L285,305 L295,350 L240,360 Z" },
  { code: "AP", name: "Andhra Pradesh", d: "M240,350 L315,335 L340,390 L280,415 L225,385 Z" },
  { code: "KA", name: "Karnataka", d: "M170,325 L235,325 L240,395 L180,415 L145,375 Z" },
  { code: "GA", name: "Goa", d: "M155,350 L170,350 L170,365 L155,365 Z" },
  { code: "TN", name: "Tamil Nadu", d: "M185,415 L235,405 L245,465 L205,485 L180,450 Z" },
  { code: "KL", name: "Kerala", d: "M170,410 L185,415 L180,475 L165,460 Z" },
  { code: "SK", name: "Sikkim", d: "M365,185 L375,185 L375,195 L365,195 Z" },
  { code: "AS", name: "Assam", d: "M395,200 L455,210 L460,235 L405,230 Z" },
  { code: "AR", name: "Arunachal", d: "M465,185 L520,200 L515,220 L460,210 Z" },
  { code: "ML", name: "Meghalaya", d: "M410,235 L440,235 L440,250 L410,250 Z" },
  { code: "MN", name: "Manipur", d: "M445,245 L465,245 L465,270 L445,270 Z" },
  { code: "MZ", name: "Mizoram", d: "M435,265 L455,265 L455,295 L435,295 Z" },
  { code: "NL", name: "Nagaland", d: "M455,215 L475,215 L475,235 L455,235 Z" },
  { code: "TR", name: "Tripura", d: "M425,255 L438,255 L438,270 L425,270 Z" },
  { code: "DL", name: "Delhi", d: "M205,135 L215,135 L215,145 L205,145 Z" },
  { code: "AN", name: "Andaman & Nicobar", d: "M360,440 L370,450 L365,490 L355,480 Z" },
  { code: "CH", name: "Chandigarh", d: "M200,105 L208,105 L208,113 L200,113 Z" },
];

export default function DashboardPage() {
  const router = useRouter();
  const [states, setStates] = useState<any[]>([]);
  const [hover, setHover] = useState<any>(null);
  const [useBuiltIn, setUseBuiltIn] = useState(false);

  useEffect(() => {
    fetch(`${API}/api/hierarchy/states`)
      .then((r) => r.json())
      .then((d) => setStates(d.states || []))
      .catch(() => setStates([]));
  }, []);

  const stateByCode = useMemo(() => {
    const m: Record<string, any> = {};
    states.forEach((s) => (m[String(s.state_code).toUpperCase()] = s));
    return m;
  }, [states]);

  const colors = useMemo(() => {
    const c: Record<string, string> = {};
    states.forEach((s) => {
      c[String(s.state_code).toUpperCase()] = CLASS_COLOR[classOf(s.avg_performance)];
    });
    return c;
  }, [states]);

  const totals = useMemo(() => {
    const gp = states.reduce((a, s) => a + (s.gp_count || 0), 0);
    const perf =
      states.length > 0
        ? states.reduce((a, s) => a + (s.avg_performance || 0), 0) / states.length
        : 0;
    return { gp, perf };
  }, [states]);

  const activeCode = hover?.code?.toUpperCase?.() || null;
  const activeState = activeCode ? stateByCode[activeCode] : null;
  const activeClass = activeState ? classOf(activeState.avg_performance) : "Unrated";
  const activeColor = CLASS_COLOR[activeClass];

  return (
    <div className="grid-bg" style={{ padding: "24px 28px 64px", minHeight: "100vh" }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end", marginBottom: 18 }}>
        <div>
          <div style={{ fontSize: 11, letterSpacing: 2, color: "#38bdf8", fontWeight: 800 }}>
            NATIONAL COMMAND CENTER
          </div>
          <h1 style={{ fontSize: 26, fontWeight: 800, margin: "4px 0 0" }}>
            India — Panchayat Performance Map
          </h1>
          <div style={{ fontSize: 12, color: "#64748b", marginTop: 4 }}>
            Click any state → District → Block → Gram Panchayat → 29 subjects
          </div>
        </div>

        <div style={{ display: "flex", gap: 12 }}>
          <Kpi label="States / UTs" value={String(states.length || "—")} color="#38bdf8" />
          <Kpi label="GPs in DB" value={String(totals.gp || "—")} color="#818cf8" />
          <Kpi label="Avg Performance" value={totals.perf ? totals.perf.toFixed(1) : "—"} color="#10b981" />
        </div>
      </header>

      <div style={{ display: "grid", gridTemplateColumns: "1.65fr 1fr", gap: 16 }}>
        <section className="glass glow-border" style={{ padding: 18, position: "relative" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 10 }}>
            <div style={{ fontSize: 12, color: "#94a3b8", textTransform: "uppercase", letterSpacing: 1 }}>
              State Performance Choropleth
            </div>
            <Legend />
          </div>

          <div className="india-map-box" style={{ position: "relative", width: "100%", height: 520, overflow: "hidden" }}>
            {!useBuiltIn ? (
              <IndiaMapDynamic
                width="100%"
                height="100%"
                zoom={1}
                colors={colors}
                onClick={(s: any) => s?.code && router.push(`/state/${String(s.code).toUpperCase()}`)}
                onHover={(s: any) => setHover(s)}
              />
            ) : (
              <BuiltInIndiaSvg
                stateByCode={stateByCode}
                onHover={setHover}
                onClick={(code) => router.push(`/state/${code}`)}
              />
            )}

            {hover && activeState && (
              <div
                style={{
                  position: "absolute",
                  top: 12,
                  left: 12,
                  padding: "10px 14px",
                  borderRadius: 10,
                  background: "rgba(6,9,19,0.92)",
                  border: `1px solid ${activeColor}`,
                  boxShadow: `0 0 24px ${activeColor}44`,
                  pointerEvents: "none",
                }}
              >
                <div style={{ fontSize: 12, color: "#94a3b8" }}>{hover.name || activeCode}</div>
                <div style={{ display: "flex", alignItems: "baseline", gap: 10 }}>
                  <span style={{ fontSize: 28, fontWeight: 800, color: activeColor }}>
                    {activeState.avg_performance?.toFixed(1) ?? "—"}
                  </span>
                  <span style={{ fontSize: 12, fontWeight: 700, color: activeColor }}>
                    {activeClass}
                  </span>
                </div>
                <div style={{ fontSize: 11, color: "#64748b" }}>
                  {activeState.district_count} districts · {activeState.gp_count} GPs
                </div>
              </div>
            )}
          </div>

          <div style={{ marginTop: 10, display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 11, color: "#64748b" }}>
            <span>Click a state to drill down · classification color scale</span>
            <button
              onClick={() => setUseBuiltIn((v) => !v)}
              style={{
                background: "transparent",
                border: "1px solid #1e2b4a",
                color: "#94a3b8",
                borderRadius: 6,
                padding: "4px 8px",
                fontSize: 11,
                cursor: "pointer",
              }}
            >
              {useBuiltIn ? "Use Package Map" : "Use Built-in SVG"}
            </button>
          </div>
        </section>

        <section style={{ display: "flex", flexDirection: "column", gap: 16 }}>
          <div className="glass glow-border" style={{ padding: 18 }}>
            <div style={{ fontSize: 12, color: "#94a3b8", textTransform: "uppercase", letterSpacing: 1 }}>
              State Score Highlight
            </div>

            {!activeState ? (
              <div style={{ color: "#64748b", fontSize: 13, marginTop: 10 }}>
                Hover a state on the map to highlight its score and classification.
              </div>
            ) : (
              <div style={{ marginTop: 10 }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <div>
                    <div style={{ fontSize: 22, fontWeight: 800 }}>{hover?.name || activeCode}</div>
                    <div style={{ fontSize: 12, color: "#94a3b8" }}>{activeCode}</div>
                  </div>
                  <div
                    style={{
                      padding: "4px 10px",
                      borderRadius: 999,
                      background: `${activeColor}22`,
                      border: `1px solid ${activeColor}`,
                      color: activeColor,
                      fontWeight: 700,
                      fontSize: 12,
                    }}
                  >
                    {activeClass}
                  </div>
                </div>

                <div style={{ fontSize: 44, fontWeight: 800, color: activeColor, marginTop: 10 }}>
                  {activeState.avg_performance?.toFixed(1) ?? "—"}
                </div>

                <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 8, marginTop: 10 }}>
                  <MiniStat label="Status" value={activeState.avg_status} />
                  <MiniStat label="Improvement" value={activeState.avg_improvement} />
                  <MiniStat label="GPs" value={activeState.gp_count} raw />
                </div>

                <Link
                  href={`/state/${activeCode}`}
                  style={{
                    display: "inline-block",
                    marginTop: 14,
                    padding: "10px 14px",
                    borderRadius: 8,
                    background: "linear-gradient(90deg,#38bdf8,#818cf8)",
                    color: "#060913",
                    fontWeight: 800,
                    fontSize: 13,
                    textDecoration: "none",
                  }}
                >
                  Open State Cascade →
                </Link>
              </div>
            )}
          </div>

          <div className="glass" style={{ padding: 18, flex: 1, minHeight: 260, display: "flex", flexDirection: "column" }}>
            <div style={{ fontSize: 12, color: "#94a3b8", textTransform: "uppercase", letterSpacing: 1, marginBottom: 8 }}>
              States Ranked by Performance
            </div>
            <div style={{ overflowY: "auto", maxHeight: 330 }}>
              {[...states]
                .sort((a, b) => (b.avg_performance || 0) - (a.avg_performance || 0))
                .map((s) => {
                  const cls = classOf(s.avg_performance);
                  const col = CLASS_COLOR[cls];
                  return (
                    <Link
                      key={s.state_code}
                      href={`/state/${s.state_code}`}
                      style={{
                        display: "flex",
                        justifyContent: "space-between",
                        alignItems: "center",
                        padding: "8px 6px",
                        textDecoration: "none",
                        color: "#e2e8f0",
                        borderBottom: "1px solid #111c33",
                        fontSize: 13,
                      }}
                    >
                      <span>
                        <span
                          style={{
                            display: "inline-block",
                            width: 8,
                            height: 8,
                            borderRadius: "50%",
                            background: col,
                            marginRight: 8,
                          }}
                        />
                        <b>{s.state_code}</b>{" "}
                        <span style={{ color: "#64748b", fontSize: 11 }}>({s.gp_count} GPs)</span>
                      </span>
                      <span style={{ fontWeight: 800, color: col }}>
                        {s.avg_performance?.toFixed(1)}
                      </span>
                    </Link>
                  );
                })}
            </div>
          </div>
        </section>
      </div>
    </div>
  );
}

function BuiltInIndiaSvg({
  stateByCode,
  onHover,
  onClick,
}: {
  stateByCode: Record<string, any>;
  onHover: (s: any) => void;
  onClick: (code: string) => void;
}) {
  return (
    <svg viewBox="0 0 560 520" style={{ width: "100%", height: "100%", display: "block" }}>
      {INDIA_STATES_SVG.map((st) => {
        const data = stateByCode[st.code];
        const score = data?.avg_performance ?? 0;
        const cls = classOf(score);
        const fill = CLASS_COLOR[cls];
        return (
          <path
            key={st.code}
            d={st.d}
            fill={fill}
            fillOpacity={data ? 0.85 : 0.25}
            stroke="#060913"
            strokeWidth={1.5}
            style={{ cursor: "pointer", transition: "fill-opacity 120ms" }}
            onMouseEnter={() => onHover({ code: st.code, name: st.name })}
            onMouseLeave={() => onHover(null)}
            onClick={() => onClick(st.code)}
          >
            <title>{st.name} — {score ? score.toFixed(1) : "No data"}</title>
          </path>
        );
      })}
    </svg>
  );
}

function Kpi({ label, value, color }: { label: string; value: string; color: string }) {
  return (
    <div className="glass" style={{ padding: "10px 16px", minWidth: 130 }}>
      <div style={{ fontSize: 10, color: "#64748b", textTransform: "uppercase", letterSpacing: 1 }}>{label}</div>
      <div style={{ fontSize: 22, fontWeight: 800, color }}>{value}</div>
    </div>
  );
}

function MiniStat({ label, value, raw }: { label: string; value: any; raw?: boolean }) {
  return (
    <div style={{ padding: 8, borderRadius: 8, background: "#0a1224", border: "1px solid #1e2b4a" }}>
      <div style={{ fontSize: 10, color: "#64748b" }}>{label}</div>
      <div style={{ fontSize: 15, fontWeight: 800 }}>
        {raw ? value ?? "—" : Number(value || 0).toFixed(1)}
      </div>
    </div>
  );
}

function Legend() {
  return (
    <div style={{ display: "flex", gap: 12, fontSize: 11, color: "#94a3b8" }}>
      {Object.entries(CLASS_COLOR).map(([name, col]) => (
        <span key={name} style={{ display: "flex", alignItems: "center", gap: 5 }}>
          <span style={{ width: 10, height: 10, borderRadius: 2, background: col }} />
          {name}
        </span>
      ))}
    </div>
  );
}
