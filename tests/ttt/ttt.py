game = [[0 for _ in range(3)] for _ in range(3)]

# Game is O, which is 1
# You are X, which is -1
# Game always starts first.

def new_copy_of_game(instance):
  new_game = [i.copy() for i in instance]
  return new_game

def get_terms():
  return [
    *[sum(i) for i in game],
    *[sum([game[i][j] for i in range(3)]) for j in range(3)],
    sum([game[i][i] for i in range(3)]),
    sum([game[i][3 - 1 - i] for i in range(3)])
  ]

def is_terminal_state():
  if any([term in [3, -3] for term in get_terms()]):
    return True

  if all([all(i) for i in game]):
    return True

  return False

def calculate_value():
  for term in get_terms():
    if term == -3:
      return -1

    if term == 3:
      return 1

  return 0

def get_current_player():
  # Since game goes first, so if the number of zeroes is even, then it is game's turn; otherwise it is your turn.

  if sum([i.count(0) for i in game]) % 2 == 0:
    return "GAME"
  else:
    return "YOU"

def get_available_moves():
  moves = []

  for i, row in enumerate(game):
    for j, value in enumerate(row):
      if value == 0:
        moves.append(i * 3 + j)

  return moves

def place_next_move(instance, move, turn):
  new_instance = new_copy_of_game(instance)
  new_instance[move // 3][move % 3] = 1 if turn == "GAME" else -1

  return new_instance

# 1 2 3
# 4 5 6
# 7 8 9

choice = lambda x: x - 1

while