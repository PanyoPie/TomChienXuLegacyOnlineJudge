from flask import Blueprint
from flask import url_for
from flask import abort
from flask import send_file
from flask import request
from flask_login import current_user
from flask_login import login_required
from models import Problem
from models import Submission
from models import ProgrammingLanguage
from models import Judge
from forms import UploadCaseForm
from forms import UploadCustomChecker
from forms import FillCase
from forms import DeleteCase
from forms import ProblemSubmitForm
from threading import Thread
from io import BytesIO
import zipfile
from shutil import rmtree
import re
from werkzeug.utils import secure_filename
from sqlalchemy import desc
from .. import TomChienXuOJ_render_template as render_template
from .. import database
from .. import markdown
from .. import TomChienXuOJ_redirect as redirect
from .. import global_OJ_judge
from .. import app
from tempfile import TemporaryDirectory
from json import loads, dumps
from helpers import *
from settings import *

blueprint = Blueprint("problems", __name__)

@blueprint.route("/list", defaults={"page": 1})
@blueprint.route("/list/<int:page>")
def problem_list(page = 1):
  if current_user.is_authenticated and current_user.profile.attending_contest_id:
    problems = Problem.query.filter(Problem.problem_name.in_([problem.problem_name for problem in current_user.profile.contest.problem_set])).order_by(desc(Problem.date_of_publishing)).paginate(page=page)
  else:
    if current_user.is_authenticated and current_user.role.check("VIEW_PRIVATE_PROBLEMS"):
      pagination = database.select(Problem).order_by(desc(Problem.date_of_publishing))
    else:
      pagination = database.select(Problem).order_by(desc(Problem.date_of_publishing)).where(Problem.visibility == 1)
    problems = database.paginate(pagination, page=page, per_page=MAX_NUMBER_OF_PROBLEMS_PER_PAGE)

  return render_template("view/problem/list.html", problems=problems, endpoint="view.problems.problem_list")

@blueprint.route("/<string:problem_code>", methods=["GET", "POST"])
def problem_view(problem_code):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(problem_code=problem_code).first()

    if not problem:
      abort(404, f"No problems named {problem_code}.")

    for markdown_key in ["problem_legend", "problem_editorial"]:
      if getattr(problem, markdown_key) is not None:
        setattr(problem, markdown_key, markdown.convert(getattr(problem, markdown_key)) if getattr(problem, markdown_key) else False)

    for json_key in ["language_specific_resource_limits",]:
      try:
        value = loads(getattr(problem, json_key))
      except:
        value = {}
      setattr(problem, json_key, value)

    return render_template(
      "view/problem/problem.html",
      problem=problem
    )

@blueprint.route("/<string:problem_code>/raw", methods=["GET", "POST"])
def problem_raw(problem_code):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(problem_code=problem_code).first()

    if not problem:
      abort(404, f"No problems named {problem_code}.")

    for markdown_key in ["problem_legend", "problem_editorial"]:
      if getattr(problem, markdown_key) is not None:
        setattr(problem, markdown_key, markdown.convert(getattr(problem, markdown_key)) if getattr(problem, markdown_key) else False)

    for json_key in ["language_specific_resource_limits",]:
      try:
        value = loads(getattr(problem, json_key))
      except:
        value = {}
      setattr(problem, json_key, value)

    return render_template(
      "view/problem/raw.html",
      problem=problem
    )

@blueprint.route("/<string:problem_code>/testcase/download", defaults={"section": "all"})
@blueprint.route("/<string:problem_code>/testcase/download/<string:section>")
def problem_testcases_management_download(problem_code, section):
  with database.session.no_autoflush:
    problem = Problem.query.filter_by(problem_code=problem_code).first()

    parent_folder_directory = os.path.join(PROBLEM_TESTCASE_ROOT_STORAGE, problem_code)
    if not problem or not os.path.exists(parent_folder_directory):
      abort(404, f"No problems named {problem_code}.")

    with TemporaryDirectory(prefix="TomChienXuOJQualified_", suffix=f"_CaseManagementDownload_{problem_code}") as temporary_directory:
      temporary_file_directory = os.path.join(temporary_directory, problem_code + ".zip")
      all_files = get_files(parent_folder_directory)
      with zipfile.ZipFile(temporary_file_directory, "w") as zip:
        match section:
          case "all":
            files = all_files
          case "testfile":
            files = filter(lambda x: x != "data.json", all_files)
          case "setup":
            files = ["data.json"]
          case _:
            files = all_files

        for file in files:
          zip.write(
            filename=os.path.join(parent_folder_directory, file),
            arcname=file
          )
      with open(temporary_file_directory, "rb") as file:
        bin_file = BytesIO(file.read())

    return send_file(bin_file, as_attachment=True, download_name=problem_code + ".zip")

