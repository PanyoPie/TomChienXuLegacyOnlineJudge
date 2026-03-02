from sqlalchemy import desc
from flask import Blueprint

from models import Problem

from .. import TomChienXuOJ_render_template as render_template
from .. import database

from settings import *

blueprint = Blueprint("testcase_management", __name__)

@blueprint.route("/list", defaults={"page": 1})
@blueprint.route("/list/<int:page>")
def problem_testcase_list(page):
  pagination = database.select(Problem).order_by(desc(Problem.date_of_publishing))
  problems = database.paginate(pagination, page=page, per_page=MAX_NUMBER_OF_PROBLEMS_PER_PAGE)
  
  return render_template(
    "admin_testcase_management/index.html",
    problems=problems,
    endpoint="testcase_management.problem_testcase_list"
  )