import subprocess

# Define the Vietnamese Unicode string
vietnamese_string = "lồn"

# Fix 1
# Set the environment to use UTF-8 encoding
env = {"PYTHONIOENCODING": "utf-8"}

# Run the test.py script using Popen
process = subprocess.Popen(
    ["python", "test.py"],  # Command to run the script
    stdin=subprocess.PIPE,  # Allow sending input to the process
    stdout=subprocess.PIPE,  # Capture the output
    stderr=subprocess.PIPE,  # Capture any errors
    text=True,              # Ensure input/output are treated as text (Unicode)
    encoding='utf-8',       # Specify encoding for the input/output
    env=env                 # Pass the environment variables
)

# Send the Vietnamese string as input and capture the output
stdout, stderr = process.communicate(input=vietnamese_string)

# Print the output and errors (if any)
print("Output:", stdout)
print("Errors:", stderr)