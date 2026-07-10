import {
  Rocket,
  Brain,
  Database,
  ChartColumn,
  Cpu,
  Globe,
} from "lucide-react";

import { Card, CardContent } from "@/components/ui/card";

export default function AboutPage() {
  return (
    <div className="max-w-7xl mx-auto px-6 py-20">

      {/* Hero */}

      <section className="text-center mb-20">

        <Rocket className="mx-auto w-16 h-16 text-blue-500 mb-6" />

        <h1 className="text-5xl font-bold">
          About NOVA AI
        </h1>

        <p className="text-slate-400 mt-6 max-w-3xl mx-auto text-lg">
          NOVA AI is an intelligent mission analysis platform
          that leverages Artificial Intelligence to predict
          mission success, evaluate risks, and support
          decision-making for future space missions.
        </p>

      </section>

      <section className="mb-20">

  <h2 className="text-3xl font-bold mb-10">
    Why NOVA AI?
  </h2>

  <div className="grid md:grid-cols-2 gap-6">

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-6">

        <h3 className="text-xl font-semibold mb-3">
          AI-Powered Analysis
        </h3>

        <p className="text-slate-400">
          NOVA AI leverages machine learning algorithms to
          estimate mission success probability based on
          mission parameters.
        </p>

      </CardContent>
    </Card>

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-6">

        <h3 className="text-xl font-semibold mb-3">
          Risk Assessment
        </h3>

        <p className="text-slate-400">
          Evaluate potential mission risks before launch
          using intelligent AI predictions.
        </p>

      </CardContent>
    </Card>

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-6">

        <h3 className="text-xl font-semibold mb-3">
          Historical Insights
        </h3>

        <p className="text-slate-400">
          Store every analysis and review previous missions
          through an organized dashboard.
        </p>

      </CardContent>
    </Card>

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-6">

        <h3 className="text-xl font-semibold mb-3">
          Smart Decision Support
        </h3>

        <p className="text-slate-400">
          Generate recommendations to support mission planning
          and improve decision-making.
        </p>

      </CardContent>
    </Card>

  </div>

</section>

<section className="mb-20">

  <h2 className="text-3xl font-bold mb-10">
    Mission & Vision
  </h2>

  <div className="grid md:grid-cols-2 gap-6">

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-8">

        <h3 className="text-2xl font-semibold mb-4">
          Our Mission
        </h3>

        <p className="text-slate-400 leading-8">
          To empower mission planning through intelligent AI
          analysis that predicts mission success and evaluates
          potential risks before launch.
        </p>

      </CardContent>
    </Card>

    <Card className="bg-white/5 border-white/10">
      <CardContent className="p-8">

        <h3 className="text-2xl font-semibold mb-4">
          Our Vision
        </h3>

        <p className="text-slate-400 leading-8">
          To become a modern AI platform that supports
          aerospace innovation and intelligent mission
          decision-making.
        </p>

      </CardContent>
    </Card>

  </div>

</section>

<section className="mb-20">

  <h2 className="text-3xl font-bold mb-10">
    About the Developer
  </h2>

  <Card className="bg-white/5 border-white/10">

    <CardContent className="p-8">

      <h3 className="text-2xl font-semibold mb-4">
        Independent AI Project
      </h3>

      <p className="text-slate-400 leading-8">
        NOVA AI was independently designed and developed by Reham Modhesh as
        an Artificial Intelligence project combining machine
        learning with modern web technologies to assist in
        space mission analysis and decision support.
      </p>

    </CardContent>

  </Card>

</section>



      {/* Features */}

      <section className="mb-20">

        <h2 className="text-3xl font-bold mb-10">
          Features
        </h2>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6">

              <Rocket className="text-blue-500 mb-4" />

              <h3 className="font-bold mb-2">
                Mission Analysis
              </h3>

              <p className="text-slate-400">
                Analyze mission parameters instantly.
              </p>

            </CardContent>
          </Card>

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6">

              <Brain className="text-purple-500 mb-4" />

              <h3 className="font-bold mb-2">
                AI Prediction
              </h3>

              <p className="text-slate-400">
                Machine learning predicts mission success.
              </p>

            </CardContent>
          </Card>

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6">

              <ChartColumn className="text-green-500 mb-4" />

              <h3 className="font-bold mb-2">
                Dashboard
              </h3>

              <p className="text-slate-400">
                Interactive charts and statistics.
              </p>

            </CardContent>
          </Card>

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6">

              <Database className="text-orange-500 mb-4" />

              <h3 className="font-bold mb-2">
                Mission History
              </h3>

              <p className="text-slate-400">
                Store and review previous analyses.
              </p>

            </CardContent>
          </Card>

        </div>

      </section>

      {/* Technologies */}

      <section className="mb-20">

        <h2 className="text-3xl font-bold mb-10">
          Technologies Used
        </h2>

        <div className="grid md:grid-cols-3 gap-6">

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6 flex items-center gap-4">

              <Cpu className="text-blue-500" />

              <div>

                <h3 className="font-semibold">
                  AI & Backend
                </h3>

                <p className="text-slate-400">
                  Python • FastAPI • Scikit-learn
                </p>

              </div>

            </CardContent>
          </Card>

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6 flex items-center gap-4">

              <Globe className="text-cyan-500" />

              <div>

                <h3 className="font-semibold">
                  Frontend
                </h3>

                <p className="text-slate-400">
                  Next.js • Tailwind CSS
                </p>

              </div>

            </CardContent>
          </Card>

          <Card className="bg-white/5 border-white/10">
            <CardContent className="p-6 flex items-center gap-4">

              <Database className="text-green-500" />

              <div>

                <h3 className="font-semibold">
                  Database
                </h3>

                <p className="text-slate-400">
                  SQLite
                </p>

              </div>

            </CardContent>
          </Card>

        </div>

      </section>

      {/* Workflow */}

      <section>

        <h2 className="text-3xl font-bold mb-10">
          How NOVA AI Works
        </h2>

        <div className="grid md:grid-cols-4 gap-6">

          {[
            "Enter Mission",
            "AI Analysis",
            "Risk Prediction",
            "Mission Report",
          ].map((step, index) => (
            <Card
              key={index}
              className="bg-white/5 border-white/10"
            >
              <CardContent className="p-8 text-center">

                <div className="text-5xl font-bold text-blue-500 mb-4">
                  {index + 1}
                </div>

                <p>{step}</p>

              </CardContent>
            </Card>
          ))}

        </div>

      </section>




    </div>
  );
}