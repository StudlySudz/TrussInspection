# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from ultralytics import YOLO
import torch
from config_loader import load_config, get_path, get_device

if __name__ == "__main__":
    # Load configuration
    config = load_config()
    camera_config = config["camera"]
    diagnostic_config = config["diagnostics"]

    # Check GPU availability
    print("CUDA Available:", torch.cuda.is_available())

    # Select processing device
    device = get_device(diagnostic_config["device"])
    print(f"Using device: {device}")

    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))

    # Load diagnostic model
    model_path = get_path(diagnostic_config["model"])
    model = YOLO(str(model_path))

    # Run live detection
    model.predict(
        source=camera_config["index"],
        show=True,
        device=device,
        conf=diagnostic_config["confidence"],
        imgsz=diagnostic_config["image_size"]
    )
