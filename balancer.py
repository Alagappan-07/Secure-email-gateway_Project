#!/usr/bin/env python3
import smtplib
from email.message import EmailMessage

SEG_SERVERS = [("127.0.0.1", 1026), ("127.0.0.1", 1027)]
counter = 0

def send_email(mailfrom, rcpttos, content):
    global counter
    # Round-robin selection
    host, port = SEG_SERVERS[counter % len(SEG_SERVERS)]
    counter += 1

    msg = EmailMessage()
    msg.set_content(content)
    msg["From"] = mailfrom
    msg["To"] = ", ".join(rcpttos)
    msg["Subject"] = "Load Balanced Mail"

    try:
        with smtplib.SMTP(host, port) as server:
            server.send_message(msg)
        print(f"Email sent from {mailfrom} to {rcpttos} via {host}:{port}")
    except Exception as e:
        print(f"Error sending email: {e}")

# -----------------------------
# Simple test sending emails
# -----------------------------
if __name__ == "__main__":
    print("Load balancer ready. Sending test emails...")

    # Example usage
    emails = [
        ("alice@test.com", ["bob@test.com"], "Hello Bob!"),
        ("charlie@test.com", ["dave@test.com"], "Hello Dave!"),
        ("eve@bad.com", ["frank@test.com"], "This should be blocked!")
    ]

    for mailfrom, rcpttos, content in emails:
        send_email(mailfrom, rcpttos, content)
