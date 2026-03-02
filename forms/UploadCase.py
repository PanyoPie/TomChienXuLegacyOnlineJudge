from flask_wtf import FlaskForm
from wtforms.validators import DataRequired
from flask_wtf.file import FileField, FileRequired
from wtforms import SubmitField, HiddenField

class UploadCaseForm(FlaskForm):
  zip_compressed_case_file = FileField(validators=[FileRequired()])
  upload_case_submit = SubmitField("Upload cases")

class UploadCustomChecker(FlaskForm):
  custom_checker = HiddenField()
  submit = SubmitField("Upload custom checker")

class FillCase(FlaskForm):
  fill_case_button = SubmitField("Fill cases with auto-order (in case available)")

class DeleteCase(FlaskForm):
  delete_case_button = SubmitField("Delete cases (THIS ACTION CAN'T BE UNDONE)")