import subprocess
import unicodedata

# Path to the Python script to execute
script_path = "check_star.py"

# Input text
input_text = "This is a test 🌟\n"

# Start the subprocess
with subprocess.Popen(
    ["python", script_path],  # Specify the Python file to execute
    stdin=subprocess.PIPE,  # To send input
    stdout=subprocess.PIPE,  # To capture output
    stderr=subprocess.PIPE,  # To capture errors
    text=True,  # Enables text mode for text-based input/output
    encoding="utf-8"  # Explicitly specify UTF-8 encoding
) as process:
    # Send the normalized input and get the output
    stdout, stderr = process.communicate(input=input_text)

    # Print the output and error
    print("Output:", repr(stdout.strip()))
    print("Error:", stderr.strip())
