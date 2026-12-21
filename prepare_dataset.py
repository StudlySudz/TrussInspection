# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from pathlib import Path
import shutil
import random
import yaml

# Project directories
project = Path(__file__).resolve().parent
source = project / "dataset"
destination = project / "training_dataset"

# Original CVAT folders
image_folder = source / "images" / "train"
label_folder = source / "labels" / "train"

# Find all pictures
extensions = [
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
]

images = sorted([
    file for file in image_folder.iterdir()
    if file.is_file()
    and file.suffix.lower() in extensions
])

if not images:
    raise RuntimeError(
        "No images found in dataset/images/train"
    )

# Check that every picture has an annotation file
for image in images:
    label = label_folder / (image.stem + ".txt")

    if not label.exists():
        raise RuntimeError(
            f"Missing annotation file: {label.name}"
        )

# Randomize the pictures
random.seed(42)
random.shuffle(images)

# Divide the pictures into groups
total = len(images)
train_count = round(total * 0.70)
val_count = round(total * 0.20)

groups = {
    "train": images[:train_count],
    "val": images[train_count:train_count + val_count],
    "test": images[train_count + val_count:]
}

# Prevent accidentally mixing old and new datasets
if destination.exists():
    raise RuntimeError(
        "training_dataset already exists"
    )

# Create folders and copy files
for group, files in groups.items():

    image_destination = destination / "images" / group
    label_destination = destination / "labels" / group

    image_destination.mkdir(
        parents=True,
        exist_ok=True
    )

    label_destination.mkdir(
        parents=True,
        exist_ok=True
    )

    class_counts = {0: 0, 1: 0}

    for image in files:

        shutil.copy2(
            image,
            image_destination / image.name
        )

        label = label_folder / (image.stem + ".txt")

        shutil.copy2(
            label,
            label_destination / label.name
        )

        for line in label.read_text().splitlines():
            if line.strip():
                class_id = int(line.split()[0])
                class_counts[class_id] += 1

    print(f"{group}: {len(files)} images")
    print(f"  Installed plates: {class_counts[0]}")
    print(f"  Missing plates: {class_counts[1]}")

# Create the portable YOLO configuration
config = {
    "path": ".",
    "train": "images/train",
    "val": "images/val",
    "test": "images/test",
    "names": {
        0: "plate_installed",
        1: "plate_missing"
    }
}

# Automatically generate data.yaml
with open(
    destination / "data.yaml",
    "w",
    encoding="utf-8"
) as file:
    yaml.safe_dump(config, file, sort_keys=False)

print()
print("Dataset preparation complete!")
print(f"Total images: {total}")
