from gui import GraphicUserInterface, command_decorator
from judges.judge import Judge

from settings import *
from helpers import *
import os

class TomChienXuOJ_OfflineSoftware(GraphicUserInterface):
  def pre_execution(self) -> None:
    super().pre_execution()
    self.judge = Judge(
      "TomChienXuOJ_Judge_Paimon",
      "yes sir, no thuc su la mot cai gi day, no goi la chang may khi",
      ["PYTHON3", "CPP20", "PASCAL"]
    )
    self.start_judge()
    print()

  @command_decorator(["start", "startjudge", "startjudges"])
  def start_judge(self) -> None:
    self.judge.start()

  @command_decorator()
  def submit(self, problem_code: str, programming_language: str, code_file: str) -> None:
    if not os.path.exists(code_file):
      print(f"The file named '{code_file}' has not been found!")
      return

    if programming_language not in self.judge.languages:
      print(f"'{programming_language}' has been supported as an available programming language!")
      return

    if problem_code not in get_sub_directories(PROBLEM_TESTCASE_ROOT_STORAGE):
      print(f"'{problem_code}' is not in our Testcase-database, yet...")
      return

    with open(code_file, "r", encoding="utf-8") as file:
      authentication = self.judge.initialize_judging_process(problem_code, "OI", programming_language, file.read())

    save_json_data("temp.json", self.judge.execute_all_judging_process(authentication))

interface = TomChienXuOJ_OfflineSoftware("User")
interface.start()