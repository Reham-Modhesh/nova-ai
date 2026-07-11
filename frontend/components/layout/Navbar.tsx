"use client";

import Link from "next/link";
import { Rocket } from "lucide-react";
import { usePathname } from "next/navigation";

const navLinks = [
  {
    name: "Home",
    href: "/",
  },
  {
    name: "About",
    href: "/about",
  },
  {
    name: "Mission",
    href: "/mission",
  },
  {
    name: "Insights",
    href: "/insights",
  },
  {
    name: "History",
    href: "/history",
  },
];

export default function Navbar() {
  const pathname = usePathname();

  return (
    <header className="fixed left-0 right-0 top-0 z-50">
      <div className="mx-auto max-w-7xl px-6 py-4">
        <div className="flex items-center rounded-2xl border border-white/10 bg-white/5 px-6 py-4 shadow-xl backdrop-blur-xl">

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

          {/* Navigation Links */}
          <nav className="ml-auto hidden items-center gap-8 md:flex">
            {navLinks.map((link) => {
              const isActive = pathname === link.href;

              return (
                <Link
                  key={link.href}
                  href={link.href}
                  className={`transition ${
                    isActive
                      ? "font-semibold text-blue-400"
                      : "text-slate-300 hover:text-white"
                  }`}
                >
                  {link.name}
                </Link>
              );
            })}
          </nav>

        </div>
      </div>
    </header>
  );
}