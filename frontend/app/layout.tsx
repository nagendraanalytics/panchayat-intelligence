import type { Metadata } from "next";
import "./globals.css";
import DashboardShell from "../components/DashboardShell";

export const metadata: Metadata = {
  title: "Panchayat Intelligence — Command Center",
  description: "29-subject Gram Panchayat assessment dashboard",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <DashboardShell>{children}</DashboardShell>
      </body>
    </html>
  );
}
