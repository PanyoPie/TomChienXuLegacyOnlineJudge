import sys

# Ensure the standard input/output uses UTF-8 encoding
# Fix 2
# sys.stdin.reconfigure(encoding='utf-8')
# sys.stdout.reconfigure(encoding='utf-8')

# Read input and normalize the Unicode string
user_input = input()

# Print the input for debugging
print("Input received:", user_input)

# Compare with the original string (for testing purposes)
original_string = "lồn"
print("Comparison result:", user_input == original_string)