import subprocess

# Define the command to run your Python script
command = ["python", "a.py"]


import sys
sys.stdout.reconfigure(encoding='utf-8')

# Open a subprocess and communicate with it
with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding='utf-8', universal_newlines=True) as proc:
    # Define your input string with UTF-8 characters
    input_str = "This is some UTF-8 text: Привет мир!"
    
    # Convert the input string to bytes using UTF-8 encoding
    input_bytes = input_str.encode('utf-8')
    
    # Send the input to the subprocess
    stdout, stderr = proc.communicate(input="Привет мир!")
    
    # Print the output and error, if any
    print("Output:", stdout)
    print("Error:", stderr)
