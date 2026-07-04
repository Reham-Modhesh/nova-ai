import { Button } from "@/components/ui/button";

export default function Hero() {
  return (
    <section className="min-h-screen bg-black text-white flex items-center">
      <div className="mx-auto max-w-7xl px-6">
        <div className="max-w-3xl">
          <p className="mb-4 text-sm uppercase tracking-[0.3em] text-blue-400">
            Artificial Intelligence for Space
          </p>

          <h1 className="text-6xl font-extrabold leading-tight">
            Build the Future of
            <span className="text-blue-500"> Space Intelligence</span>
          </h1>

          <p className="mt-6 text-lg text-zinc-400">
            NOVA AI helps engineers, students, and researchers analyze space
            missions using artificial intelligence and interactive
            visualizations.
          </p>

          <div className="mt-8 flex gap-4">
            <Button size="lg">Get Started</Button>
            <Button variant="outline" size="lg">
              Learn More
            </Button>
          </div>
        </div>
      </div>
    </section>
  );
}