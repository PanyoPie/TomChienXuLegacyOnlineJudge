from typing import Union
from .judge_result import CheckerResult

def ordinal(n: int) -> str:
  if 11 <= (n % 100) <= 13:
    suffix = "th"
  else:
    suffix = ["th", "st", "nd", "rd", "th"][min(n % 10, 4)]
  return f"{n}-{suffix}"

def a_plus_b_custom_checker(process_output: str, judge_input: str, judge_output: str, accepted_point: Union[float, int]) -> CheckerResult:
  """
    Case in point for 'A plus B' problem (Custom Judge)
    Imagine there are no judge outputs imported.
  """

  if process_output == sum(map(int, judge_input.split())):
    return CheckerResult(True, process_output, "AC", "", accepted_point, "o(*￣▽￣*)ブ Brilliant boi :D")
  else:
    return CheckerResult(False, process_output, "WA", "", 0, "o(TヘTo) Life...")

def hnoj_graph1_custom_checker(process_output: str, judge_input: str, judge_output: str, accepted_point: Union[float, int]) -> CheckerResult:
  """
  The approximation must not be over 10^{-6}.
  """
  judge_output = judge_output.split(" ")
  process_output = process_output.split(" ")

  wrong_answer = CheckerResult(False, process_output, "WA", "", 0, "(≧﹏≦) Life doesn't always operate like the way we want! Be strong!")
  correct_answer = CheckerResult(True, process_output, "AC", "", accepted_point, "o(*￣▽￣*)ブ Brilliant boi :D")

  if process_output[0] != judge_output[0]:
    return wrong_answer

  if process_output[0] == judge_output[0] == "Intersect":
    if abs(float(process_output[1]) - float(judge_output[1])) > 10**(-4) or abs(float(process_output[2]) - float(judge_output[2])) > 10**(-4):
      return wrong_answer

  return correct_answer

def line_by_line_token_standard_checker(process_output, judge_input, judge_output, accepted_point):
  original_output = process_output

  judge_output = judge_output.rstrip("\r\n").split("\n") if judge_output else None
  process_output = process_output.rstrip("\r\n").split("\n") if process_output else None

  if len(judge_output) != len(process_output):
    return CheckerResult(False, original_output, "WA", "", 0, "Wrongly tokenized! Your output length (line-by-line) does not match ours!")

  for index in range(len(judge_output)):
    if judge_output[index] != process_output[index]:
      return CheckerResult(False, original_output, "WA", "", 0, f"Wrongly comparison on the <b>{ordinal(index + 1)}</b> token!")

  return CheckerResult(True, original_output, "AC", "", accepted_point, f"Correct answers. <b>{len(judge_output)}</b> token(s) has been returned!")