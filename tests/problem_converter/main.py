import re

with open("raw.txt", "r", encoding="utf-8") as file:
  data = file.read()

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


with open("output.txt", "w", encoding="utf-8") as file:
  file.write(data)