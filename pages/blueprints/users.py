from flask import Blueprint
from models import User
from .. import TomChienXuOJ_render_template as render_template
from .. import database
from settings import *

blueprint = Blueprint("users", __name__)

@blueprint.route("/list", defaults={"page": 1})
@blueprint.route("/list/<int:page>")
def user_list(page = 1):
  users = database.paginate(database.select(User), page=page)
  return render_template("view/user/list.html", users=users)

@blueprint.route("/<string:username>")
def user_profile_view(username):
  return render_template(f"view/user/profile.html")