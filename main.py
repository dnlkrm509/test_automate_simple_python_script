from dotenv import  load_dotenv
load_dotenv()

import os
import smtplib
from email.message import EmailMessage
from random import choice
import html

my_email = os.getenv("EMAIL_USERNAME")
my_password = os.getenv("EMAIL_PASS")

print("Email loaded:", bool(my_email))
print("Password loaded:", bool(my_password))

with open("quotes.txt", "r", encoding="utf-8") as quotes:
    # HTML Unescape the text
    quote = choice(html.unescape(quotes.readlines()))

quote_array = quote.split('”– ')
text = quote_array[0][1:]
author = quote_array[1].strip()

msg = EmailMessage()
msg["Subject"] = "Today's motivation!"
msg["From"] = my_email
msg["To"] = my_email

msg.set_content(f"{text}\n\n{author}", charset="utf-8")
with smtplib.SMTP("smtp.gmail.com", 587) as connection:
    connection.starttls()
    connection.login(my_email, my_password)
    connection.send_message(msg)


print("Email sent successfully!")