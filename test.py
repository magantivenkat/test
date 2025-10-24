import pyautogui
import time
from wakepy import keep

# print("Simulating mouse movement to keep system awake. Press Ctrl+C to stop.")
# try:
#     while True:
#         # Move the mouse slightly
#         # pyautogui.move(1, 1)
#         # pyautogui.move(-1, -1)
#         pyautogui.moveTo(500, 500, duration=2)
#         print("Mouse moved to keep system awake.")
#         time.sleep(60 * 1)  # Wait for 5 minutes
# except KeyboardInterrupt:
#     print("Script stopped. System sleep can resume.")



print("Screen will be kept on and unlocked. Press Ctrl+C to stop.")
try:
    with keep.presenting():
        # The system will not lock or go to sleep while this block runs.
        while True:
            time.sleep(60)  # Keep the script running
except KeyboardInterrupt:
    print("Script stopped. Screen lock is re-enabled.")