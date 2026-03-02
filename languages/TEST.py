from .base import CompilingExecutor

class Executor(CompilingExecutor):
  language_id = "TEST"
  language_global_name = "Test"
  version = "1.0"
  language_full_name = "Testing Language 1.0"
  command = "test"
  command_args = []
  file_extension = "test"
  compiled_file_extension = "test"
  executable = "test"
  command_file_syntax = ["%original_file%"]
  header_code = ""
  example_code = """aaaaa"""