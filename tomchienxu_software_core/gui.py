import sys
from helpers import *
from settings import *
from typing import *


def command_decorator(aliases: List = None):
  def command_decorator_inner(func: Callable):
    def wrapper(*args, **kwargs):
      func(*args, **kwargs)
    wrapper.aliases = aliases or []
    wrapper.is_command = True
    return wrapper
  return command_decorator_inner


class GraphicUserInterface:
  INTERFACE_IS_RUNNING: bool = True
  FIRST_TIME: bool = True

  def __init__(self, role: str) -> None:
    self.command_names, self.command_names_and_aliases = self.get_command_names()
    self.alias_assignments: Dict[str, str] = self.get_alias_assignments()
    self.alias_dict: Dict[str, List[str]] = self.get_alias_dict()
    self.role: str = role

  def start(self) -> None:
    while self.INTERFACE_IS_RUNNING:
      try:
        if self.FIRST_TIME:
          clear_terminal()
          self.pre_execution()
          self.FIRST_TIME = False
        else:
          print()

        gui_input: List[str] = input("Enter a command: ").split()

        if not gui_input:
          continue

        command_name, arguments = gui_input[0], gui_input[1:]

        if not command_name in self.command_names_and_aliases:
          self.unknown_command(command_name)
          continue

        try:
          getattr(self, command_name if command_name in self.command_names else self.alias_assignments.get(command_name))(*arguments)
        except TypeError:
          self.invalid_syntax()

      except KeyboardInterrupt:
        try:
          self.quit()
        except KeyboardInterrupt:
          sys.exit()

  def get_command_names(self) -> List[str] and List[str]:
    commands = [str(attribute) for attribute in dir(self) if
      callable(getattr(self, attribute)) and
      attribute.startswith("__") is False and
      getattr(self, attribute).__dict__.get("is_command")
    ]

    commands_and_aliases = commands.copy()
    for command in commands:
      commands_and_aliases.extend(getattr(self, command).__dict__.get("aliases", []))
    return commands, commands_and_aliases

  def get_alias_assignments(self) -> Dict[str, str]:
    aliases = {}
    for command in self.command_names.copy():
      for alias in getattr(self, command).__dict__.get("aliases", []).copy():
        aliases.setdefault(alias, command)
    return aliases

  def get_alias_dict(self) -> Dict[str, List[str]]:
    aliases = {}
    for command in self.command_names.copy():
      aliases.setdefault(command, getattr(self, command).__dict__.get("aliases", []).copy())
    return aliases

  def pre_execution(self) -> None:
    print(f"""Welcome to the Offline Judging System which was created by TomChienXuOJ team!
We're here to help you practice or creating problems, without having internet or a super strong computer (which is not recommended but optional)!
Current version: {STAGE}-{VERSION} | Created and developed by TomChienXuOJ Dev-team | Representative: {CREATOR} - {CREATOR_S_DISCORD}.

Logged in as: {self.role}
""")

  def unknown_command(self, command: str) -> None:
    """Oh no, I can't find that command1!11!11!!!!!!!!1111!11111!!!!"""
    print(f"""There is no command named '{command}'. If you need help, use 'help'!""")

  def invalid_syntax(self) -> None:
    print(f"oh no, invalid syntax")

  @command_decorator(aliases=["q", "forcestop", "stop"])
  def quit(self) -> None:
    self.INTERFACE_IS_RUNNING = False
    clear_terminal()
    print(f"""Thanks for using our services! Developed with <3 by TomChienXuOJ Dev-team!
Press the ENTER button again to quit.""")
    input()

  @command_decorator(["cls", "cl"])
  def clear(self) -> None:
    clear_terminal()

  @command_decorator()
  def all(self) -> None:
    print(self.command_names)
    print(self.alias_assignments)
    print(self.alias_dict)