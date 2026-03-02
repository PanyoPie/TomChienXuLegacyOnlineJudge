from flask import Blueprint
from flask import url_for
from .. import TomChienXuOJ_render_template as render_template
from .. import TomChienXuOJ_redirect as redirect
from settings import *

blueprint = Blueprint("tournaments", __name__)

@blueprint.route("/list")
def tournament_list():
  return redirect(url_for("view.tournaments.tournament_view", year=2023))

@blueprint.route("/<int:year>")
def tournament_view(year = 2023):
  return render_template(f"view/tournament/{year}.html")