@blueprint.route("/<string:problem_code>/testcase", methods=["GET", "POST"])
def problem_testcase_management(problem_code):
  upload_form = UploadCaseForm()
  upload_custom_checker_form = UploadCustomChecker()
  fill_case_form = FillCase()
  delete_case_form = DeleteCase()

  with database.session.no_autoflush:
    problem = Problem.query.filter_by(problem_code=problem_code).first()

    parent_folder_directory = os.path.join(PROBLEM_TESTCASE_ROOT_STORAGE, problem_code)

    if os.path.exists(os.path.join(parent_folder_directory, "data.json")):
      problem_cases_data = get_json_data(f"{parent_folder_directory}/data.json")
      custom_checker = problem_cases_data.get("custom_checker")
    else:
      problem_cases_data = custom_checker = None

    if os.path.exists(parent_folder_directory):
      files = get_files(parent_folder_directory)
    else:
      files = []

    sub_kwargs = {
      "upload_form": upload_form,
      "upload_custom_checker_form": upload_custom_checker_form,
      "fill_case_form": fill_case_form,
      "delete_case_form": delete_case_form,
      "problem": problem,
      "files": files,
      "custom_checker": custom_checker or "",
      "problem_cases_data": problem_cases_data
    }

    if upload_form.validate_on_submit() and "upload_case_submit" in request.form:
      zip_file = upload_form.zip_compressed_case_file.data
      filename = secure_filename(zip_file.filename)

      if not check_extension(filename):
        return render_template(
          "view/problem/testcase_management.html",
          failed_upload_reason="The case file was unsuccessfully uploaded due to not having the right extension. Please retry with another file whose extension is <b>.zip</b>!",
          **sub_kwargs
        )

      create_sub_path_if_not_exists(parent_folder_directory)
      file_full_directory = os.path.join(parent_folder_directory, filename)
      zip_file.save(file_full_directory)

      with zipfile.ZipFile(file_full_directory, "r") as zip:
        zip.extractall(parent_folder_directory)

      os.remove(file_full_directory)

    elif upload_custom_checker_form.validate_on_submit() and "custom_checker" in request.form:
      custom_checker_data = upload_custom_checker_form.custom_checker.data
      create_sub_path_if_not_exists(parent_folder_directory)

      if os.path.exists(os.path.join(parent_folder_directory, "data.json")):
        problem_cases_new_data = get_json_data(f"{PROBLEM_TESTCASE_ROOT_STORAGE}/{problem_code}/data.json")
        problem_cases_new_data["custom_checker"] = custom_checker_data
        save_json_data(f"{PROBLEM_TESTCASE_ROOT_STORAGE}/{problem_code}/data.json", problem_cases_new_data)

    elif delete_case_form.validate_on_submit() and "delete_case_button" in request.form:
      if not os.path.exists(parent_folder_directory):
        return render_template(
          "view/problem/testcase_management.html",
          failed_upload_reason="The cases haven't been setup yet!",
          **sub_kwargs
        )

      rmtree(parent_folder_directory)

    elif fill_case_form.validate_on_submit() and "fill_case_button" in request.form:
      if not os.path.exists(parent_folder_directory):
        return render_template(
          "view/problem/testcase_management.html",
          failed_upload_reason="There is no case to be filled. Please upload a <b>.zip</b> case file in order to fill the cases.",
          **sub_kwargs
        )

      input_files = sorted(re.findall(r"(\d+)\.in", " ".join(files)), key=int)
      output_files = sorted(re.findall(r"(\d+)\.out", " ".join(files)), key=int)

      problem_cases_new_data = get_json_data(f"{parent_folder_directory}/data.json") if os.path.exists(f"{parent_folder_directory}/data.json") else [] or {
        "allow_submitting": True,
        "custom_checker": None
      }
      problem_cases_new_data["cases"] = [[]]

      for input_file in input_files:
        case_data = {"input_file": f"{input_file}.in"}
        if input_file in output_files:
          case_data["output_file"] = f"{input_file}.out"
        case_data["point"] = 1.0
        problem_cases_new_data["cases"][0].append(case_data)

      save_json_data(f"{PROBLEM_TESTCASE_ROOT_STORAGE}/{problem_code}/data.json", problem_cases_new_data)

    if not problem:
      abort(404, f"No problems named {problem_code}.")

    if os.path.exists(os.path.join(parent_folder_directory, "data.json")):
      problem_cases_data = get_json_data(f"{parent_folder_directory}/data.json")
      custom_checker = problem_cases_data.get("custom_checker")
    else:
      problem_cases_data = custom_checker = None

    sub_kwargs.update({
      "files": get_files(f"{parent_folder_directory}") if os.path.exists(parent_folder_directory) else [],
      "custom_checker": custom_checker or "",
      "problem_cases_data": problem_cases_data
    })
    return render_template("view/problem/testcase_management.html", **sub_kwargs)

