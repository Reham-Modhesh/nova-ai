import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";

import Container from "@/components/shared/Container";
import SectionTitle from "@/components/shared/SectionTitle";

const features = [
  {
    title: "Mission Planning",
    description: "Plan and simulate space missions with AI assistance.",
  },
  {
    title: "Risk Prediction",
    description: "Analyze mission risks using machine learning models.",
  },
  {
    title: "Data Visualization",
    description: "Transform complex space data into interactive charts.",
  },
];

export default function Features() {
  return (
    <section className="py-24 bg-black text-white">
      <Container>
        <SectionTitle
          title="Platform Features"
          subtitle="Powerful AI tools for space mission analysis."
        />

        <div className="grid gap-6 md:grid-cols-3">
          {features.map((feature) => (
            <Card
              key={feature.title}
              className="bg-zinc-900 border-zinc-800"
            >
              <CardHeader>
                <CardTitle>{feature.title}</CardTitle>
              </CardHeader>

              <CardContent>
                <p className="text-zinc-400">
                  {feature.description}
                </p>
              </CardContent>
            </Card>
          ))}
        </div>
      </Container>
    </section>
  );
}