# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.

import cv2
import time
from datetime import datetime
from config_loader import load_config, get_path

# Load configuration
config = load_config()

camera_config = config["camera"]
collection_config = config["collection"]

# Collection settings
table_number = collection_config["table_number"]
camera_number = collection_config["camera_number"]
camera_index = camera_config["index"]
capture_interval = collection_config["capture_interval"]

# Create the image storage folder
save_folder = (
    get_path(collection_config["output_folder"])
    / f"table_{table_number}"
    / f"camera_{camera_number}"
)

save_folder.mkdir(parents=True, exist_ok=True)

# Open the Camera
camera = cv2.VideoCapture(camera_index)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, camera_config["width"])
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, camera_config["height"])
camera.set(cv2.CAP_PROP_FPS, camera_config["fps"])

if not camera.isOpened():
    raise RuntimeError("Unable to open camera")

# Collection variables
automatic_capture = False
image_count = 0
last_capture = 0.0

#Save an image
def save_image(frame):

    global image_count

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    filename = (
        f"table_{table_number}_"
        f"camera_{camera_number}_"
        f"{timestamp}.jpg"
    )
    file_path = save_folder / filename

    saved = cv2.imwrite(
        str(file_path),
        frame,
        [cv2.IMWRITE_JPEG_QUALITY, collection_config["jpeg_quality"]]
    )

    if saved:
        image_count += 1
        print(f"Saved image {image_count}: {filename}")
    else:
        print("Failed to save image")

# Main camera loop
while camera.isOpened():

    success, frame = camera.read()

    if not success:
        print("Unable to capture frame")
        break

    current_time = time.monotonic()

    # Automatic image capture
    if automatic_capture:

        if current_time - last_capture >= capture_interval:
            save_image(frame)
            last_capture = current_time

    # Create a sparate preview image
    preview = frame.copy()

    if automatic_capture:
        status = "Recording"
        color = (0, 255, 0)
    else:
        status = "Paused"
        color = (0, 0, 255)

    # Display collection imformation
    cv2.putText(
        preview,
        f"Status: {status}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.putText(
        preview,
        f"Images Saved: {image_count}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        preview,
        f"Interval: {capture_interval:.1f} seconds",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.imshow("Training Image Collection", preview)

    key = cv2.waitKey(1) & 0xFF

    # Manual image capture
    if key == ord(" "):
        save_image(frame)
        last_capture = time.monotonic()

    # Toggle automatic capture
    elif key == ord("a"):
        automatic_capture = not automatic_capture

    # Increase or decrease capture inteval
    elif key == ord("-"):
        capture_interval = max(0.5, capture_interval - 0.5)

    elif key == ord("+"):
        capture_interval = max(.5, capture_interval + 0.5)

    # Quit Program
    elif key == 27:
        break

camera.release()
cv2.destroyAllWindows()

print(f"Collection complete. {image_count} images saved.")
