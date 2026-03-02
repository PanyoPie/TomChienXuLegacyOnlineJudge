import re

def convert(data):
  data = data.replace("\r\n", "\n")
  
  # Handle inline math LaTeX equations
  pattern_inline_math_LaTeX = r"(?<!\$)\$(?!\$)"
  data = re.sub(pattern_inline_math_LaTeX, "~", data)

  # Handle <code> tag elements
  pattern_code_tag_elements = r"<code>(.*?)</code>"
  data = re.sub(pattern_code_tag_elements, r"`\1`", data)

  # Handle headers
  pattern_code_header_elements = r"<h[1-6].*><b>(.*)<\/b><\/?h[1-6].*>"
  data = re.sub(pattern_code_header_elements, r"## \1", data)
  data = re.sub(r"\n<hr.*\/?>", "", data)

  # Remove all <div> elements
  pattern_code_div_elements = r"\n\s*<\/?div.*>"
  data = re.sub(pattern_code_div_elements, "", data)

  # Handle <pre> tag elements
  pattern_pre_tag_elements = r"\n?\s*<pre>((.|\n)*?)<\/pre>"
  # pattern_pre_tag_elements = r"\n\s*<pre>\n*([.\n]*)\n*\s*<\/pre>"
  data = re.sub(pattern_pre_tag_elements, r"\n```\1```", data)

  # Handle Input/Output Specifications
  pattern_io_specifications = r"\s*<p class=\"h5\">(.*?)</p>"
  data = re.sub(pattern_io_specifications, r"\n\n### \1\n", data)
  
  test = r"(?<=.)\n{1}##"
  data = re.sub(test, r"\n\n##", data)
  
  test2 = r"(##.+)\n\n"
  data = re.sub(test2, r"\1", data)
  
  test3 = r"(## Sample Case\(s\))"
  data = re.sub(test3, r"\1\n\n", data)
  
  return data

# import sqlite3

# connection = sqlite3.connect("database.db")
# cursor = connection.cursor()

# for problem in cursor.execute("SELECT * FROM problem").fetchall():
#   with open(f"problems/{problem[1]}.md", "w", encoding="utf-8") as file:
#     file.write(f"{problem[1]}\n{problem[10]}\n\n\n{convert(problem[12])}\n\n\n{convert(problem[13])}")

from os import listdir
from os.path import (
  isfile,
  isdir,
  join
)

def get_files(directory: str) -> list:
  # return os.listdir(directory) # This is the old way / deprecated
  return [file for file in listdir(directory) if isfile(join(directory, file))]

def get_sub_directories(directory: str) -> list:
  return [sub_directory for sub_directory in listdir(directory) if isdir(join(directory, sub_directory))]

# def convert_all_files_in_folder(directory):
#   for file in get_files(directory):
#     with open(join(directory, file), "w", encoding="utf-8") as raw_file:
#       raw_file.write(convert(raw_file.read()))

#   for folder in get_sub_directories(directory):
#     convert_all_files_in_folder(join(directory, folder))

# convert_all_files_in_folder(".")

def convert_file(file):
  with open(join("1", file), "r", encoding="utf-8") as raw_file:
    a = convert(raw_file.read())

  with open(join("1", file), "w+", encoding="utf-8") as raw_file:
    raw_file.write(a)

convert_file("c.md")