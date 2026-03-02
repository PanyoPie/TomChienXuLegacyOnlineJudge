from __future__ import annotations

from . import app, TomChienXuOJ_render_template
from flask import Blueprint

from helpers import *

from .blueprints import home
from .blueprints import auth
from .blueprints import problems
from .blueprints import problems_using_id
from .blueprints import submissions
from .blueprints import users
from .blueprints import contests
from .blueprints import tournaments
from .blueprints import url

main_blueprint = Blueprint("view", __name__)

main_blueprint.register_blueprint(home.blueprint)
main_blueprint.register_blueprint(auth.blueprint, url_prefix="/auth")
main_blueprint.register_blueprint(problems.blueprint, url_prefix="/p")
main_blueprint.register_blueprint(problems_using_id.blueprint, url_prefix="/pid")
main_blueprint.register_blueprint(submissions.blueprint, url_prefix="/s")
main_blueprint.register_blueprint(users.blueprint, url_prefix="/u")
main_blueprint.register_blueprint(contests.blueprint, url_prefix="/c")
main_blueprint.register_blueprint(tournaments.blueprint, url_prefix="/t")
main_blueprint.register_blueprint(url.blueprint, url_prefix="/url")

app.register_blueprint(main_blueprint, url_prefix="/")

from .blueprints import utility
from .blueprints import testcase_management

# app.register_blueprint(utility.blueprint, url_prefix="/utility")
app.register_blueprint(utility.blueprint, subdomain="utility")
# app.register_blueprint(testcase_management.blueprint, url_prefix="/testcase")
app.register_blueprint(testcase_management.blueprint, subdomain="case")

from .blueprints import url_subdomain

#   TomChienXu Note: Well actually, if you're using a subdomain for the main site, it
# will actually break everything due to the "matching_subdomain" property of "app",
# in case you did not setup the subdomain for the "main_blueprint" properly.
#   So the solution here is to separate this "url_subdomain" from "main_blueprint",
# and integrate it into "app". You can change "main_blueprint"'s subdomain to your 
# own use and still keep the "url" subdomain.
#   Of course, you can use something like "url.oj.your.domain"; however, the second-level
# subdomain is not free-ly supported by Cloudflare. Consider using our method if you're stuck!

# main_blueprint.register_blueprint(url_subdomain.blueprint, subdomain="url")
# app.register_blueprint(url_subdomain.blueprint, subdomain="url")
app.register_blueprint(url_subdomain.blueprint)

@app.route("/restart", methods=["GET", "POST"])
def restart_server():
  # os.kill(os.getpid(), signal.SIGINT)
  # return "Server is restarting..."
  import subprocess
  subprocess.run("shutdown -r 0", shell=True, check=True)
  return "Restarting"

@app.route("/test")
def test_playground():
  return TomChienXuOJ_render_template("view/test.html")