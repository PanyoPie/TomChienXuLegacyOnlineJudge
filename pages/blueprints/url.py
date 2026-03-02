from flask import Blueprint
from flask import abort
from flask import url_for
from flask_login import current_user
from .. import app
from .. import TomChienXuOJ_redirect as redirect
from .. import database
from models import URL

def wtf_contact(s):
  return f"{s} Please contact the creator or administrators for more information."

blueprint = Blueprint("url", __name__)

@blueprint.route("/<short_url>", defaults={"token": None})
@blueprint.route("/<short_url>/<token>")
def url_redirect_view(short_url, token):
  url = URL.query.filter_by(short_url=short_url).first()
  
  if not url:
    abort(404, "Unknown URL?")

  # No priority. tho
  # if current_user.is_authenticated:
  #   if current_user.role.check("ADMIN") or current_user.id == url.user_id:
  #     url.click_count += 1
  #     database.session.commit()

  #     return redirect(url.link)

  if url.max_click_count > 0:
    if url.click_count >= url.max_click_count:
      abort(403, wtf_contact("Click limit exceeded!"))

  if not url.visibility:
    if not url.token:
      abort(403, wtf_contact("Broken link!"))

    if token != url.token:
      abort(403, wtf_contact("Invalid token!"))

  url.click_count += 1
  database.session.commit()

  return redirect(url.link)

