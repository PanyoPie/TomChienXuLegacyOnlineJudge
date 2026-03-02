import threading
import subprocess

def run_subprocess():
  global process
  process = subprocess.Popen(["python", "another_script.py"])
  process.wait()  # Wait for the subprocess to complete

# Create a new thread
thread = threading.Thread(target=run_subprocess)

# Start the thread
thread.start()

# Wait for the thread to finish or time out after 5 seconds
thread.join(timeout=5)

# Check if the thread is still alive
if thread.is_alive():
    print("Thread timeout reached - terminating subprocess")
    process.terminate()
    thread.join()  # Wait for the thread to completely finish after stopping

print("Script finished")
