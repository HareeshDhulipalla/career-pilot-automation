import smtplib
from email.mime.text import MIMEText

def send_email(job_title, job_link, to_email):
    msg = MIMEText(f"Applied to: {job_title}\nLink: {job_link}")
    msg["Subject"] = "✅ Job Applied!"
    msg["From"] = "haritechm07@gmail.com"
    msg["To"] = "haridhulipalla2002@gmail.com"

    # IMPORTANT: Replace the password below with your real 16-character app password
    app_password = "srxyaskqwauojuyj"  # Example: "abcdxyzpqrs12345"

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("haritechm07@gmail.com", app_password)
        server.send_message(msg)
        print(f"📧 Email sent to: {to_email}")
