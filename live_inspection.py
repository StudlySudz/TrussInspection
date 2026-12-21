# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from ultralytics import YOLO
import cv2
from config_loader import load_config, get_path, get_device

if __name__ == "__main__":

    # Load configuration
    config = load_config()

    camera_config = config["camera"]
    inspection_config = config["inspection"]

    # Locate and load the AI model
    model_path = get_path(inspection_config["model"])

    if not model_path.is_file():
        raise FileNotFoundError(f"Model not found: {model_path}")

    model = YOLO(str(model_path))

    # Select processing device
    device = get_device(inspection_config["device"])

    print(f"Using device: {device}")

    # Open camera
    camera = cv2.VideoCapture(camera_config["index"])

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, camera_config["width"])
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, camera_config["height"])
    camera.set(cv2.CAP_PROP_FPS, camera_config["fps"])

    if not camera.isOpened():
        raise RuntimeError("Unable to open camera")

    # Main inspection loop
    try:
        while camera.isOpened():

            success, frame = camera.read()

            if not success:
                print("Unable to capture frame")
                break

            results = model.predict(
                source=frame,
                imgsz=inspection_config["image_size"],
                conf=inspection_config["confidence"],
                device=device,
                verbose=False
            )

            annotated_frame = results[0].plot()

            cv2.imshow("Truss Plate Inspection", annotated_frame)

            key = cv2.waitKey(1) & 0xFF

            # Close with Escape
            if key == 27:
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()
