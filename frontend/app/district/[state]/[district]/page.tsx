"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";

const API = process.env.NEXT_PUBLIC_API_URL || "";
const COLOR = (s: number) => (s >= 80 ? "#34d399" : s >= 60 ? "#38bdf8" : s >= 40 ? "#fbbf24" : "#f87171");

export default function DistrictPage() {
  const params = useParams();
  const state = decodeURIComponent(params.state as string).toUpperCase();
  const district = decodeURIComponent(params.district as string);
  const [data, setData] = useState<any>(null);
  const [openBlock, setOpenBlock] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API}/api/hierarchy/district/${state}/${district}`).then((r) => r.json()).then(setData);
  }, [state, district]);

  if (!data) return <div className="grid-bg" style={{ minHeight: "100vh", padding: 40 }}>Loading district…</div>;

  const gpsByBlock = data.gps.reduce((acc: any, g: any) => {
    const k = g.block_code || "UNMAPPED";
    if (!acc[k]) acc[k] = [];
    acc[k].push(g);
    return acc;
  }, {});

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px 64px" }}>
      <header style={{ marginBottom: 20 }}>
        <Link href={`/state/${state}`} style={{ color: "#64748b", fontSize: 13 }}>← {state} districts</Link>
        <h1 style={{ fontSize: 28, fontWeight: 800, margin: "4px 0 0" }}>{data.district_name} ({data.district_code})</h1>
        <div style={{ fontSize: 13, color: "#94a3b8" }}>
          {data.gp_count} GPs · Avg performance <b style={{ color: COLOR(data.avg_performance) }}>{data.avg_performance}</b>
        </div>
      </header>

      <section className="glass" style={{ padding: 20, marginBottom: 16 }}>
        <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>District-level 29 Subject Averages</h3>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(150px, 1fr))", gap: 8 }}>
          {data.subjects.map((s: any) => (
            <div key={s.subject_no} style={{ padding: 10, background: "#0a1224", borderRadius: 8, border: `1px solid ${COLOR(s.score)}55` }}>
              <div style={{ fontSize: 11, color: "#64748b" }}>#{s.subject_no} · T{s.tier}</div>
              <div style={{ fontSize: 18, fontWeight: 800, color: COLOR(s.score) }}>{s.score}</div>
              <div style={{ fontSize: 10, color: "#94a3b8", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{s.name}</div>
            </div>
          ))}
        </div>
      </section>

      <section className="glass" style={{ padding: 20 }}>
        <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>Blocks → GPs — click a block to expand GPs, click a GP for 29-subject command center</h3>

        {data.blocks.map((b: any) => (
          <div key={b.block_code} style={{ marginBottom: 10, background: "#0a1224", borderRadius: 10, border: "1px solid #1e2b4a" }}>
            <div
              onClick={() => setOpenBlock(openBlock === b.block_code ? null : b.block_code)}
              style={{ display: "flex", justifyContent: "space-between", padding: 14, cursor: "pointer" }}
            >
              <div>
                <div style={{ fontWeight: 700 }}>{b.block_name} <span style={{ color: "#64748b", fontSize: 12 }}>({b.block_code})</span></div>
                <div style={{ fontSize: 12, color: "#94a3b8" }}>{b.gp_count} GPs</div>
              </div>
              <div style={{ fontSize: 20, fontWeight: 800, color: COLOR(b.avg_performance) }}>{b.avg_performance}</div>
            </div>

            {openBlock === b.block_code && (
              <div style={{ padding: "0 14px 14px" }}>
                {(gpsByBlock[b.block_code] || []).map((g: any) => (
                  <div key={g.gp_code} style={{ display: "flex", justifyContent: "space-between", padding: 10, borderTop: "1px solid #111c33" }}>
                    <Link href={`/gp/${encodeURIComponent(g.gp_code)}`} style={{ color: "#38bdf8", textDecoration: "none" }}>
                      {g.name} ({g.gp_code})
                    </Link>
                    <span style={{ fontWeight: 700, color: COLOR(g.performance) }}>{g.performance} · {g.class}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}
      </section>
    </div>
  );
}
