# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from ultralytics import YOLO
from config_loader import load_config, get_path, get_device

if __name__ == "__main__":
    # Load configuration
    config = load_config()
    inspection_config = config["inspection"]
    testing_config = config["testing"]

    # Locate project files
    model_path = get_path(inspection_config["model"])
    test_folder = get_path(testing_config["image_folder"])
    prediction_folder = get_path(testing_config["output_folder"])

    # Check that required files exist
    if not model_path.is_file():
        raise FileNotFoundError(f"Model not found: {model_path}")

    if not test_folder.is_dir():
        raise FileNotFoundError(f"Test folder not found: {test_folder}")

    # Select processing device
    device = get_device(inspection_config["device"])
    print(f"Using device: {device}")

    # Load trained model
    model = YOLO(str(model_path))

    # Test model
    model.predict(
        source=str(test_folder),
        imgsz=testing_config["image_size"],
        conf=testing_config["confidence"],
        device=device,
        save=True,
        show=False,
        project=str(prediction_folder),
        name=testing_config["run_name"]
    )
