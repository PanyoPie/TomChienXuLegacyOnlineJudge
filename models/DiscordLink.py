from pages import database
from sqlalchemy.sql import expression, func

class DiscordLink(database.Model):
  id = database.Column(database.Integer, primary_key=True)
  discord_id = database.Column(database.BigInteger)
  user_id = database.Column(database.Integer, database.ForeignKey("user.id"))
  api_key = database.Column(database.String)
  allow_submitting = database.Column(database.Boolean, server_default=expression.true())

  def __repr__(self):
    return f"Discord, #{self.id}: {self.user_id} {self.user.username}"