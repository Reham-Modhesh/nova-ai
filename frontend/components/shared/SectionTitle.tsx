interface SectionTitleProps {
  title: string;
  subtitle?: string;
}

export default function SectionTitle({
  title,
  subtitle,
}: SectionTitleProps) {
  return (
    <div className="mb-12 text-center">
      <h2 className="text-5xl font-bold">{title}</h2>

      {subtitle && (
        <p className="mt-4 text-zinc-400">
          {subtitle}
        </p>
      )}
    </div>
  );
}