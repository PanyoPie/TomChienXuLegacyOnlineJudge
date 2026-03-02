from subprocess import Popen, PIPE

file = "guessnumber.py"

process = Popen(
  ["python", file],  # replace with your script
  # ["a.exe"],
  stdin=PIPE,
  stdout=PIPE,
  stderr=PIPE,
  universal_newlines=True,
  shell=True
)

x = 12

print(x)

guesses = 0
guess = 0

while True:
  guesses += 1
  author_output = process.stdout.readline()
  process.stdout.flush()
  
  print(f"Author: {repr(author_output)}")
  
  if author_output.startswith("!"):
    guess = int(author_output.removeprefix("! "))
    
    if guess == x:
      if guesses <= 25:
        print(f"Good job! You guessed the number using just {guesses} guesses.")
      else:
        print("Number of guesses exceeded the limit of 25!")
    else:
      print(f"You guessed {guess}, that is a wrong answer!")

    break
  
  guess = int(author_output)
  
  if not 1 <= guess <= 1000000:
    print(f"You guessed {guess}, that exceeded the limitations!")
  
  return_option = ">=" if x >= guess else "<"
  
  print(f"Process: {return_option}")
  
  process.stdin.write(f"{return_option}\n")
  process.stdin.flush()