"""
send_email_smtp.py

Sends a plain text email using an SMTP server (e.g., Gmail, Outlook, custom).
"""

import smtplib
from email.message import EmailMessage


def send_email(
    smtp_server: str,
    smtp_port: int,
    sender_email: str,
    sender_password: str,
    recipient_email: str,
    subject: str,
    body: str
) -> None:
    """
    Sends an email via SMTP.

    Args:
        smtp_server (str): SMTP server address.
        smtp_port (int): SMTP server port.
        sender_email (str): Sender's email address.
        sender_password (str): Sender's email password or app password.
        recipient_email (str): Recipient's email address.
        subject (str): Email subject line.
        body (str): Plain text email body.
    """
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
            print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")


if __name__ == "__main__":
    # ⚠️ Replace these with valid credentials and addresses
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 465
    SENDER_EMAIL = "your_email@gmail.com"
    SENDER_PASSWORD = "your_app_password"
    RECIPIENT_EMAIL = "recipient@example.com"

    SUBJECT = "Test Email from Python"
    BODY = "This is a test email sent using Python's smtplib."

    send_email(
        SMTP_SERVER,
        SMTP_PORT,
        SENDER_EMAIL,
        SENDER_PASSWORD,
        RECIPIENT_EMAIL,
        SUBJECT,
        BODY
    )
