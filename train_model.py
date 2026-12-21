# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from ultralytics import YOLO
from config_loader import load_config, get_path, get_device
import yaml

if __name__ == "__main__":

    # Load configuration
    config = load_config()
    training_config = config["training"]

    # Locate project files
    dataset_path = get_path(training_config["dataset"])
    model_path = get_path(training_config["base_model"])
    runs_folder = get_path(training_config["output_folder"])

    # Check that the dataset exists
    if not dataset_path.is_file():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    # Load dataset configuration
    with open(dataset_path, "r", encoding="utf-8") as file:
        dataset_config = yaml.safe_load(file)

    # Update dataset location for this computer
    dataset_config["path"] = dataset_path.parent.as_posix()

    runtime_path = dataset_path.parent / "data_runtime.yaml"

    with open(runtime_path, "w", encoding="utf-8") as file:
        yaml.safe_dump(dataset_config, file, sort_keys=False)

    # Select processing device
    device = get_device(training_config["device"])

    print(f"Using device: {device}")

    # Load base model
    model = YOLO(str(model_path))

    # Train model
    model.train(
        data=str(runtime_path),
        epochs=training_config["epochs"],
        imgsz=training_config["image_size"],
        batch=training_config["batch_size"],
        device=device,
        workers=training_config["workers"],
        patience=training_config["patience"],
        project=str(runs_folder),
        name=training_config["run_name"]
    )
