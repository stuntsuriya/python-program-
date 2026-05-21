import os
import sys
import time

print("Program started")

# Example condition
restart = True

if restart:
    print("Restarting...")
    time.sleep(2)

    python = sys.executable
    os.execl(python, python, *sys.argv)
