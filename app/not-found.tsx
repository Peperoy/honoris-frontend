import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Page introuvable",
  description:
    "Cette page n'existe pas. Retournez à l'accueil de la boutique Honoris Cosa, à Valenciennes.",
  robots: { index: false, follow: true },
};

export default function NotFound() {
  return (
    <main className="flex flex-1 flex-col items-center justify-center px-5 py-24 text-center">
      <p className="text-[10px] font-medium uppercase tracking-[0.4em] text-or">
        Erreur 404
      </p>
      <h1 className="mt-4 font-[family-name:var(--font-headline)] text-4xl leading-tight text-encre md:text-6xl">
        Page introuvable
      </h1>
      <p className="mt-6 max-w-md text-base font-light leading-relaxed text-secondary">
        Cette adresse ne correspond à aucune page du site. La boutique vous
        attend au 44 avenue d&apos;Amsterdam, à Valenciennes.
      </p>
      <Link
        href="/"
        className="mt-10 inline-flex items-center rounded-full bg-encre px-7 py-3 text-[11px] font-medium uppercase tracking-[0.28em] text-lin transition-colors hover:bg-or hover:text-encre"
      >
        Retour à l&apos;accueil
      </Link>
    </main>
  );
}
