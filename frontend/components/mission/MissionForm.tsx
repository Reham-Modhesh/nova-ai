"use client";

import { Rocket, Loader2 } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

type Props = {
  missionName: string;
  destination: string;
  duration: string;
  

  setMissionName: (v: string) => void;
  setDestination: (v: string) => void;
  setDuration: (v: string) => void;

  onAnalyze: () => void;
  loading: boolean;
};

export default function MissionForm({
  missionName,
  destination,
  duration,
  loading,
  setMissionName,
  setDestination,
  setDuration,
  onAnalyze,
}: Props) {
  return (
    <Card className="max-w-2xl mx-auto shadow-2xl border-white/10 bg-white/5 backdrop-blur-xl">

      <CardHeader>

        <CardTitle className="flex items-center gap-3 text-3xl">

          <Rocket className="text-blue-500" />

          Analyze Mission

        </CardTitle>

      </CardHeader>

      <CardContent className="space-y-6">

        <div className="space-y-2">

          <label className="text-sm text-slate-400">
            Mission Name
          </label>

          <Input
            placeholder="Mars Explorer"
            value={missionName}
            onChange={(e) => setMissionName(e.target.value)}
          />

        </div>

        <div className="space-y-2">

          <label className="text-sm text-slate-400">
            Destination
          </label>

          <Input
            placeholder="Mars"
            value={destination}
            onChange={(e) => setDestination(e.target.value)}
          />

        </div>

        <div className="space-y-2">

          <label className="text-sm text-slate-400">
            Duration (days)
          </label>

          <Input
            type="number"
            placeholder="365"
            value={duration}
            onChange={(e) => setDuration(e.target.value)}
          />

        </div>

        <Button
  size="lg"
  className="w-full"
  onClick={onAnalyze}
  disabled={loading}
>
  {loading ? (
    <>
      <Loader2 className="mr-2 h-4 w-4 animate-spin" />
      Analyzing Mission...
    </>
  ) : (
    <>
      <Rocket className="mr-2 h-4 w-4" />
      Analyze Mission
    </>
  )}
</Button>

      </CardContent>

    </Card>
  );
}