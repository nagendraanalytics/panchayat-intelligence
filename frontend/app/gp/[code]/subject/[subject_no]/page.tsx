"use client";
import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";

const API = process.env.NEXT_PUBLIC_API_URL || "";

const COLOR = (s: number) =>
  s >= 80 ? "#34d399" : s >= 60 ? "#38bdf8" : s >= 40 ? "#fbbf24" : "#f87171";

const SUBJECT_NAMES: Record<number, string> = {
  1: "Agriculture, including agricultural extension",
  2: "Land improvement, land reforms, consolidation & soil conservation",
  3: "Minor irrigation, water management & watershed development",
  4: "Animal husbandry, dairying & poultry",
  5: "Fisheries",
  6: "Social and farm forestry",
  7: "Minor forest produce",
  8: "Small-scale industries, incl. food processing",
  9: "Khadi, village & cottage industries",
  10: "Rural housing",
  11: "Drinking water",
  12: "Fuel and fodder",
  13: "Roads, culverts, bridges, ferries, waterways",
  14: "Rural electrification, incl. distribution",
  15: "Non-conventional energy sources",
  16: "Poverty alleviation programmes",
  17: "Education, incl. primary & secondary schools",
  18: "Technical training and vocational education",
  19: "Adult and non-formal education",
  20: "Libraries",
  21: "Cultural activities",
  22: "Markets and fairs",
  23: "Health and sanitation, incl. PHCs & dispensaries",
  24: "Family and child welfare",
  25: "Women and child development",
  26: "Social welfare, incl. handicapped & mentally retarded",
  27: "Welfare of weaker sections (SC/ST)",
  28: "Public distribution system",
  29: "Maintenance of community assets",
};

export default function SubjectDrilldown() {
  const params = useParams();
  const gpCode = decodeURIComponent(params.code as string);
  const subjectNo = Number(params.subject_no);

  const [data, setData] = useState<any>(null);
  const [err, setErr] = useState("");

  useEffect(() => {
    fetch(`${API}/api/gp/${encodeURIComponent(gpCode)}/subject/${subjectNo}`)
      .then(async (r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then(setData)
      .catch((e) => setErr(e.message));
  }, [gpCode, subjectNo]);

  if (err)
    return (
      <div className="grid-bg" style={{ minHeight: "100vh", padding: 40 }}>
        <div className="glass" style={{ padding: 24, maxWidth: 600 }}>
          <h2>Error loading subject</h2>
          <p style={{ color: "#f87171" }}>{err}</p>
          <Link href={`/gp/${gpCode}`} style={{ color: "#38bdf8" }}>← Back to GP</Link>
        </div>
      </div>
    );

  if (!data)
    return (
      <div className="grid-bg" style={{ minHeight: "100vh", padding: 40 }}>
        <div className="glass" style={{ padding: 24 }}>Loading subject drill-down…</div>
      </div>
    );

  const title = SUBJECT_NAMES[data.subject_no] || `Subject ${data.subject_no}`;

  return (
    <div className="grid-bg" style={{ minHeight: "100vh", padding: "24px 32px 64px" }}>
      <header style={{ marginBottom: 24 }}>
        <div style={{ display: "flex", gap: 14, alignItems: "center" }}>
          <Link href={`/gp/${gpCode}`} style={{ color: "#64748b", fontSize: 13 }}>
            ← {gpCode} Command Center
          </Link>
          <Link href="/map" style={{ color: "#38bdf8", fontSize: 13 }}>National Map</Link>
        </div>
        <h1 style={{ fontSize: 26, fontWeight: 800, margin: "8px 0 4px" }}>
          Subject {data.subject_no} — {title}
        </h1>
        <div style={{ display: "flex", gap: 14, alignItems: "center", fontSize: 13, color: "#94a3b8" }}>
          <span style={{ color: COLOR(data.score), fontWeight: 700, fontSize: 16 }}>
            Score {data.score} · {data.class_band}
          </span>
          <span>Tier {data.tier}</span>
          <span>Improvement {data.improvement}</span>
          <span>{data.sub_components.length} sub-components</span>
        </div>
      </header>

      {data.sub_components.map((sc: any) => (
        <section key={sc.sub_component_id} className="glass" style={{ padding: 20, marginBottom: 16 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12 }}>
            <h2 style={{ fontSize: 16, margin: 0 }}>
              <span style={{ color: "#38bdf8" }}>{sc.sub_component_id}</span> · {sc.name}
            </h2>
            <span style={{ fontSize: 12, color: "#64748b" }}>
              Weight {(sc.weight * 100).toFixed(0)}%
            </span>
          </div>

          <div style={{ overflowX: "auto" }}>
            <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13 }}>
              <thead>
                <tr style={{ textAlign: "left", color: "#94a3b8", borderBottom: "1px solid #1e2b4a" }}>
                  <th style={{ padding: 8 }}>Indicator</th>
                  <th style={{ padding: 8 }}>Value / Target</th>
                  <th style={{ padding: 8 }}>Score</th>
                  <th style={{ padding: 8 }}>Source</th>
                  <th style={{ padding: 8 }}>Problem</th>
                  <th style={{ padding: 8 }}>Improvement</th>
                  <th style={{ padding: 8 }}>Scheme / Attribution</th>
                </tr>
              </thead>
              <tbody>
                {sc.indicators.map((ind: any) => (
                  <tr key={ind.indicator_id} style={{ borderBottom: "1px solid #111c33" }}>
                    <td style={{ padding: 8 }}>
                      <div style={{ fontWeight: 600 }}>{ind.name}</div>
                      <div style={{ fontSize: 11, color: "#64748b" }}>{ind.indicator_id}</div>
                    </td>
                    <td style={{ padding: 8 }}>
                      <b>{ind.raw_value ?? "—"}</b> {ind.unit}
                      <div style={{ fontSize: 11, color: "#64748b" }}>target {ind.target_value ?? "—"}</div>
                    </td>
                    <td style={{ padding: 8, fontWeight: 700, color: COLOR(ind.score || 0) }}>
                      {ind.score ?? "—"}
                    </td>
                    <td style={{ padding: 8, color: "#94a3b8" }}>{ind.source_type} · {ind.evidence_ref || "—"}</td>
                    <td style={{ padding: 8, color: "#fbbf24" }}>{ind.problem || "—"}</td>
                    <td style={{ padding: 8, color: "#34d399" }}>{ind.improvement || "—"}</td>
                    <td style={{ padding: 8, color: "#38bdf8" }}>
                      {ind.scheme || "—"}
                      {ind.attribution_tier != null && (
                        <span style={{ marginLeft: 6, fontSize: 11, color: "#94a3b8" }}>
                          (A={ind.attribution_tier})
                        </span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      ))}
    </div>
  );
}
