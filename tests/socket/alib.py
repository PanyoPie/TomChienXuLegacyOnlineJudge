import builtins
TomChienXuOJ_WHITELISTED_LIBRARIES = ["math", "random", "sys", "time", "_io", "warnings", "re", "enum", "builtins", "types", "operator", "functools", "itertools", "abc", "collections", "_collections_abc", "keyword", "reprlib", "_thread", "_weakref", "_sre", ""]
TomChienXuOJ_ORIGINAL_IMPORT = builtins.__import__

def TomChienXuOJ_SUB_IMPORT(name, *args, **kwargs):
  if name in TomChienXuOJ_WHITELISTED_LIBRARIES:
    return TomChienXuOJ_ORIGINAL_IMPORT(name, *args, **kwargs)
  else:
    raise ImportError(name, f"Module '{name}' is not allowed!")

builtins.globals = None
builtins.eval = None
builtins.exec = None
builtins.__import__ = TomChienXuOJ_SUB_IMPORT

needed = []
while True:
  try:
    import random
    break
  except Exception as e:
    try:
      TomChienXuOJ_WHITELISTED_LIBRARIES.append((e.args)[0])
      needed.append((e.args)[0])
      print((e.args)[0])
    except:
      print(needed)
      break