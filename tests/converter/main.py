import re

with open("input.txt", "r", encoding="utf-8") as file:
  data = file.read()

# Handle inline math LaTeX equations
pattern_inline_math_LaTeX = r"(?<!\$)\$(?!\$)"
data = re.sub(pattern_inline_math_LaTeX, "~", data)

# Handle <code> tag elements
pattern_code_tag_elements = r"<code>(.*)</code>"
data = re.sub(pattern_code_tag_elements, r"`\1`", data)

# Handle headers
pattern_code_header_elements = r"<h[1-6].*><b>(.*)<\/b><\/?h[1-6].*>"
data = re.sub(pattern_code_header_elements, r"## \1", data)
data = re.sub(r"\n<hr.*\/?>", "", data)

with open("output.txt", "w", encoding="utf-8") as file:
  file.write(data)