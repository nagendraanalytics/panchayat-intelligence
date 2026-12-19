import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Panchayat Intelligence — Command Center",
  description: "29-subject Gram Panchayat assessment dashboard",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
