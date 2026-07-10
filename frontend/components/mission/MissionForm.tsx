"use client";

import {
  Card,
  CardContent,
} from "@/components/ui/card";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

type Props = {
  missionName: string;

  agency: string | null;

  destination: string;

  missionCategory: string | null;

  crewType: string | null;

  duration: string;

  setMissionName: (v: string) => void;

  setAgency: (v: string | null) => void;

  setDestination: (v: string) => void;

  setMissionCategory: (v: string | null) => void;

  setCrewType: (v: string | null) => void;

  setDuration: (v: string) => void;

  onAnalyze: () => void;

  loading: boolean;
};

export default function MissionForm({
  missionName,
  agency,
  destination,
  missionCategory,
  crewType,
  duration,
  loading,
  setMissionName,
  setAgency,
  setDestination,
  setMissionCategory,
  setCrewType,
  setDuration,
  onAnalyze,
}: Props) {
  return (
    <Card className="bg-white/5 border-white/10 backdrop-blur-xl shadow-xl">
      <CardContent className="p-8 space-y-5">

        <Input
          placeholder="Mission Name"
          value={missionName}
          onChange={(e) => setMissionName(e.target.value)}
        />

        <Select value={agency} onValueChange={setAgency}>
          <SelectTrigger>
            <SelectValue placeholder="Select Agency" />
          </SelectTrigger>

          <SelectContent>
            <SelectItem value="NASA">NASA</SelectItem>
            <SelectItem value="ESA">ESA</SelectItem>
            <SelectItem value="SpaceX">SpaceX</SelectItem>
            <SelectItem value="Roscosmos">Roscosmos</SelectItem>
            <SelectItem value="ISRO">ISRO</SelectItem>
            <SelectItem value="CNSA">CNSA</SelectItem>
          </SelectContent>
        </Select>

        <Input
          placeholder="Destination"
          value={destination}
          onChange={(e) => setDestination(e.target.value)}
        />

        <Select
          value={missionCategory}
          onValueChange={setMissionCategory}
        >
          <SelectTrigger>
            <SelectValue placeholder="Mission Category" />
          </SelectTrigger>

          <SelectContent>
            <SelectItem value="Exploration">
              Exploration
            </SelectItem>

            <SelectItem value="Communication">
              Communication
            </SelectItem>

            <SelectItem value="Research">
              Research
            </SelectItem>

            <SelectItem value="Navigation">
              Navigation
            </SelectItem>

            <SelectItem value="Military">
              Military
            </SelectItem>
          </SelectContent>
        </Select>

        <Select
          value={crewType}
          onValueChange={setCrewType}
        >
          <SelectTrigger>
            <SelectValue placeholder="Crew Type" />
          </SelectTrigger>

          <SelectContent>
            <SelectItem value="Human">
              Human
            </SelectItem>

            <SelectItem value="Robotic">
              Robotic
            </SelectItem>

            <SelectItem value="Uncrewed">
              Uncrewed
            </SelectItem>
          </SelectContent>
        </Select>

        <Input
          type="number"
          placeholder="Duration"
          value={duration}
          onChange={(e) => setDuration(e.target.value)}
        />

        <Button
          onClick={onAnalyze}
          disabled={loading}
          className="w-full h-12 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-500"
        >
          {loading ? "Analyzing..." : "Analyze Mission"}
        </Button>

      </CardContent>
    </Card>
  );
}