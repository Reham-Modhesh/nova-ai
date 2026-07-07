import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";

interface ResultCardProps {
  successProbability: number;
  riskScore: number;
  recommendation: string;
}

export default function ResultCard({
  successProbability,
  riskScore,
  recommendation,
}: ResultCardProps) {
  const percentage = Number(successProbability.toFixed(1));

  return (
    <Card className="mt-8 shadow-lg border-0">
      <CardHeader>
        <CardTitle className="text-2xl font-bold">
           Mission Analysis Result
        </CardTitle>
      </CardHeader>

      <CardContent className="space-y-6">
        {/* Success Probability */}
        <div>
          <div className="flex justify-between mb-2">
            <span className="font-medium">Success Probability</span>
            <span className="font-bold text-blue-600">
              {percentage}%
            </span>
          </div>

          <Progress value={percentage} />
        </div>

        {/* Risk */}
        <div className="rounded-lg border p-4">
          <h3 className="font-semibold mb-1">
             Risk Score
          </h3>

          <p className="text-xl font-bold">
            {riskScore.toFixed(2)}
          </p>
        </div>

        {/* Recommendation */}
        <div className="rounded-lg bg-green-50 border border-green-200 p-4">
          <h3 className="font-semibold mb-2">
             Recommendation
          </h3>

          <p>{recommendation}</p>
        </div>
      </CardContent>
    </Card>
  );
}