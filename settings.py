MAX_FILE_CONTENT_SIZE = 100 # Megabytes
MAX_NUMBER_OF_SUBMISSIONS_PER_USER = 10
MAX_NUMBER_OF_SUBMISSIONS_PER_PAGE = 20
MAX_NUMBER_OF_CONTESTS_PER_PAGE = 10
MAX_NUMBER_OF_PROBLEMS_PER_PAGE = 25

# RUN_MODE: DEV or DEPLOY
RUN_MODE = "DEV"
RUN_MODE = RUN_MODE.lower()
QUIET_DEPLOY = False
ALLOWED_HOST = [
  "0.0.0.0",
  "127.0.0.1",
  "192.168.1.200",
  "localhost",
  "url.localhost",
  "api.localhost",
  "admin.localhost",
  "case.localhost",
  "utility.localhost",
  "192.168.1.103",
  "tomchienxu.eu.org",
  "tomchienxu.edu.eu.org",
  "tomchienxu.edu.vn",
  "tomchienxu.io.vn",
  "tunaa.io.vn",
  "cheeseytunaa.io.vn",
  "tunaa",
  "tomchienxu.test",
  "url.tomchienxu.test",
  "api.tomchienxu.test",
  "admin.tomchienxu.test",
  "case.tomchienxu.test",
  "utility.tomchienxu.test"
]

ENABLE_API = True
API_VERSION = 1

DATABASE_FILENAME = "database"

PROBLEM_TESTCASE_ROOT_STORAGE = "problems"
JUDGE_SERVER_ROOT_STORAGE = "judges"
LANGUAGE_EXECUTOR_ROOT_STORAGE = "languages"

if RUN_MODE == "dev":
  HTTP_SCHEME = "http"
  DOMAIN = "0.0.0.0"
  PORT = "80"
  FULL_DOMAIN_WITH_SCHEME = "http://127.0.0.1"
elif RUN_MODE == "deploy":
  HTTP_SCHEME = "https"
  DOMAIN = "0.0.0.0"
  PORT = "443"
  FULL_DOMAIN_WITH_SCHEME = "https://127.0.0.1"

DEBUG_STATUS = True
USE_SSL_CONTEXT_ON_MAIN_SERVER = False
SSL_CONTEXT = ("server.pem", "server-key.pem")

USE_SOCKETIO_EVENT = True
SSL_VERIFY = False

SAFE_FIRST_START_AFTER_COMPILING = True

SEND_ACTIVATION_EMAIL = False
ACTIVATION_EMAIL_SENDER = None
SMTP_SENDING_SERVER = None
SMTP_PORT = None

MARKDOWN_SAFE_MODE = False

BYPASSED_DEFAULT_CMD_COMMANDS = ["type", "cat"]

SHOW_STANDARD_ERROR = True

VERDICT_COLORS = {
  "AC": "success",
  "WA": "danger",
  "TLE": "secondary",
  "RTE": "warning",
  "IR": "warning",
  "MLE": "warning",
  "OLE": "danger",
  "IE": "danger"
}
