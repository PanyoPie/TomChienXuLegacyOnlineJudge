from . import TomChienXuOJ_SupportDefaultItems
from pages import database
from sqlalchemy.sql import func, expression

class URL(database.Model, TomChienXuOJ_SupportDefaultItems):
  id = database.Column(database.Integer, primary_key=True, unique=True)
  description = database.Column(database.String)
  short_url = database.Column(database.String, unique=True)
  link = database.Column(database.String)
  author_id = database.Column(database.Integer, database.ForeignKey("user.id"))
  time = database.Column(database.DateTime(timezone=True), server_default=func.now())
  curfew_time = database.Column(database.DateTime(timezone=True))
  click_count = database.Column(database.Integer, server_default="0")
  max_click_count = database.Column(database.Integer, server_default="0")
  visibility = database.Column(database.Boolean, server_default=expression.true())
  token = database.Column(database.String)
  extra_setting = database.Column(database.String, server_default="{}")

  def __repr__(self):
    return f"{self.id}: {self.short_url}"

  default_item_headers = ["short_url", "link", "visibility", "token"]
  default_items = [
    ["rickroll", "https://youtu.be/dQw4w9WgXcQ", 1, ""]
  ]