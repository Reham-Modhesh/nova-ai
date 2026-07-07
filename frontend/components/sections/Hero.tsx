"use client";

import Link from "next/link";
import { Rocket, BrainCircuit, ChartNoAxesCombined } from "lucide-react";

import { Button } from "@/components/ui/button";

export default function Hero() {
  return (
    <section className="relative overflow-hidden">

      {/* Glow */}
      <div className="absolute left-1/2 top-20 h-96 w-96 -translate-x-1/2 rounded-full bg-blue-600/20 blur-[140px]" />

      <div className="relative mx-auto max-w-7xl px-6 py-28">

        <div className="text-center">

          <div className="inline-flex items-center gap-2 rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-2 text-blue-300">

            <Rocket size={18} />

            AI Mission Prediction Platform

          </div>

          <h1 className="mt-8 text-6xl font-extrabold tracking-tight">

            Predict the Future
            <br />

            <span className="text-blue-400">
              Before Launch.
            </span>

          </h1>

          <p className="mx-auto mt-8 max-w-2xl text-lg text-slate-400 leading-8">

            NOVA AI uses Machine Learning to estimate
            mission success probability and analyze
            mission risks before launch.

          </p>

          <div className="mt-10 flex justify-center gap-5">

            <Link href="/mission">

              <Button size="lg">
                Analyze Mission
              </Button>

            </Link>

            <Link href="/history">

              <Button
                variant="outline"
                size="lg"
              >
                View History
              </Button>

            </Link>

          </div>

        </div>

      </div>

    </section>
  );
}