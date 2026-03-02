from flask import Blueprint
from .. import TomChienXuOJ_render_template as render_template
from forms import ProblemTemplateGenerator

blueprint = Blueprint("utility", __name__)

@blueprint.route("/problem_template_generator")
def problem_template_generator():

  form = ProblemTemplateGenerator()

  return render_template(
    "utility/problem_template_generator.html",
    form=form
  )

@blueprint.route("/markdown")
def markdown_generator():
  return render_template(
    "utility/markdown.html"
  )