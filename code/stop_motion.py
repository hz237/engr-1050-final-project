import os

# Use the desktop preview backend shown in the Raspberry Pi screenshots.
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
