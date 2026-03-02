from flask import url_for
from flask import Blueprint

from .. import TomChienXuOJ_redirect as redirect

# blueprint = Blueprint("url_subdomain", __name__)

# TomChienXu Note: Subdomain property has been moved to pages.py for easier navigation and debugging.
# It still works the same tho.
blueprint = Blueprint("url_subdomain", __name__, subdomain="url")

@blueprint.route("/")
def index():
  return redirect(url_for("view.home.homepage"))

@blueprint.route("/<path:anything>")
def anything_will_redirect_to_main_site(anything="/"):
  return redirect(url_for("view.home.homepage"))

@blueprint.route("/api/test")
def test():
  return "hiiii"

@blueprint.route("/<short_url>", defaults={"token": None})
@blueprint.route("/<short_url>/<token>")
def url_redirect_view(short_url, token):
  return redirect(url_for("view.url.url_redirect_view", short_url=short_url, token=token))