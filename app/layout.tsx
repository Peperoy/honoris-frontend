import type { Metadata, Viewport } from "next";
import { DM_Serif_Display, Jost } from "next/font/google";
import { MotionProvider } from "@/components/MotionProvider";
import { SITE_URL } from "@/lib/legal";
import "./globals.css";

const dmSerif = DM_Serif_Display({
  subsets: ["latin"],
  weight: ["400"],
  style: ["normal", "italic"],
  variable: "--font-headline",
  display: "swap",
});

const jost = Jost({
  subsets: ["latin"],
  weight: ["200", "300", "400", "500", "600", "700"],
  variable: "--font-body",
  display: "swap",
});

const googleSiteVerification =
  process.env.NEXT_PUBLIC_GOOGLE_SITE_VERIFICATION;

const description =
  "Honoris Cosa, boutique multimarques à Valenciennes. Vêtements, accessoires et marques de qualité, choisis avec attention, au 44 avenue d'Amsterdam.";

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  interactiveWidget: "resizes-content",
};

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: "HONORISCOSA. | Boutique de Luxe Valenciennes",
    template: "%s | HONORISCOSA.",
  },
  description,
  ...(googleSiteVerification
    ? { verification: { google: googleSiteVerification } }
    : {}),
  openGraph: {
    title: "HONORISCOSA. | Boutique de Luxe Valenciennes",
    description,
    url: SITE_URL,
    siteName: "Honoris Cosa",
    locale: "fr_FR",
    type: "website",
    images: [
      {
        url: "/about.jpg",
        width: 1440,
        height: 1800,
        alt: "Honoris Cosa, boutique à Valenciennes",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "HONORISCOSA. | Boutique de Luxe Valenciennes",
    description,
    images: ["/about.jpg"],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="fr"
      className={`${dmSerif.variable} ${jost.variable}`}
    >
      <body>
        <MotionProvider>{children}</MotionProvider>
      </body>
    </html>
  );
}
