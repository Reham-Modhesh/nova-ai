"use client";

import Link from "next/link";
import { Rocket } from "lucide-react";

import { Button } from "@/components/ui/button";
import { usePathname } from "next/navigation";
import ThemeToggle from "./ThemeToggle";


export default function Navbar() {
  const pathname = usePathname();

  return (
    <header className="fixed top-0 left-0 right-0 z-50">

      <div className="mx-auto max-w-7xl px-6 py-4">

        <div className="flex items-center justify-between rounded-2xl border border-white/10 bg-white/5 backdrop-blur-xl px-6 py-4 shadow-xl">

          {/* Logo */}

          <Link
            href="/"
            className="flex items-center gap-3"
          >
            <Rocket className="text-blue-500" />

            <span className="text-xl font-bold">
              NOVA AI
            </span>

          </Link>

          {/* Links */}

          <Link
  href="/about"
  className={`transition ${
    pathname === "/about"
      ? "text-blue-400 font-semibold"
      : "text-slate-300 hover:text-white"
  }`}
>
  About
</Link>

          <nav className="hidden md:flex items-center gap-8">

            <Link
              href="/"
              className="text-slate-300 hover:text-white transition"
            >
              Home
            </Link>

            <Link
  href="/mission"
  className={`transition ${
    pathname === "/mission"
      ? "text-blue-400 font-semibold"
      : "text-slate-300 hover:text-white"
  }`}
>
  Mission
</Link>

<Link href="/insights">
  Insights
</Link>

            <Link
  href="/history"
  className={`transition ${
    pathname === "/history"
      ? "text-blue-400 font-semibold"
      : "text-slate-300 hover:text-white"
  }`}
>

              History
            </Link>

          </nav>

          <ThemeToggle />

        </div>

      </div>

    </header>
  );
}