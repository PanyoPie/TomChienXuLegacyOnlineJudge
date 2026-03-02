from typing import Union
from .judge_result import JudgeResult

def a_plus_b_custom_checker(process_output: str, judge_input: str, judge_output: str, accepted_point: Union[float, int], time: float, memory: int) -> JudgeResult:
  """
    Case in point for 'A plus B' problem (Custom Judge)
    Imagine there are no judge outputs imported.
  """

  if process_output == sum(map(int, judge_input.split())):
    return JudgeResult(True, process_output, "AC", time, memory, "", accepted_point, "o(*￣▽￣*)ブ Brilliant boi :D")
  else:
    return JudgeResult(False, process_output, "WA", time, memory, "", 0, "o(TヘTo) Life...")

def hnoj_graph1_custom_checker(process_output: str, judge_input: str, judge_output: str, accepted_point: Union[float, int], time: float, memory: int) -> JudgeResult:
  """
  The approximation must not be over 10^{-6}.
  """
  judge_output = judge_output.split(" ")
  process_output = process_output.split(" ")

  wrong_answer = JudgeResult(False, process_output, "WA", time, memory, "", 0, "(≧﹏≦) Life doesn't always operate like the way we want! Be strong!")
  correct_answer = JudgeResult(True, process_output, "AC", time, memory, "", accepted_point, "o(*￣▽￣*)ブ Brilliant boi :D")

  if process_output[0] != judge_output[0]:
    return wrong_answer

  if process_output[0] == judge_output[0] == "Intersect":
    if abs(float(process_output[1]) - float(judge_output[1])) > 10**(-4) or abs(float(process_output[2]) - float(judge_output[2])) > 10**(-4):
      return wrong_answer

  return correct_answer