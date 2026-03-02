max_, min_ = 10**6, 1

while True:
  mid = min((max_ + min_) // 2 + 1, 10**6)
#  print(mid, " | ", min_, max_, flush=True)

  print(mid, flush=True)

  case = input()
  
  if max_ == min_:
      print(f"! {max_}", flush=True)
      break
  
  if case == "<":
    max_ = mid - 1
  elif case == ">=":
    min_ = mid
