"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";

const NAV = [
  { href: "/dashboard", label: "India Map", icon: "🗺️" },
  { href: "/states", label: "States Cascade", icon: "🏛️" },
  { href: "/map", label: "GP Scatter Map", icon: "📍" },
  { href: "/gp/LGD-999999", label: "Demo GP (Rampur)", icon: "🏡" },
];

export default function DashboardShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div style={{ display: "flex", minHeight: "100vh", background: "#060913", color: "#e2e8f0" }}>
      {/* Sidebar */}
      <aside
        style={{
          width: 240,
          flexShrink: 0,
          borderRight: "1px solid #1e2b4a",
          background: "#090f1f",
          padding: "20px 14px",
          display: "flex",
          flexDirection: "column",
          gap: 24,
        }}
      >
        <div>
          <Link href="/dashboard" style={{ textDecoration: "none", color: "#e2e8f0" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
              <span
                className="pulse-slow"
                style={{
                  width: 10,
                  height: 10,
                  borderRadius: "50%",
                  background: "#38bdf8",
                  boxShadow: "0 0 10px #38bdf8",
                }}
              />
              <div>
                <div style={{ fontWeight: 800, fontSize: 15, letterSpacing: 0.5 }}>Panchayat IQ</div>
                <div style={{ fontSize: 10, color: "#64748b", letterSpacing: 1.5 }}>COMMAND CENTER</div>
              </div>
            </div>
          </Link>
        </div>

        <nav style={{ display: "flex", flexDirection: "column", gap: 6 }}>
          {NAV.map((item) => {
            const active =
              pathname === item.href ||
              (item.href !== "/dashboard" && pathname?.startsWith(item.href));
            return (
              <Link
                key={item.href}
                href={item.href}
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: 10,
                  padding: "10px 12px",
                  borderRadius: 8,
                  textDecoration: "none",
                  fontSize: 13,
                  fontWeight: active ? 700 : 500,
                  color: active ? "#38bdf8" : "#94a3b8",
                  background: active ? "#0f1b33" : "transparent",
                  border: active ? "1px solid #1e3a5f" : "1px solid transparent",
                }}
              >
                <span>{item.icon}</span>
                <span>{item.label}</span>
              </Link>
            );
          })}
        </nav>

        <div style={{ marginTop: "auto", fontSize: 11, color: "#475569", borderTop: "1px solid #1e2b4a", paddingTop: 14 }}>
          <div>29 Eleventh Schedule subjects</div>
          <div>Rules + ML + Hybrid RAG + Qwen</div>
          <div style={{ marginTop: 6 }}>pi.2.29.197.65.nip.io</div>
        </div>
      </aside>

      {/* Main area */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", minWidth: 0 }}>
        {/* Topbar */}
        <header
          style={{
            height: 56,
            borderBottom: "1px solid #1e2b4a",
            background: "#090f1f",
            display: "flex",
            alignItems: "center",
            justifyContent: "space-between",
            padding: "0 24px",
            flexShrink: 0,
          }}
        >
          <div style={{ fontSize: 13, color: "#94a3b8" }}>
            State → District → Block → GP → 29 Subjects → Sub-component → Indicator
          </div>

          <form
            action="/gp"
            onSubmit={(e) => {
              e.preventDefault();
              const fd = new FormData(e.currentTarget);
              const code = String(fd.get("gp") || "").trim();
              if (code) window.location.href = `/gp/${encodeURIComponent(code)}`;
            }}
            style={{ display: "flex", gap: 8 }}
          >
            <input
              name="gp"
              placeholder="Jump to GP (e.g. LGD-999999)"
              style={{
                padding: "6px 12px",
                fontSize: 12,
                background: "#0a1224",
                border: "1px solid #1e2b4a",
                borderRadius: 8,
                color: "#e2e8f0",
                width: 220,
              }}
            />
            <button
              type="submit"
              style={{
                padding: "6px 14px",
                fontSize: 12,
                fontWeight: 700,
                background: "linear-gradient(90deg,#38bdf8,#818cf8)",
                color: "#060913",
                border: 0,
                borderRadius: 8,
                cursor: "pointer",
              }}
            >
              Go →
            </button>
          </form>
        </header>

        <div style={{ flex: 1, overflow: "auto" }}>{children}</div>
      </div>
    </div>
  );
}