@blueprint.route("/<string:problem_code>/submit", methods=["GET", "POST"])
@login_required
def problem_submit(problem_code):
  form = ProblemSubmitForm()
  form.language.choices = [(
    language,
    ProgrammingLanguage.query.filter_by(language_id=language).first().language_full_name
  ) for language in [language for language, status in global_OJ_judge.language_statuses.items() if status["status"]]] if global_OJ_judge else []

  if form.validate_on_submit():
    if problem_code not in get_sub_directories(PROBLEM_TESTCASE_ROOT_STORAGE):
      abort(404, f"No cases for this problem named {problem_code} have been found.")

    problem_data = get_json_data(f"{PROBLEM_TESTCASE_ROOT_STORAGE}/{problem_code}/data.json")

    if not problem_data.get("allow_submitting"):
      abort(403, f"The author of this problem {problem_code} (or an administrator) has disabled submitting status for this one. You are not allowed to submit to this problem! Try again later.")

    if Submission.query.filter_by(judging=1, author_id=current_user.id).count() >= MAX_NUMBER_OF_SUBMISSIONS_PER_USER:
      abort(403, f"You can't submit more than {MAX_NUMBER_OF_SUBMISSIONS_PER_USER} submissions at a time!")

    judge_process_authentication = global_OJ_judge.initialize_judging_process(
      problem_code,
      "OI",
      form.language.data,
      form.code.data
    )

    problem = Problem.query.filter_by(problem_code=problem_code).first()

    new_submission = Submission(
      code = form.code.data,
      judge_id = Judge.query.filter_by(name=global_OJ_judge.name).first().id,
      judge_authentication = global_OJ_judge.authentication,
      submission_authentication = judge_process_authentication,
      author_id = current_user.id,
      problem_id = problem.id,
      programming_language_id = ProgrammingLanguage.query.filter_by(language_id=form.language.data).first().id,
      judging = 1
    )
    database.session.add(new_submission)
    database.session.commit()

    def finish_judging_process(id):
      with app.app_context():
        result = global_OJ_judge.execute_all_judging_process(judge_process_authentication, problem.time_limit)
        submission = Submission.query.filter_by(id=id).first()
        submission.result = dumps(result, ensure_ascii=True)
        submission.judging = 0
        database.session.commit()

    if global_OJ_judge.socket_supported and form.language.data != "TEXT":
      Thread(target=finish_judging_process, args=[new_submission.id]).start()
    else:
      finish_judging_process(new_submission.id)

    return redirect(url_for("view.submissions.submission_view", submission_id=new_submission.id))

  with database.session.no_autoflush:
    problem = Problem.query.filter_by(problem_code=problem_code).first()

    if not problem:
      abort(404, f"No problems named {problem_code}.")

    return render_template(
      "view/problem/submit.html",
      problem=problem,
      form=form,
      no_judges_running=not (global_OJ_judge)
    )