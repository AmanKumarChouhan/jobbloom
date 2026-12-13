import "@fontsource/jersey-10/latin-400.css";
import "@fontsource-variable/dm-sans";
import "./globals.css";
import "./dashboard.css";

export const metadata = {
  title: "JobBloom • Pixel Career Journey",
  description:
    "Explore a sample career path, find opportunities and build a portfolio in JobBloom’s pixel world.",
};

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
