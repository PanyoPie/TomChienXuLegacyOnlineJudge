from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import ssl

from flask import render_template

FULL_DOMAIN_WITH_SCHEME = "http://127.0.0.1"

EMAIL_PASSWORD = "M1d9szre1OcZ8L50"
EMAIL = "togaxo3718@blaxion.com"

SEND_ACTIVATION_EMAIL = True
ACTIVATION_EMAIL_SENDER = "oj@tunaa.io.vn"
SMTP_SENDING_SERVER = "smtp.larksuite.com"
SMTP_PORT = 465

import flask
app = flask.Flask(__name__)

with app.app_context():
  with smtplib.SMTP_SSL(SMTP_SENDING_SERVER, SMTP_PORT, context=ssl.create_default_context()) as server:
    server.login(ACTIVATION_EMAIL_SENDER, EMAIL_PASSWORD)
    message = MIMEMultipart("alternative")
    message["From"] = ACTIVATION_EMAIL_SENDER
    message["To"] = EMAIL
    message["Subject"] = "TomChienXu Online Judge - Activation Email"
    message.attach(
      MIMEText(
        render_template(
          "activation_email.html",
          activation_link=f"{FULL_DOMAIN_WITH_SCHEME}/activation/123/23232"
        ),
        "html"
      )
    )
  #       # server.send_message(message)
    server.sendmail(ACTIVATION_EMAIL_SENDER, EMAIL, message.as_string())