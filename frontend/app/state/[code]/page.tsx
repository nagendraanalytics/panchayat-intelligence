"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";

const API = process.env.NEXT_PUBLIC_API_URL || "";
const COLOR = (s: number) => (s >= 80 ? "#34d399" : s >= 60 ? "#38bdf8" : s >= 40 ? "#fbbf24" : "#f87171");

export default function StatePage() {
  const params = useParams();
  const code = decodeURIComponent(params.code as string).toUpperCase();
  const [data, setData] = useState<any>(null);
  const [openDistrict, setOpenDistrict] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API}/api/hierarchy/state/${code}`).then((r) => r.json()).then(setData);
  }, [code]);

  if (!data) return <div className="grid-bg" style={{ minHeight: "100vh", padding: 40 }}>Loading state…</div>;

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px 64px" }}>
      <header style={{ marginBottom: 20 }}>
        <Link href="/states" style={{ color: "#64748b", fontSize: 13 }}>← All States</Link>
        <h1 style={{ fontSize: 28, fontWeight: 800, margin: "4px 0 0" }}>State: {data.state_code}</h1>
        <div style={{ fontSize: 13, color: "#94a3b8" }}>
          {data.district_count} districts · {data.gp_count} GPs · Avg performance{" "}
          <b style={{ color: COLOR(data.avg_performance) }}>{data.avg_performance}</b>
        </div>
      </header>

      <section className="glass" style={{ padding: 20, marginBottom: 16 }}>
        <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>State-level 29 Subject Averages</h3>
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
        <h3 style={{ fontSize: 14, color: "#94a3b8", marginTop: 0 }}>Districts — click to drill into Blocks & GPs</h3>
        {data.districts.map((d: any) => (
          <div key={d.district_code} style={{ marginBottom: 10, background: "#0a1224", borderRadius: 10, border: "1px solid #1e2b4a" }}>
            <div
              onClick={() => setOpenDistrict(openDistrict === d.district_code ? null : d.district_code)}
              style={{ display: "flex", justifyContent: "space-between", padding: 14, cursor: "pointer" }}
            >
              <div>
                <div style={{ fontWeight: 700 }}>
                  {d.district_name} <span style={{ color: "#64748b", fontSize: 12 }}>({d.district_code})</span>
                </div>
                <div style={{ fontSize: 12, color: "#94a3b8" }}>
                  {d.gp_count} GPs · E:{d.excellent_count} G:{d.good_count} M:{d.moderate_count} P:{d.poor_count}
                </div>
              </div>
              <div style={{ textAlign: "right" }}>
                <div style={{ fontSize: 20, fontWeight: 800, color: COLOR(d.avg_performance) }}>{d.avg_performance}</div>
                <Link href={`/district/${data.state_code}/${d.district_code}`} style={{ fontSize: 12, color: "#38bdf8" }}>
                  Open District →
                </Link>
              </div>
            </div>

            {openDistrict === d.district_code && (
              <div style={{ padding: "0 14px 14px" }}>
                <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(140px, 1fr))", gap: 8 }}>
                  {d.subjects.map((s: any) => (
                    <div key={s.subject_no} style={{ padding: 8, background: "#060913", borderRadius: 6, border: `1px solid ${COLOR(s.score)}44` }}>
                      <div style={{ fontSize: 10, color: "#64748b" }}>#{s.subject_no} T{s.tier}</div>
                      <div style={{ fontWeight: 700, color: COLOR(s.score) }}>{s.score}</div>
                      <div style={{ fontSize: 9, color: "#94a3b8", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{s.name}</div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        ))}
      </section>
    </div>
  );
}
