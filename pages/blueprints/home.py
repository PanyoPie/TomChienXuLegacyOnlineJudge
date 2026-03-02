from os import path
from flask import Blueprint
from flask import abort
from flask_login import current_user
from sqlalchemy import desc

from models import FlatPage
from models import Announcement

from .. import TomChienXuOJ_render_template as render_template
from .. import database
from .. import markdown
from .. import global_OJ_judges
from settings import *

blueprint = Blueprint("home", __name__)

@blueprint.route("/")
def homepage():
  with database.session.no_autoflush:
    if current_user.is_authenticated and current_user.role.check("VIEW_PRIVATE_ANNOUNCEMENTS"): 
      announcements = Announcement.query.order_by(desc(Announcement.id)).all()
    else:
      announcements = Announcement.query.filter_by(visibility=True).order_by(desc(Announcement.id)).all()
    for announcement in announcements:
      announcement.announcement = markdown.convert(announcement.announcement)

    return render_template(
      "view/home/home.html",
      announcements=announcements
    )

@blueprint.route("/issues")
def issue_list():
  if not path.exists("issues.md"):
    abort(404, "No issues to be found.")

  with open("issues.md", "r", encoding="utf-8") as file:
    return render_template("view/issue/list.html", issues=markdown.convert(file.read()))

@blueprint.route("/flat/<string:custom_string_to_detect_with_regex>")
def flat_page_view(custom_string_to_detect_with_regex):
  with database.session.no_autoflush:
    page = FlatPage.query.filter_by(page_code=custom_string_to_detect_with_regex).first()

    if not page:
      abort(404, f"No flat pages with the code {custom_string_to_detect_with_regex} to be found.")

    page.content = markdown.convert(page.content)

    return render_template("view/flat_page/flat_page.html", page=page)

@blueprint.route("/about")
def about():
  return render_template("view/home/about.html")

@blueprint.route("/judges")
def judges():
  status = {
    judge: judge.language_statuses.copy() for judge in global_OJ_judges
  } if global_OJ_judges else {}

  languages = {}
  for judge_status in list(status.values()):
    for language_id, language_status in list(judge_status.items()):
      languages.update({language_id: language_status.get("display_name", "Not Found")})

  return render_template(
    "view/home/judges.html",
    status=status,
    languages=languages
  )