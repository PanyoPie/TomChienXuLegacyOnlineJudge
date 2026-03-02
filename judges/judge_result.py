def ordinal(n: int) -> str:
  if 11 <= (n % 100) <= 13:
    suffix = "th"
  else:
    suffix = ["th", "st", "nd", "rd", "th"][min(n % 10, 4)]
  return f"{n}-{suffix}"

def clean_string(s: str):
  limit = 50
  
  if (len(s)) > limit:
    return str(s)[:limit].rstrip("\n") + "\n..."
  else:
    return str(s)

class JudgeResult:
  def __init__(
    self,
    accepted_or_not: bool,
    return_result: str,
    status_code: str,
    time: float,
    memory: int,
    standard_error_result: str = "",
    point: float = 0,
    feedback: str = ""
  ):
    self.accepted_or_not: bool = accepted_or_not
    self.return_result: str = clean_string(str(return_result))
    self.status_code: str = status_code
    self.standard_error_result: str = standard_error_result
    self.point: float = point
    self.feedback: str = feedback
    self.time: float = time
    self.memory: int = memory

  @property
  def status(self):
    return self.accepted_or_not

  @property
  def data(self):
    return {
      "accepted_or_not": self.accepted_or_not,
      "return_result": self.return_result,
      "status_code": self.status_code,
      "standard_error_result": self.standard_error_result,
      "point": self.point,
      "feedback": self.feedback,
      "time": self.time,
      "memory": self.memory
    }

  @classmethod
  def IE(cls, error: str = None, feedback: str = None):
    # JudgeResult(False, output, "IE", delta_time, 0, "\n".join(traceback.format_exception(error)), 0, "Aight, what's wrong? You're not taking responsible for this tho, don't worry, it'll be fixed (or not).")

    error = error if error is not None else ""
    feedback = feedback if feedback is not None else "Aight, what's wrong? You're not taking responsible for this tho, don't worry, it'll be fixed (or not)."
    
    return cls(False, "", "IE", 0, 0, error, 0, feedback)

  @classmethod
  def IR(cls, output: str = None, error: str = None, feedback: str = None):
    # JudgeResult(False, output, "IR", delta_time, 0, error, 0, "You: (╯°□°）╯︵ ┻━┻ | It's ok my man, you can do it! Try again! ( ´･･)ﾉ(._.`)")

    output = output if output is not None else ""
    error = error if error is not None else ""
    feedback = feedback if feedback is not None else "You: (╯°□°）╯︵ ┻━┻ | It's ok my man, you can do it! Try again! ( ´･･)ﾉ(._.`)"
    
    return cls(False, output, "IR", 0, 0, error, 0, feedback)

  @classmethod
  def TLE(cls, timeout: float = 1, feedback: str = None):
    # JudgeResult(False, "", "TLE", timeout, 0, "", 0, f"Time Limit Exceeded! Runtime judge note: > {timeout}s! /(ㄒoㄒ)/~~ Why :<")

    feedback = feedback if feedback is not None else f"Time Limit Exceeded! Runtime judge note: >{timeout}s! /(ㄒoㄒ)/~~ Why :<"
    
    return cls(False, "", "TLE", timeout, 0, "", 0, feedback)

  def get_data(self):
    return self.data

  def set_time_and_memory(self, time: float, memory: int):
    self.time = time
    self.memory = memory

# Checker Result could temporarily skip Time and Memory section. It will be handled later.
class CheckerResult(JudgeResult):
  def __init__(
    self,
    accepted_or_not,
    return_result,
    status_code,
    standard_error_result = "",
    point = 0,
    feedback = ""
  ):
    time = 0
    memory = 0
    super().__init__(
      accepted_or_not,
      return_result,
      status_code,
      time,
      memory,
      standard_error_result,
      point,
      feedback
    )

# Interactive Result could temporarily skip Time and Memory section. It will be handled later.
class InteractiveJudgeResult(CheckerResult):
  pass