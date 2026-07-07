"use client";

import {
  Rocket,
  BrainCircuit,
  ChartNoAxesCombined,
} from "lucide-react";

import {
  Card,
  CardContent,
} from "@/components/ui/card";

const features = [
  {
    icon: Rocket,
    title: "Mission Planning",
    desc: "Analyze space missions before launch."
  },
  {
    icon: BrainCircuit,
    title: "Machine Learning",
    desc: "AI predicts mission success probability."
  },
  {
    icon: ChartNoAxesCombined,
    title: "Mission Analytics",
    desc: "Track historical mission performance."
  },
];

export default function Features() {
  return (
    <section className="mx-auto max-w-7xl px-6 py-24">

      <h2 className="text-center text-4xl font-bold">

        Why NOVA AI?

      </h2>

      <div className="mt-16 grid gap-8 md:grid-cols-3">

        {features.map((feature) => {

          const Icon = feature.icon;

          return (

            <Card
              key={feature.title}
              className="border-white/10 bg-white/5 backdrop-blur-xl transition hover:-translate-y-2 hover:border-blue-500/40"
            >

              <CardContent className="p-8">

                <div className="mb-6 flex h-14 w-14 items-center justify-center rounded-xl bg-blue-500/20">

                  <Icon className="text-blue-400" />

                </div>

                <h3 className="text-2xl font-bold">

                  {feature.title}

                </h3>

                <p className="mt-4 text-slate-400">

                  {feature.desc}

                </p>

              </CardContent>

            </Card>

          );

        })}

      </div>

    </section>
  );
}