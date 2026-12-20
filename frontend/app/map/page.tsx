"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import {
  ScatterChart, Scatter, XAxis, YAxis, ZAxis, Tooltip,
  ResponsiveContainer, Cell,
} from "recharts";
import { getMapGPs } from "../../lib/api";

const CLASS_COLOR: Record<string, string> = {
  Excellent: "#34d399",
  Good: "#38bdf8",
  Moderate: "#fbbf24",
  Poor: "#f87171",
  Unrated: "#64748b",
};

export default function MapPage() {
  const [data, setData] = useState<any[]>([]);
  const [selected, setSelected] = useState<any>(null);
  const [filter, setFilter] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getMapGPs()
      .then((d) => setData(d.gps || []))
      .finally(() => setLoading(false));
  }, []);

  const filtered = filter
    ? data.filter((g) =>
        `${g.name} ${g.district_name} ${g.state_code} ${g.gp_code}`
          .toLowerCase()
          .includes(filter.toLowerCase())
      )
    : data;

  const byDistrict = Object.values(
    filtered.reduce((acc: any, g) => {
      const k = `${g.state_code}-${g.district_name}`;
      if (!acc[k]) acc[k] = { district: g.district_name, state: g.state_code, gps: [] };
      acc[k].gps.push(g);
      return acc;
    }, {})
  ) as any[];

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px" }}>
      <header style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 20, flexWrap: "wrap", gap: 12 }}>
        <div>
          <Link href="/" style={{ color: "#64748b", fontSize: 13 }}>← Home</Link>
          <h1 style={{ fontSize: 28, fontWeight: 800, margin: "4px 0 0" }}>
            National Panchayat Map & District Indicators
          </h1>
        </div>
        <div style={{ display: "flex", gap: 10 }}>
          <input
            placeholder="Filter GP / District / State…"
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            style={{
              padding: "10px 14px", background: "#0a1224", border: "1px solid #1e2b4a",
              borderRadius: 8, color: "#e2e8f0", width: 260,
            }}
          />
          <Link
            href="/gp/LGD-999999"
            style={{
              padding: "10px 16px", background: "linear-gradient(90deg,#38bdf8,#818cf8)",
              color: "#060913", borderRadius: 8, fontWeight: 700, textDecoration: "none",
            }}
          >
            Demo GP →
          </Link>
        </div>
      </header>

      <div className="glass" style={{ padding: 20, marginBottom: 20 }}>
        <div style={{ fontSize: 12, color: "#64748b", marginBottom: 8, display: "flex", justifyContent: "space-between" }}>
          <span>INDIA GP SCATTER MAP · SIZE = PERFORMANCE · COLOR = CLASS</span>
          <span>{filtered.length} / {data.length} GPs</span>
        </div>
        {loading ? (
          <div style={{ height: 420, display: "flex", alignItems: "center", justifyContent: "center", color: "#38bdf8" }}>
            Loading map data…
          </div>
        ) : (
          <ResponsiveContainer width="100%" height={420}>
            <ScatterChart margin={{ top: 20, right: 30, bottom: 20, left: 20 }}>
              <XAxis type="number" dataKey="longitude" name="Longitude" domain={[68, 98]} stroke="#475569" tick={{ fill: "#64748b" }} />
              <YAxis type="number" dataKey="latitude" name="Latitude" domain={[6, 36]} stroke="#475569" tick={{ fill: "#64748b" }} />
              <ZAxis type="number" dataKey="performance" range={[100, 520]} />
              <Tooltip
                cursor={{ strokeDasharray: "3 3" }}
                content={({ payload }) => {
                  if (!payload || !payload.length) return null;
                  const g = payload[0].payload;
                  return (
                    <div style={{ background: "#0d1425", border: "1px solid #1e2b4a", padding: 12, borderRadius: 8, fontSize: 12 }}>
                      <strong>{g.name} ({g.gp_code})</strong>
                      <div>{g.district_name}, {g.state_code}</div>
                      <div>Performance: <b style={{ color: CLASS_COLOR[g.class] }}>{g.performance}</b> ({g.class})</div>
                      <div>Quadrant: {g.quadrant}</div>
                    </div>
                  );
                }}
              />
              <Scatter data={filtered} onClick={(pt) => pt && setSelected(pt)}>
                {filtered.map((g) => (
                  <Cell key={g.gp_code} fill={CLASS_COLOR[g.class] || "#64748b"} fillOpacity={0.9} stroke="#fff" strokeWidth={1} />
                ))}
              </Scatter>
            </ScatterChart>
          </ResponsiveContainer>
        )}
        <div style={{ display: "flex", gap: 16, fontSize: 12, color: "#94a3b8", marginTop: 8 }}>
          {Object.entries(CLASS_COLOR).map(([k, v]) => (
            <span key={k}><span style={{ color: v }}>●</span> {k}</span>
          ))}
        </div>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1.3fr 1fr", gap: 16 }}>
        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>Districts ({byDistrict.length})</h3>
          <div style={{ maxHeight: 380, overflowY: "auto", display: "flex", flexDirection: "column", gap: 8 }}>
            {byDistrict.map((d: any) => {
              const avg = d.gps.reduce((s: number, g: any) => s + (g.performance || 0), 0) / d.gps.length;
              return (
                <div
                  key={`${d.state}-${d.district}`}
                  onClick={() => setSelected(d.gps[0])}
                  style={{
                    padding: 12, background: "#0a1224", border: "1px solid #1e2b4a",
                    borderRadius: 8, cursor: "pointer", display: "flex", justifyContent: "space-between",
                  }}
                >
                  <div>
                    <div style={{ fontWeight: 700 }}>{d.district} <span style={{ color: "#64748b", fontSize: 12 }}>({d.state})</span></div>
                    <div style={{ fontSize: 12, color: "#94a3b8" }}>{d.gps.length} GP(s)</div>
                  </div>
                  <div style={{ fontWeight: 800, color: avg >= 70 ? "#34d399" : avg >= 55 ? "#38bdf8" : "#fbbf24" }}>
                    {avg.toFixed(1)}
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <div className="glass" style={{ padding: 20 }}>
          <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>Selected GP</h3>
          {!selected ? (
            <div style={{ color: "#64748b", fontSize: 13 }}>Click a bubble or district to inspect a GP.</div>
          ) : (
            <div>
              <div style={{ fontSize: 22, fontWeight: 800 }}>{selected.name}</div>
              <div style={{ fontSize: 13, color: "#94a3b8" }}>{selected.gp_code} · {selected.district_name}, {selected.state_code}</div>
              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10, marginTop: 14 }}>
                <Kpi label="Performance" value={selected.performance} color="#38bdf8" />
                <Kpi label="Status" value={selected.status} color="#818cf8" />
                <Kpi label="Improvement" value={selected.improvement} color="#34d399" />
                <Kpi label="Class" value={selected.class} color={CLASS_COLOR[selected.class] || "#fff"} isText />
              </div>
              <Link
                href={`/gp/${encodeURIComponent(selected.gp_code)}`}
                style={{
                  display: "inline-block", marginTop: 18, padding: "10px 16px",
                  background: "linear-gradient(90deg,#38bdf8,#818cf8)", color: "#060913",
                  borderRadius: 8, fontWeight: 700, textDecoration: "none",
                }}
              >
                Open Full GP Command Center →
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

function Kpi({ label, value, color, isText }: any) {
  return (
    <div style={{ background: "#0a1224", border: "1px solid #1e2b4a", padding: 12, borderRadius: 8 }}>
      <div style={{ fontSize: 11, color: "#64748b", textTransform: "uppercase" }}>{label}</div>
      <div style={{ fontSize: isText ? 18 : 22, fontWeight: 800, color }}>{isText ? value : Number(value).toFixed(1)}</div>
    </div>
  );
}
