import "./globals.css";
import Navbar from "@/components/layout/Navbar";
import Footer from "@/components/layout/Footer";
import { ThemeProvider } from "@/components/theme-provider";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>

        <ThemeProvider>

          <Navbar />

          <main className="pt-28">
            {children}
          </main>

          <Footer />

        </ThemeProvider>

      </body>
    </html>
  );
}