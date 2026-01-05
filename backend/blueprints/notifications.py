import os
import smtplib
from email.message import EmailMessage
from typing import Optional
from flask import Blueprint, jsonify, request

try:
    from twilio.rest import Client as TwilioClient
except Exception:  # pragma: no cover - optional dep
    TwilioClient = None  # type: ignore


notifications_bp = Blueprint("notifications", __name__)


def send_email_smtp(to_email: str, subject: str, body: str) -> Optional[str]:
    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("EMAIL_FROM", user)

    if not all([host, user, password, sender]):
        return "Email not configured; ran in dry-run mode."

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = to_email
    msg.set_content(body)

    with smtplib.SMTP(host, port) as server:
        server.starttls()
        server.login(user, password)
        server.send_message(msg)
    return None


def send_whatsapp(number: str, message: str) -> Optional[str]:
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_whatsapp = os.getenv("TWILIO_FROM_WHATSAPP")  # e.g., whatsapp:+14155238886

    if not (account_sid and auth_token and from_whatsapp and TwilioClient):
        return "WhatsApp not configured; ran in dry-run mode."

    client = TwilioClient(account_sid, auth_token)
    client.messages.create(
        from_=from_whatsapp,
        body=message,
        to=f"whatsapp:{number}" if not number.startswith("whatsapp:") else number,
    )
    return None


@notifications_bp.post("/email")
def notify_email() -> tuple:
    payload = request.get_json(silent=True) or {}
    to_email = payload.get("to")
    subject = payload.get("subject", "ComplyPilot Notification")
    body = payload.get("body", "Hello from ComplyPilot.")
    if not to_email:
        return jsonify({"error": "Missing 'to' email"}), 400
    err = send_email_smtp(to_email, subject, body)
    return jsonify({"status": "sent" if err is None else "dry_run", "detail": err or "ok"})


@notifications_bp.post("/whatsapp")
def notify_whatsapp() -> tuple:
    payload = request.get_json(silent=True) or {}
    to_number = payload.get("to")  # E.164 without prefix or with whatsapp:
    message = payload.get("message", "Hello from ComplyPilot.")
    if not to_number:
        return jsonify({"error": "Missing 'to' number"}), 400
    err = send_whatsapp(to_number, message)
    return jsonify({"status": "sent" if err is None else "dry_run", "detail": err or "ok"})



