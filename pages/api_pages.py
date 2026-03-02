from json import loads
from flask_restful import Resource

from models import Problem, Submission

from . import api

default_results = {
  404: dict(
    success=False,
    status=404
  ),
  200: dict(
    success=True,
    status=200
  )
}

def datetime_to_str(datetime):
  return datetime.strftime("%Y-%m-%d %H:%M:%S")

def get_result(code, **kwargs):
  if code in default_results:
    result = default_results.get(code).copy()
    result.update(kwargs)

    return result
  else:
    return kwargs

class API_Problem(Resource):
  def get(self, id):
    problem = Problem.query.filter_by(id=id).first()

    if not problem:
      return get_result(404, submission=None)
    
    return get_result(200, problem=dict(
      id=problem.id,
      problem_code=problem.problem_code,
      author_id=problem.author_id,
      date_of_publishing=datetime_to_str(problem.date_of_publishing),
      visibility=bool(problem.visibility),
      problem_category_id=problem.problem_category_id,
      is_submissible=bool(problem.is_submissible),
      point=problem.point,
      time_limit=problem.time_limit,
      memory_limit=problem.memory_limit,
      language_specific_resource_limits=loads(problem.language_specific_resource_limits),
      problem_name=problem.problem_name,
      problem_judging_type_id=problem.problem_judging_type_id,
      problem_legend=problem.problem_legend,
      problem_editorial=problem.problem_editorial
    ))

class API_Submission(Resource):
  def get(self, id):
    submission = Submission.query.filter_by(id=id).first()
    
    if not submission:
      return get_result(404, submission=None)
  
    return get_result(200, submission=dict(
      id=submission.id,
      judge_id=submission.judge_id,
      judge_authentication=submission.judge_authentication,
      submission_authentication = submission.submission_authentication,
      author_id = submission.author_id,
      problem_id=submission.problem_id,
      programming_language_id=submission.programming_language_id,
      time=datetime_to_str(submission.time),
      judging=bool(submission.judging),
      submission_status=submission.status,
      correct_count=submission.correct_count,
      all_test_count=submission.all_test_count,
      resources_used=submission.resources_used,
      code=submission.code,
      result=loads(submission.result)
    ))
    

from flask import abort
from flask import request
from helpers import *
from settings import *
from . import global_OJ_judge
from . import database
from models import Judge
from models import ProgrammingLanguage
from threading import Thread
from flask_login import current_user

class API_SubmitProblem(Resource):
  def post(self, discord_id, api_key, problem_code):
    print(request.args)
    # if problem_code not in get_sub_directories(PROBLEM_TESTCASE_ROOT_STORAGE):
    #   abort(404, f"No cases for this problem named {problem_code} have been found.")

    # problem_data = get_json_data(f"{PROBLEM_TESTCASE_ROOT_STORAGE}/{problem_code}/data.json")

    # if not problem_data.get("allow_submitting"):
    #   abort(403, f"The author of this problem {problem_code} (or an administrator) has disabled submitting status for this one. You are not allowed to submit to this problem! Try again later.")

    # if Submission.query.filter_by(judging=1, author_id=current_user.id).count() >= MAX_NUMBER_OF_SUBMISSIONS_PER_USER:
    #   abort(403, f"You can't submit more than {MAX_NUMBER_OF_SUBMISSIONS_PER_USER} submissions at a time!")

    # judge_process_authentication = global_OJ_judge.initialize_judging_process(
    #   problem_code,
    #   "OI",
    #   request.language.data,
    #   request.code.data
    # )

    # problem = Problem.query.filter_by(problem_code=problem_code).first()

    # new_submission = Submission(
    #   code = form.code.data,
    #   judge_id = Judge.query.filter_by(name=global_OJ_judge.name).first().id,
    #   judge_authentication = global_OJ_judge.authentication,
    #   submission_authentication = judge_process_authentication,
    #   author_id = current_user.id,
    #   problem_id = problem.id,
    #   programming_language_id = ProgrammingLanguage.query.filter_by(language_id=form.language.data).first().id,
    #   judging = 1
    # )
    # database.session.add(new_submission)
    # database.session.commit()

    # def finish_judging_process(id):
    #   with app.app_context():
    #     result = global_OJ_judge.execute_all_judging_process(judge_process_authentication, problem.time_limit)
    #     submission = Submission.query.filter_by(id=id).first()
    #     submission.result = dumps(result, ensure_ascii=True)
    #     submission.judging = 0
    #     database.session.commit()

    # if global_OJ_judge.socket_supported and form.language.data != "TEXT":
    #   Thread(target=finish_judging_process, args=[new_submission.id]).start()
    # else:
    #   finish_judging_process(new_submission.id)

api.add_resource(API_Problem, "/problem/<id>", endpoint="api.problem", subdomain="api")
api.add_resource(API_Submission, "/submission/<id>", endpoint="api.submission", subdomain="api")
api.add_resource(API_SubmitProblem, "/submit/<discord_id>/<api_key>/<problem_code>", endpoint="api.submit_problem", subdomain="api")