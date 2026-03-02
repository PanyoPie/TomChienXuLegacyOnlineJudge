import subprocess

# Replace 'script.py' with the name of the Python script you want to run
script_path = 'a.py'

# Using popen to run the script with UTF-8 encoding
process = subprocess.Popen(['python', script_path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding='utf-8', universal_newlines=True)

# Wait for the process to finish and get the output
stdout, stderr = process.communicate()

# Print the output
print("stdout:", stdout)
print("stderr:", stderr)
