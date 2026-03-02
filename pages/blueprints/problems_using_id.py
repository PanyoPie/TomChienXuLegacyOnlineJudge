from flask import Blueprint
from flask import url_for
from flask import abort

from models import Problem

from .. import database
from .. import TomChienXuOJ_redirect as redirect
from helpers import *
from settings import *

blueprint = Blueprint("problems_using_id", __name__)

@blueprint.route("/<int:problem_id>")
def problem_id_view(problem_id):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(id=problem_id).first()
    
    if not problem:
      abort(404, f"No problems have the ID_<b>{problem_id}</b>.")

    return redirect(url_for("view.problems.problem_view", problem_code=problem.problem_code))

@blueprint.route("/<int:problem_id>/raw")
def problem_id_raw(problem_id):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(id=problem_id).first()
    
    if not problem:
      abort(404, f"No problems have the ID_<b>{problem_id}</b>.")

    return redirect(url_for("view.problems.problem_raw", problem_code=problem.problem_code))

@blueprint.route("/<int:problem_id>/testcase/download", defaults={"section": "all"})
@blueprint.route("/<int:problem_id>/testcase/download/<string:section>")
def problem_id_testcases_management_download(problem_id, section):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(id=problem_id).first()
    
    if not problem:
      abort(404, f"No problems have the ID_<b>{problem_id}</b>.")

    return redirect(url_for("view.problems.problem_testcases_management_download", problem_code=problem.problem_code, section=section))

@blueprint.route("/<int:problem_id>/testcase")
def problem_id_testcase_management(problem_id):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(id=problem_id).first()
    
    if not problem:
      abort(404, f"No problems have the ID_<b>{problem_id}</b>.")

    return redirect(url_for("view.problems.problem_testcase_management", problem_code=problem.problem_code))

@blueprint.route("/<int:problem_id>/submit")
def problem_id_problem_submit(problem_id):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(id=problem_id).first()
    
    if not problem:
      abort(404, f"No problems have the ID_<b>{problem_id}</b>.")

    return redirect(url_for("view.problems.problem_submit", problem_code=problem.problem_code))