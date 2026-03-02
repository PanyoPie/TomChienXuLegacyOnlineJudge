from flask import request
from flask import Blueprint
from flask import jsonify
from flask import abort
from flask_login import current_user
from flask_login import login_required
from models import Submission
from threading import Thread
from sqlalchemy import desc
from .. import TomChienXuOJ_render_template as render_template
from .. import database
from .. import markdown
from .. import global_OJ_judge
from .. import app
from json import loads, dumps
from helpers import *
from settings import *

blueprint = Blueprint("submissions", __name__)

def get_submission_statistics():
  return {
    "total": Submission.query.count()
  }

@blueprint.route("/list", defaults={"page": 1})
@blueprint.route("/list/<int:page>")
def submission_list(page = 1):
  request_args = request.args
  problem_ids = request_args.getlist("pid")
  user_ids = request_args.getlist("uid")
  
  pagination = database.select(Submission).order_by(desc(Submission.time))

  if problem_ids:
    pagination = pagination.filter(Submission.problem_id.in_(problem_ids))

  if user_ids:
    pagination = pagination.filter(Submission.author_id.in_(user_ids))

  submissions = database.paginate(pagination, per_page=MAX_NUMBER_OF_SUBMISSIONS_PER_PAGE, page=page)
  return render_template("view/submission/list.html", submissions=submissions, endpoint="view.submissions.submission_list", submission_statistics=get_submission_statistics())

@blueprint.route("/mine", defaults={"page": 1})
@blueprint.route("/mine/<int:page>")
@login_required
def my_submission_list(page = 1):
  submissions = database.paginate(database.select(Submission).where(Submission.author == current_user).order_by(desc(Submission.time)), per_page=MAX_NUMBER_OF_SUBMISSIONS_PER_PAGE, page=page)
  return render_template("view/submission/list.html", submissions=submissions, endpoint="view.submissions.my_submission_list", submission_statistics=get_submission_statistics())

@blueprint.route("/<submission_id>/rejudge", methods=["POST"])
def submission_rejudge(submission_id):
  try:
    submission_id = int(submission_id)
  except:
    return jsonify({"status": "error", "error_log": "An unexpected error has occurred!"}), 404

  if not current_user.is_authenticated or not current_user.role.check("ADMIN"):
    return jsonify({"status": "error", "error_log": "You don't have permissions to access and execute this action!"}), 403

  submission = Submission.query.filter_by(id=submission_id).first()
  if not submission:
    return jsonify({"status": "error", "error_log": f"No submission whose ID is {submission_id}."}), 404

  judge_process_authentication = global_OJ_judge.initialize_judging_process(
    submission.problem.problem_code,
    "OI",
    submission.programming_language.language_id,
    submission.code
  )

  submission.submission_authentication = judge_process_authentication
  submission.result = dumps([])
  submission.judging = 1
  database.session.commit()
  
  def finish_judging_process(id):
    with app.app_context():
      submission = Submission.query.filter_by(id=id).first()
      result = global_OJ_judge.execute_all_judging_process(judge_process_authentication, submission.problem.time_limit)
      submission.result = dumps(result, ensure_ascii=True)
      submission.judging = 0
      database.session.commit()

  Thread(target=finish_judging_process, args=[submission_id]).start()
  return jsonify({"status": "success"}), 200

@blueprint.route("/<int:submission_id>")
@login_required
def submission_view(submission_id):
  with database.session.no_autoflush:
    submission = Submission.query.filter_by(id=submission_id).first()

    if not submission:
      abort(404, f"No submission whose ID is {submission_id}.")

    submission.result = loads(submission.result)

    # TomChienXu Note: Submission's markdown_code property is obsolete and no longer in use.
    # Anyway, it'll stay here for backward compatibility.
    submission.markdown_code = markdown.convert(
f"""```{submission.programming_language.file_extension}
{submission.code}
```"""
    )

    return render_template(
      "view/submission/submission.html",
      submission=submission
    )

@blueprint.route("/<int:submission_id>/raw")
@login_required
def submission_raw(submission_id):
  with database.session.no_autoflush:
    submission = Submission.query.filter_by(id=submission_id).first()

    if not submission:
      abort(404, f"No submission whose ID is {submission_id}.")

    # This works btw
    return submission.code, 200, {"Content-Type": "text/plain"}