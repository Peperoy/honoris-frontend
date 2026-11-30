import type { Metadata } from "next";
import BoutiqueSection from "@/components/BoutiqueSection";
import ContactSection from "@/components/ContactSection";
import EspritSection from "@/components/EspritSection";
import HeroSection from "@/components/HeroSection";
import MarquesSection from "@/components/MarquesSection";
import ScrollProgress from "@/components/ScrollProgress";
import { BRAND_LABELS, BRAND_ORDER } from "@/lib/brands";
import { COMPANY, SITE_URL } from "@/lib/legal";

export const metadata: Metadata = {
  alternates: { canonical: "/" },
};

const localBusinessJsonLd = {
  "@context": "https://schema.org",
  "@type": "ClothingStore",
  name: COMPANY.tradeName,
  legalName: COMPANY.legalName,
  url: SITE_URL,
  image: `${SITE_URL}/about.jpg`,
  telephone: "+33327411672",
  email: COMPANY.email,
  address: {
    "@type": "PostalAddress",
    streetAddress: "44 Avenue d'Amsterdam",
    postalCode: "59300",
    addressLocality: "Valenciennes",
    addressCountry: "FR",
  },
  sameAs: [
    "https://www.instagram.com/honoriscosa.store/",
    "https://www.facebook.com/honoriscosastore/",
  ],
  geo: {
    "@type": "GeoCoordinates",
    latitude: 50.358313,
    longitude: 3.526291,
  },
  hasMap: "https://www.google.com/maps?cid=16120843740764781915",
  brand: BRAND_ORDER.map((slug) => ({
    "@type": "Brand",
    name: BRAND_LABELS[slug],
  })),
  openingHoursSpecification: [
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: "Monday",
      opens: "14:00",
      closes: "19:00",
    },
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
      opens: "09:30",
      closes: "12:30",
    },
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
      opens: "14:00",
      closes: "19:00",
    },
    {
      "@type": "OpeningHoursSpecification",
      dayOfWeek: "Sunday",
      opens: "00:00",
      closes: "00:00",
    },
  ],
};

export default function HomePage() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(localBusinessJsonLd),
        }}
      />
      <ScrollProgress />
      <HeroSection />
      <EspritSection />
      <BoutiqueSection />
      <MarquesSection />
      <ContactSection />
    </>
  );
}
