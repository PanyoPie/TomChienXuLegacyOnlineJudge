import flask
import flask_login
import flask_socketio
import flask_sqlalchemy
import flask_restful
import flask_admin
import os
import dotenv
from settings import *

from .advanced_suppliers import TomChienXuOJ_render_template
from .advanced_suppliers import TomChienXuOJ_redirect
from .advanced_suppliers import default_keyword_arguments

dotenv.load_dotenv()

app = flask.Flask(__name__, subdomain_matching=True)

from .advanced_suppliers import TomChienXuAdminView
from .advanced_suppliers import TomChienXuAdminIndexView

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_FILENAME}.db"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024 * MAX_FILE_CONTENT_SIZE
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["SESSION_COOKIE_NAME"] = "TomChienXu_session"
app.config["SESSION_COOKIE_DOMAIN"] = ".tomchienxu.test"
app.config["SERVER_NAME"] = "tomchienxu.test"
app.config["RESTFUL_JSON"] = {
  "ensure_ascii": False
}

socketio = flask_socketio.SocketIO(app)
login_manager = flask_login.LoginManager(app)
database = flask_sqlalchemy.SQLAlchemy(app)
api = flask_restful.Api(app, prefix=f"/v{API_VERSION}")
admin = flask_admin.Admin(
  app,
  name="TomChienXuOJ",
  index_view=TomChienXuAdminIndexView(url="/"),
  url="/",
  endpoint="admin",
  subdomain="admin"
)

login_manager.login_view = "view.auth.login"

from tomchienxu_markdown.markdown import TomChienXuOJMarkdown
markdown = TomChienXuOJMarkdown()

from .socket_suppliers import *

global_OJ_judges = []
import models
from judges.judge import Judge
with app.app_context():
  database.create_all()
  models.first_time_initialization()
  models.every_time_initialization()

  judges = models.Judge.query.all()
  for judge in judges:
    new_judge = Judge(
      judge.name,
      judge.description,
      (USE_SOCKETIO_EVENT and judge.use_socketio_event_realtime),
      [language.language_id for language in judge.language],
      judge.authentication
    )
    global_OJ_judges.append(new_judge)

try:
  global_OJ_judge = global_OJ_judges[0]
except:
  global_OJ_judge = None

first_request = True
@app.before_request
def run_after_app_created():
  global first_request

  request_host = flask.request.host
  if request_host not in ALLOWED_HOST:
    return f"This is not a registered Base Domain!\nYou are accessing this website through: {request_host}"

  if not first_request:
    return

  if global_OJ_judges:
    for judge in global_OJ_judges:
      judge.start()

  first_request = False

from .blueprints.errors import ErrorPage
from . import pages

from .blueprints import admin
from . import api_pages

login_manager.login_message = None
@login_manager.user_loader
def load_user(user_id: int):
  return models.User.query.filter_by(id=user_id).first()