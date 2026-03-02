from helpers import *
import re

files = get_files("../problems/dinhcao_suynguoctong")

input_files = re.findall(r"(\d+)\.in", " ".join(files))
output_files = re.findall(r"(\d+)\.out", " ".join(files))

problem_test_case_data = {
  "allow_submitting": False,
  "custom_checker": None,
  "cases": []
}

for input_file in input_files:
  case_data = {"input_file": f"{input_file}.in"}
  if input_file in output_files:
    case_data["output_file"] = f"{input_file}.out"
  case_data["point"] = 1.0
  problem_test_case_data["cases"].append(case_data)

print(problem_test_case_data)