"use client";

import { useEffect } from "react";
import { useCookieConsentChoices } from "@/components/CookieConsentProvider";

function updateConsent(analytics: boolean) {
  const gtag = (window as Window & { gtag?: (...args: unknown[]) => void })
    .gtag;
  gtag?.("consent", "update", {
    analytics_storage: analytics ? "granted" : "denied",
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
  });
}

export default function GoogleConsentMode() {
  const { analytics } = useCookieConsentChoices();

  useEffect(() => {
    updateConsent(analytics);
  }, [analytics]);

  return null;
}
