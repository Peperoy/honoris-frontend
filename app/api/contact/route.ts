import { createHash } from "crypto";
import { NextResponse } from "next/server";
import { Resend } from "resend";
import { COMPANY } from "@/lib/legal";

type ContactBody = {
  fullname?: string;
  email?: string;
  subject?: string;
  message?: string;
};

function escapeHtml(value: string): string {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export async function POST(request: Request) {
  const apiKey = process.env.RESEND_API_KEY?.trim();

  if (!apiKey) {
    return NextResponse.json(
      { result: false, error: "Envoi indisponible pour le moment." },
      { status: 500 },
    );
  }

  let body: ContactBody;

  try {
    body = await request.json();
  } catch {
    return NextResponse.json(
      { result: false, error: "Requête invalide." },
      { status: 400 },
    );
  }

  const fullname = body.fullname?.trim() ?? "";
  const email = body.email?.trim() ?? "";
  const subject = body.subject?.trim() || "Message depuis le site";
  const message = body.message?.trim() ?? "";

  if (!fullname || !email || !message) {
    return NextResponse.json(
      { result: false, error: "Nom, email et message sont obligatoires." },
      { status: 400 },
    );
  }

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return NextResponse.json(
      { result: false, error: "Adresse e-mail invalide." },
      { status: 400 },
    );
  }

  if (fullname.length > 120 || subject.length > 160 || message.length > 4000) {
    return NextResponse.json(
      { result: false, error: "Message trop long." },
      { status: 400 },
    );
  }

  const to = process.env.CONTACT_EMAIL_TO?.trim() || COMPANY.email;
  const from =
    process.env.CONTACT_EMAIL_FROM?.trim() ||
    "Honoris Cosa <onboarding@resend.dev>";

  const idempotencyKey = `contact/${createHash("sha256")
    .update(`${email}|${subject}|${message}`)
    .digest("hex")
    .slice(0, 40)}`;

  const resend = new Resend(apiKey);
  const { error } = await resend.emails.send(
    {
      from,
      to: [to],
      replyTo: email,
      subject: `[Honoris Cosa] ${subject}`,
      html: `<p><strong>${escapeHtml(fullname)}</strong> — ${escapeHtml(email)}</p><p>${escapeHtml(message).replaceAll("\n", "<br />")}</p>`,
    },
    { idempotencyKey },
  );

  if (error) {
    console.error("Resend:", error.message);
    return NextResponse.json(
      {
        result: false,
        error: "L'envoi a échoué. Réessayez ou appelez la boutique.",
      },
      { status: 502 },
    );
  }

  return NextResponse.json({ result: true });
}
