import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
FROM_EMAIL = os.getenv("FROM_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


def send_contact_email(name: str, email: str, message: str):
    """
    Send contact form email via SendGrid
    """

    subject = "New Consultation Inquiry"

    body = f"""
New Inquiry Received

Name: {name}
Email: {email}

Message:
{message}
"""

    mail = Mail(
        from_email=FROM_EMAIL,
        to_emails=RECEIVER_EMAIL,
        subject=subject,
        plain_text_content=body
    )

    try:
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(mail)

        print("✅ Email Sent:", response.status_code)

        return {
            "status": "success",
            "code": response.status_code
        }

    except Exception as e:

        print("❌ Email Error:", e)

        return {
            "status": "error",
            "message": str(e)
        }
