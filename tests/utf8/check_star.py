import sys

# Read input from stdin
input_data = sys.stdin.read()

# Check for the 🌟 character
if "🌟" in input_data:
    print("Star found in input!")
else:
    print("Star not found in input.")
