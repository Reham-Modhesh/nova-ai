"use client";

import {
  CalendarDays,
  DollarSign,
  MapPin,
  Rocket,
  Building2,
  LoaderCircle,
} from "lucide-react";

import {
  Card,
  CardContent,
} from "@/components/ui/card";

import { Button } from "@/components/ui/button";

import { Input } from "@/components/ui/input";


type Props = {
  organisation: string;

  rocketName: string;

  location: string;

  launchDate: string;

  price: string;

  loading: boolean;

  setOrganisation: (value: string) => void;

  setRocketName: (value: string) => void;

  setLocation: (value: string) => void;

  setLaunchDate: (value: string) => void;

  setPrice: (value: string) => void;

  onAnalyze: () => void;
};


export default function MissionForm({
  organisation,
  rocketName,
  location,
  launchDate,
  price,
  loading,
  setOrganisation,
  setRocketName,
  setLocation,
  setLaunchDate,
  setPrice,
  onAnalyze,
}: Props) {
  return (
    <Card className="overflow-hidden border-white/10 bg-white/[0.04] shadow-2xl backdrop-blur-xl">

      <CardContent className="p-7 md:p-9">

        <div className="grid gap-6 md:grid-cols-2">


          <div className="space-y-2">

            <label className="text-sm font-medium text-slate-300">
              Organisation
              <span className="ml-1 text-blue-400">*</span>
            </label>

            <div className="relative">

              <Building2 className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />

              <Input
                value={organisation}
                onChange={(event) =>
                  setOrganisation(event.target.value)
                }
                placeholder="e.g. SpaceX"
                className="h-12 pl-10"
              />

            </div>

          </div>


          <div className="space-y-2">

            <label className="text-sm font-medium text-slate-300">
              Rocket
              <span className="ml-1 text-blue-400">*</span>
            </label>

            <div className="relative">

              <Rocket className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />

              <Input
                value={rocketName}
                onChange={(event) =>
                  setRocketName(event.target.value)
                }
                placeholder="e.g. Falcon 9 Block 5"
                className="h-12 pl-10"
              />

            </div>

          </div>


          <div className="space-y-2 md:col-span-2">

            <label className="text-sm font-medium text-slate-300">
              Launch Location
              <span className="ml-1 text-blue-400">*</span>
            </label>

            <div className="relative">

              <MapPin className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />

              <Input
                value={location}
                onChange={(event) =>
                  setLocation(event.target.value)
                }
                placeholder="e.g. SLC-40, Cape Canaveral AFS, Florida, USA"
                className="h-12 pl-10"
              />

            </div>

          </div>


          <div className="space-y-2">

            <label className="text-sm font-medium text-slate-300">
              Launch Date
              <span className="ml-1 text-blue-400">*</span>
            </label>

            <div className="relative">

              <CalendarDays className="pointer-events-none absolute left-3 top-1/2 z-10 h-4 w-4 -translate-y-1/2 text-slate-500" />

              <Input
                type="date"
                value={launchDate}
                onChange={(event) =>
                  setLaunchDate(event.target.value)
                }
                className="h-12 pl-10"
              />

            </div>

          </div>


          <div className="space-y-2">

            <label className="text-sm font-medium text-slate-300">
              Launch Price
              <span className="ml-2 text-xs font-normal text-slate-500">
                Optional
              </span>
            </label>

            <div className="relative">

              <DollarSign className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-500" />

              <Input
                type="number"
                min="0"
                step="0.01"
                value={price}
                onChange={(event) =>
                  setPrice(event.target.value)
                }
                placeholder="e.g. 50"
                className="h-12 pl-10"
              />

            </div>

            <p className="text-xs text-slate-500">
              Launch price in millions of USD, if known.
            </p>

          </div>

        </div>


        <Button
          type="button"
          onClick={onAnalyze}
          disabled={loading}
          className="mt-8 h-12 w-full rounded-xl bg-gradient-to-r from-blue-600 to-cyan-500 text-base font-semibold text-white shadow-lg transition hover:opacity-90"
        >

          {loading ? (
            <>
              <LoaderCircle className="mr-2 h-5 w-5 animate-spin" />
              Analyzing Historical Patterns...
            </>
          ) : (
            <>
              <Rocket className="mr-2 h-5 w-5" />
              Analyze Launch Risk
            </>
          )}

        </Button>


        <p className="mt-4 text-center text-xs leading-5 text-slate-500">
          NOVA AI estimates launch risk from historical launch
          patterns. Results are decision-support insights and
          should not be interpreted as deterministic predictions.
        </p>

      </CardContent>

    </Card>
  );
}