import random
import smtplib
from email.message import EmailMessage

# OTP Generate
otp = random.randint(100000, 999999)

# Sender Details
sender_email = "yourgmail@gmail.com"
app_password = "your_16_character_app_password"

# Receiver Email
receiver_email = input("Enter receiver email: ")

# Create Email
msg = EmailMessage()
msg["Subject"] = "OTP Verification"
msg["From"] = sender_email
msg["To"] = receiver_email

msg.set_content(f"""
Hello,

Your OTP is: {otp}

Do not share this OTP with anyone.

Regards
OTP Generator
""")

try:
    # Connect to Gmail SMTP Server
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)

    print(f"OTP Sent Successfully!")
    print(f"Generated OTP: {otp}")  # Testing ke liye

except Exception as e:
    print("Error:", e)