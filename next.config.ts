import type { NextConfig } from "next";

/** Anciennes pages marques (WordPress) à renvoyer vers la section Marques. */
const LEGACY_BRAND_SLUGS = [
  "5-octobre",
  "bella-dahl",
  "faliero-sarti",
  "forte-forte",
  "ibeliv",
  "jerome-dreyfuss",
  "masons",
  "montagut",
  "philippe-model",
  "roberto-collina",
  "rrd",
  "seven",
  "vanessa-bruno",
  "blonde-n8",
  "barbara-bui",
  "la-bruket",
  "majestic-filatures",
  "rails",
  "siyu",
  "talking-walls",
  "talking-wall",
  "ugg",
  "yves-salomon",
] as const;

// Next 16 : `permanent: true` répond 308. `statusCode: 301` est un vrai 301.
function redirect301(source: string, destination: string) {
  return {
    source,
    destination,
    statusCode: 301 as const,
  };
}

const nextConfig: NextConfig = {
  allowedDevOrigins: ["192.168.1.186"],
  images: {
    qualities: [75, 90],
    remotePatterns: [
      {
        protocol: "https",
        hostname: "lh3.googleusercontent.com",
        pathname: "/**",
      },
      {
        protocol: "https",
        hostname: "images.unsplash.com",
        pathname: "/**",
      },
    ],
  },
  async redirects() {
    return [
      redirect301("/contact", "/#contact"),
      redirect301("/nous-contacter", "/#contact"),
      redirect301("/adresse.html", "/#contact"),
      redirect301("/la-boutique", "/#boutique"),
      redirect301("/boutique.html", "/#boutique"),
      redirect301("/nos-marques", "/#marques"),
      redirect301("/marques.html", "/#marques"),
      redirect301("/maintenance-page", "/"),
      redirect301("/sample-page", "/"),
      redirect301("/connexion", "/"),
      redirect301("/author/honoriscosa", "/"),
      redirect301("/author/honoriscosa/page/:page", "/"),
      redirect301("/category/uncategorized", "/"),
      redirect301("/category/uncategorized/page/:page", "/"),
      redirect301("/portfolio/:slug", "/"),
      ...LEGACY_BRAND_SLUGS.map((slug) => redirect301(`/${slug}`, "/#marques")),
    ];
  },
};

export default nextConfig;
