MAX_FILE_CONTENT_SIZE = 100 # Megabytes
MAX_NUMBER_OF_SUBMISSIONS_PER_USER = 100
MAX_NUMBER_OF_SUBMISSIONS_PER_PAGE = 20
MAX_NUMBER_OF_CONTESTS_PER_PAGE = 10
MAX_NUMBER_OF_PROBLEMS_PER_PAGE = 25

ALLOWED_HOST = ["0.0.0.0", "127.0.0.1", "localhost", "192.168.1.103"]

DATABASE_FILENAME = "database"

PROBLEM_TESTCASE_ROOT_STORAGE = "problems"
JUDGE_SERVER_ROOT_STORAGE = "judges"
LANGUAGE_EXECUTOR_ROOT_STORAGE = "languages"

HTTP_SCHEME = "http"
DOMAIN = "0.0.0.0"
PORT = "80"
FULL_DOMAIN_WITH_SCHEME = "http://127.0.0.1"

# HTTP_SCHEME = "https"
# DOMAIN = "0.0.0.0"
# PORT = "443"
# FULL_DOMAIN_WITH_SCHEME = "https://127.0.0.1"

DEBUG_STATUS = True
USE_SSL_CONTEXT_ON_MAIN_SERVER = False
SSL_CONTEXT = ("server.pem", "server-key.pem")

USE_SOCKETIO_EVENT = True
SSL_VERIFY = False
SAFE_FIRST_START_AFTER_COMPILING = True

SEND_ACTIVATION_EMAIL = True
ACTIVATION_EMAIL_SENDER = "nhomnhom@tomchienxu.edu.eu.org"
SMTP_SENDING_SERVER = "smtp.larksuite.com"
SMTP_PORT = 465

MARKDOWN_SAFE_MODE = False

BYPASSED_DEFAULT_CMD_COMMANDS = ["type", "cat"]

SHOW_STANDARD_ERROR = True

VERDICT_COLORS = {"AC": "success", "WA": "danger", "TLE": "secondary", "RTE": "warning", "IR": "warning", "MLE": "warning", "OLE": "danger", "IE": "danger"}

import smtplib
import ssl
import flask
from email.message import EmailMessage
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

with flask.Flask(__name__).app_context():
  with smtplib.SMTP_SSL(SMTP_SENDING_SERVER, SMTP_PORT, context=ssl.create_default_context()) as server:
    server.login(ACTIVATION_EMAIL_SENDER, "7PDjUsGmaWaSKwwe")
    message = MIMEMultipart("alternative")
    message["From"] = ACTIVATION_EMAIL_SENDER
    message["To"] = "nguyenductuan11122006@gmail.com"
    message["Subject"] = "TomChienXu Online Judge - Activation Email"
    message.attach(MIMEText(flask.render_template("activation_email.html", activation_link=f"{FULL_DOMAIN_WITH_SCHEME}/activation/aaaa"), "html"))
    server.sendmail(ACTIVATION_EMAIL_SENDER, "nguyenductuan11122006@gmail.com", message.as_string())