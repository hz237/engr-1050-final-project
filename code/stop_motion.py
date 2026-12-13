import os

"""
ENGR 1050 Final Project
Stop-Motion Capture System

Captures sequential photographs using a GPIO pushbutton.

Adapted from the Raspberry Pi Foundation's Push Button Stop Motion:
https://projects.raspberrypi.org/en/projects/push-button-stop-motion/0

Modifications include software debouncing, press-and-release 
detection, automatic directory creation, filename collision
handling, and resource cleanup.

Source tutorial: CC BY-SA 4.0.
"""

# Configure the X11-compatible Qt backend for camera preview.
os.environ["QT_QPA_PLATFORM"] = "xcb"

from gpiozero import Button
from picamzero import Camera

folder = os.path.expanduser("~/stopmotion")
os.makedirs(folder, exist_ok=True)

cam = Camera()
button = Button(17, bounce_time=0.1)
frame = 0
cam.start_preview()
print("Ready, press button to capture frame")

try:
    while True:
        button.wait_for_press()
        filename = f"{folder}/frame{frame:04d}.jpg"
        while os.path.exists(filename):
            frame += 1
            filename = f"{folder}/frame{frame:04d}.jpg"
        cam.take_photo(filename)
        print(f"Captured {filename}")
        frame += 1
        button.wait_for_release()
except KeyboardInterrupt:
    pass
finally:
    cam.stop_preview()
    button.close()
