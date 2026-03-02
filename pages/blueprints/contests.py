from datetime import datetime, timedelta, timezone
from flask import Blueprint
from flask import abort
from flask_login import login_required
from sqlalchemy import desc

from models import Contest
from models import Contest_Problem

from .. import TomChienXuOJ_render_template as render_template
from .. import database
from .. import markdown
from settings import *

blueprint = Blueprint("contests", __name__)

@blueprint.route("/list", defaults={"page": 1})
@blueprint.route("/list/<int:page>")
def contest_list(page = 1):
  contests = database.paginate(database.select(Contest).order_by(desc(Contest.start_time)), per_page=MAX_NUMBER_OF_CONTESTS_PER_PAGE, page=page)
  return render_template("view/contest/list.html", contests=contests)

@blueprint.route("/<string:contest_code>")
@login_required
def contest_view(contest_code): 
  with database.session.no_autoflush as session:
    contest = Contest.query.filter_by(contest_code=contest_code).first()

    if not contest:
      abort(404, f"No contest whose code is {contest_code}.")

    contest_problem_set_data = {
      problem: session.query(Contest_Problem).filter_by(contest_id=contest.id, problem_id=problem.id).first() for problem in contest.problem_set
    }

    contest.description = markdown.convert(contest.description)

    return render_template(
      "view/contest/contest.html",
      contest=contest,
      contest_problem_set_data=contest_problem_set_data
    )

@blueprint.route("/<string:contest_code>/dev_start", methods=["POST"])
@login_required
def contest_dev_start(contest_code):
  contest = Contest.query.filter_by(contest_code=contest_code).first()

  if not contest:
    abort(404, f"No contest whose code is {contest_code}.")

  contest.start_time = datetime.now(timezone.utc) + timedelta(seconds=10)
  contest.end_time = datetime.now(timezone.utc) + timedelta(seconds=30)
  database.session.commit()

  return {"success": True}