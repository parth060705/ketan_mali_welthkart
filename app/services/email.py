import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv


# Load env
load_dotenv()


EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


def send_contact_email(name: str, email: str, message: str):
    """
    Send contact form email using Gmail SMTP
    """

    subject = "New Consultation Inquiry"

    body = f"""
New Inquiry Received

Name: {name}
Email: {email}

Message:
{message}
"""

    try:
        msg = EmailMessage()

        msg["From"] = EMAIL_USER
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = subject

        # When you reply → goes to user
        msg["Reply-To"] = email

        msg.set_content(body)

        # Connect to Gmail
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)

        server.send_message(msg)
        server.quit()

        print("✅ Email Sent via Gmail")

        return {
            "status": "success"
        }

    except Exception as e:

        print("❌ Gmail Error:", e)

        return {
            "status": "error",
            "message": str(e)
        }
