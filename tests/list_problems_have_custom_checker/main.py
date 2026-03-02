import os, json

def get_files(directory: str) -> list:
  # return os.listdir(directory) # This is the old way / deprecated
  return [file for file in os.listdir(directory) if os.path.isfile(os.path.join(directory, file))]

# Get all sub-directories in a directory
def get_sub_directories(directory: str) -> list:
  return [sub_directory for sub_directory in os.listdir(directory) if os.path.isdir(os.path.join(directory, sub_directory))]

# JSON handler
def get_json_data(directory: str):
  with open(directory, "r", encoding="utf-8") as file:
    return json.load(file)

def save_json_data(directory: str, data: dict) -> None:
  with open(directory, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)

def create_sub_path_if_not_exists(directory: str) -> None:
  for i in range(len(directory.split("/"))):
    sub_path = "/".join(directory.split("/")[:i + 1])
    if not os.path.exists(sub_path):
      os.mkdir(sub_path)

list_ = []
for problem in get_sub_directories("problems"):
  problem_data = get_json_data(f"problems/{problem}/data.json")

  if problem_data.get("custom_checker"):
    print(problem, "has custom checker")
    list_.append(problem)
  # else:
  #   print(problem, "does not have custom checker")

save_json_data("tests/list_problems_have_custom_checker/result.json", list_)