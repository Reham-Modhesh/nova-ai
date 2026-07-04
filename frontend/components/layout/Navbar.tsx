import { Button } from "@/components/ui/button";

export default function Navbar() {
  return (
    <nav className="fixed top-0 left-0 w-full border-b border-white/10 bg-black/70 backdrop-blur-md z-50">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-6">
        <h1 className="text-xl font-bold tracking-wider">
          NOVA AI
        </h1>

        <Button>Get Started</Button>
      </div>
    </nav>
  );
}