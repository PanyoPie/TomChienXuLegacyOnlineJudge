"""
id = database.Column(database.Integer, primary_key=True)
problem_code = database.Column(database.String, nullable=False)
author_id = database.Column(database.Integer, database.ForeignKey("user.id"), nullable=False)
date_of_publishing = database.Column(database.DateTime(timezone=True), server_default=func.now())
visibility = database.Column(database.Boolean, server_default=expression.true())
problem_category_id = database.Column(database.Integer, database.ForeignKey("problem_category.id"), server_default="1")
point = database.Column(database.Float, nullable=False)
time_limit = database.Column(database.Float, server_default="1.0")
memory_limit = database.Column(database.Integer, server_default="256")
language_specific_resource_limits = database.Column(database.String, server_default="{}")
problem_name = database.Column(database.String, nullable=False)
problem_judging_type_id = database.Column(database.Integer, database.ForeignKey("problem_judging_type.id"), server_default="1")
problem_legend = database.Column(database.Text, nullable=False)
problem_editorial = database.Column(database.Text)
problem_type = database.relationship("ProblemType", backref="problem_by_type", secondary=Problem_ProblemType)
publisher = database.relationship("User", backref="published_problem", secondary=Problem_Publisher)
tester = database.relationship("User", backref="tested_problem", secondary=Problem_Tester)
banned_user = database.relationship("User", backref="problem_banned_on", secondary=Problem_BannedUser)
submission = database.relationship("Submission", backref="problem")
"""

model_variable = "problem"

with open(r"D:\TomChienXuOJ\tests\api\1.in", "r") as file:
  string = file.read()
  lines = string.split("\n")

result = ""
for line in lines:
  property = line.split("=")[0].strip()
  result += f"{property}={model_variable}.{property},\n"

result = result.removesuffix("\n").strip(",")

with open(r"D:\TomChienXuOJ\tests\api\1.out", "w") as file:
  file.write(result)