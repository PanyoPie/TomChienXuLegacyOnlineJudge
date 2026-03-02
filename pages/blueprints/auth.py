from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import ssl
from .. import app
import smtplib
from threading import Thread
from os import getenv
from werkzeug.security import check_password_hash
from werkzeug.security import generate_password_hash
from sqlalchemy.sql import expression
from uuid import uuid4
from flask import Blueprint
from flask import url_for
from flask import abort
from flask_login import current_user
from flask_login import login_user
from flask_login import logout_user

from forms import SignupForm
from forms import LoginForm
from models import User
from models import UserProfile
from models import UserActivationStatus

from .. import TomChienXuOJ_render_template as render_template
from .. import TomChienXuOJ_redirect as redirect
from .. import database
from settings import *

blueprint = Blueprint("auth", __name__)

@blueprint.route("signup", methods=["GET", "POST"])
def signup():
  def returner(reason: str = None, input_form = None) -> str:
    return render_template(
      "authentication/signup.html",
      failed_signup_authorization_reason=reason,
      form=input_form
    )

  if not getenv("SECRET_KEY"):
    abort(501, "The server did not contain the SECRET KEY. You (admins) should recheck the .env file.")

  if current_user.is_authenticated:
    return redirect(url_for("view.home.homepage"))

  form = SignupForm()

  if form.validate_on_submit():
    username = form.username.data
    email = form.email.data
    password = form.password.data
    confirm_password = form.confirm_password.data
    user = User.query.filter_by(email=email).first()

    if user:
      return returner("Email already existed.", form)

    if len(email) < 4:
      return returner("Email must be greater than 3 characters.", form)

    if len(username) < 2:
      return returner("Username must be greater than 1 character.", form)

    if password != confirm_password:
      return returner("Passwords don't match.", form)

    if len(password) < 7:
      return returner("Password must be at least 7 characters.", form)

    new_user = User(
      username=username,
      email=email,
      password=generate_password_hash(password, method="scrypt"),
      role_id=1,
      activation=(not SEND_ACTIVATION_EMAIL)
    )
    database.session.add(new_user)
    database.session.commit()

    new_user_profile = UserProfile(user_id = new_user.id)
    database.session.add(new_user_profile)
    database.session.commit()

    if not SEND_ACTIVATION_EMAIL:
      return redirect(url_for("view.auth.login"))
    else:
      verification_uuid, verification_code = str(uuid4()), str(uuid4())

      new_status = UserActivationStatus(user_id=new_user.id, uuid=verification_uuid, verification_code=verification_code)
      database.session.add(new_status)
      database.session.commit()

      def send_email():
        with app.app_context():
          with smtplib.SMTP_SSL(SMTP_SENDING_SERVER, SMTP_PORT, context=ssl.create_default_context()) as server:
            server.login(ACTIVATION_EMAIL_SENDER, "M1d9szre1OcZ8L50")
            message = MIMEMultipart("alternative")
            message["From"] = ACTIVATION_EMAIL_SENDER
            message["To"] = email
            message["Subject"] = "TomChienXu Online Judge - Activation Email"
            message.attach(MIMEText(render_template("authentication/activation_email.html", activation_link=f"{FULL_DOMAIN_WITH_SCHEME}/activation/{verification_uuid}/{verification_code}"), "html"))
      #       # server.send_message(message)
            server.sendmail(ACTIVATION_EMAIL_SENDER, email, message.as_string())

      Thread(target=send_email).start()
      return render_template("authentication/activation_email_sent.html")

  return render_template("authentication/signup.html", form=form)

@blueprint.route("login", methods=["GET", "POST"])
def login():
  def returner(reason: str = None, input_form = None) -> str:
    return render_template(
      "authentication/login.html",
      failed_login_authorization_reason=reason,
      form=input_form
    )

  if current_user.is_authenticated:
    return redirect(url_for("view.home.homepage"))

  form = LoginForm()

  if form.validate_on_submit():
    email = form.email.data
    password = form.password.data
    user = User.query.filter_by(email=email).first()

    if not user:
      return returner("No user to be found.", form)

    if not check_password_hash(user.password, password):
      return returner("Password not match.", form)

    if not user.activation:
      return returner("This user has not been activated.", form)

    login_user(user)
    return redirect(url_for("view.home.homepage"))

  return render_template("authentication/login.html", form=form)

@blueprint.route("/logout")
def logout():
  logout_user()
  return redirect(url_for("view.auth.login"))

@blueprint.route("/activation/<string:uuid>/<string:verification_code>")
def activate_account(uuid: str, verification_code: str):
  status = UserActivationStatus.query.filter_by(uuid=uuid, verification_code=verification_code).first()

  if not status:
    return render_template("authentication/activated_unsuccessfully.html")

  User.query.filter_by(id=status.user_id).first().activation = expression.true()
  database.session.delete(status)
  database.session.commit()

  return render_template("authentication/activated_successfully.html")