# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


import cv2
from config_loader import load_config

if __name__ == "__main__":
    # Load camera configuration
    config = load_config()
    camera_config = config["camera"]

    # Open camera
    cap = cv2.VideoCapture(camera_config["index"])

    try:
        if not cap.isOpened():
            raise RuntimeError("Unable to open camera")

        # Display default camera resolution
        print("Default Width:", cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        print("Default Height:", cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # Apply camera settings
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, camera_config["width"])
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, camera_config["height"])
        cap.set(cv2.CAP_PROP_FPS, camera_config["fps"])

        # Test camera
        success, frame = cap.read()

        if not success:
            raise RuntimeError("Unable to read camera frame")

        # Display actual camera settings
        print("Camera working successfully")
        print("Actual Width:", frame.shape[1])
        print("Actual Height:", frame.shape[0])
        print("Reported FPS:", cap.get(cv2.CAP_PROP_FPS))

    finally:
        cap.release()
