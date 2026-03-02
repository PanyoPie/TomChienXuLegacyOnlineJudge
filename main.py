import os
import sys
from waitress import serve
from helpers import TomChienXuOJ_crash_exception_traceback_handler, create_sub_path_if_not_exists
from settings import (
  DOMAIN,
  PORT,
  DEBUG_STATUS,
  SSL_CONTEXT,
  USE_SSL_CONTEXT_ON_MAIN_SERVER,
  PROBLEM_TESTCASE_ROOT_STORAGE,
  RUN_MODE,
  QUIET_DEPLOY
)
from pages import app

sys.excepthook = TomChienXuOJ_crash_exception_traceback_handler
sys.dont_write_bytecode = False

default_folders = [PROBLEM_TESTCASE_ROOT_STORAGE]

SSL_CONTEXT_TO_USE = SSL_CONTEXT if USE_SSL_CONTEXT_ON_MAIN_SERVER else None

def run_application(mode: str = "dev") -> None:
  # mode: DEV or DEPLOY

  deploy_kwargs = {
    "host": DOMAIN,
    "port": PORT,
    "debug": DEBUG_STATUS,
    "ssl_context": SSL_CONTEXT_TO_USE,
    "use_evalex": False
  }

  # TomChienXu Note: Choose 1, they're the same tho.
  # Nah actually the below one is better.
  # More Note: The app.config has been moved to "pages/__init__.py"
  deploy_kwargs.update({"host": "tomchienxu.test"})

  mode = mode.lower()
  if mode == "dev":
    app.run(**deploy_kwargs)
  elif mode == "deploy":
    deploy_kwargs.pop("debug")
    deploy_kwargs.pop("ssl_context")
    serve(app, _quiet=QUIET_DEPLOY, **deploy_kwargs)
  else:
    print("UNIDENTIFIED DEPLOY MODE!")

if __name__ == "__main__":
  for folder in default_folders:
    create_sub_path_if_not_exists(folder)
  if not os.path.exists(".env"):
    with open(".env", "w", encoding="utf-8") as file:
      file.write("SECRET_KEY=")

  run_application(RUN_MODE)
