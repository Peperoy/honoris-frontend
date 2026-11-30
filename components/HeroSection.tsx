"use client";

import { useEffect, useState, useRef } from "react";
import Image from "next/image";
import { motion, useScroll, useTransform } from "motion/react";

const EASE = [0.22, 1, 0.36, 1] as const;

export default function HeroSection() {
  const sectionRef = useRef<HTMLElement>(null);
  const videoRef = useRef<HTMLVideoElement>(null);
  const { scrollYProgress } = useScroll({
    target: sectionRef,
    offset: ["start start", "end start"],
  });

  const bgScale = useTransform(scrollYProgress, [0, 1], [1, 1.08]);
  const [enableParallax, setEnableParallax] = useState(false);

  useEffect(() => {
    const media = window.matchMedia("(hover: hover) and (pointer: fine)");
    const update = () => setEnableParallax(media.matches);
    update();
    media.addEventListener("change", update);
    return () => media.removeEventListener("change", update);
  }, []);

  // Safari exige muted côté DOM pour l'autoplay. En économie d'énergie,
  // iOS et macOS refusent quand même le lancement tout seul : le premier
  // tap ou clic compte comme un geste et débloque play().
  useEffect(() => {
    const video = videoRef.current;
    if (!video) return;

    video.defaultMuted = true;
    video.muted = true;
    video.playsInline = true;

    const play = () => {
      video.muted = true;
      return video.play().then(
        () => true,
        () => false,
      );
    };

    const unlock = () => {
      play().then((started) => {
        if (!started) return;
        window.removeEventListener("pointerdown", unlock, true);
        window.removeEventListener("keydown", unlock);
      });
    };

    window.addEventListener("pointerdown", unlock, true);
    window.addEventListener("keydown", unlock);

    if (video.readyState >= 2) play();
    else video.addEventListener("loadeddata", play, { once: true });

    return () => {
      video.removeEventListener("loadeddata", play);
      window.removeEventListener("pointerdown", unlock, true);
      window.removeEventListener("keydown", unlock);
    };
  }, []);

  return (
    <section
      ref={sectionRef}
      className="relative min-h-svh overflow-hidden bg-encre"
      aria-label="Accueil"
    >
      <h1 className="sr-only">
        Honoris Cosa, boutique de luxe à Valenciennes
      </h1>
      <motion.div
        className={`absolute inset-0 z-0${enableParallax ? " will-change-transform" : ""}`}
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 1.2, ease: EASE }}
        style={enableParallax ? { scale: bgScale } : undefined}
      >
        <Image
          src="/hero-poster.webp"
          alt=""
          fill
          priority
          unoptimized
          sizes="100vw"
          className="object-cover"
        />
        <video
          ref={videoRef}
          className="absolute inset-0 h-full w-full object-cover"
          autoPlay
          muted
          loop
          playsInline
          preload="metadata"
          poster="/hero-poster.webp"
        >
          <source src="/hero.MP4" type="video/mp4" />
        </video>
      </motion.div>
      <div
        className="pointer-events-none absolute inset-0 z-[1] bg-gradient-to-b from-encre/20 via-transparent to-encre/40"
        aria-hidden
      />
    </section>
  );
}
