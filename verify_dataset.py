# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.

from pathlib import Path
from config_loader import load_config, get_path

config = load_config()

dataset_path = get_path(
    config["training"]["dataset"]
).parent

groups = ["train", "val", "test"]

extensions = [
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
]

class_names = {
    0: "plate_installed",
    1: "plate_missing"
}

errors = []
total_images = 0
total_labels = 0

total_classes = {
    0: 0,
    1: 0
}

print("Verifying training dataset...")
print(f"Dataset: {dataset_path}")
print()

for group in groups:

    image_folder = dataset_path / "images" / group
    label_folder = dataset_path / "labels" / group

    if not image_folder.is_dir():
        errors.append(f"Missing folder: {image_folder}")
        continue

    if not label_folder.is_dir():
        errors.append(f"Missing folder: {label_folder}")
        continue

    images = [
        file for file in image_folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in extensions
    ]

    labels = list(label_folder.glob("*.txt"))

    image_names = {image.stem for image in images}
    label_names = {label.stem for label in labels}

    class_counts = {
        0: 0,
        1: 0
    }

    if len(image_names) != len(images):
        errors.append(
            f"{group}: Duplicate image stems found"
        )

    for name in sorted(image_names - label_names):
        errors.append(
            f"{group}: Missing annotation for {name}"
        )

    for name in sorted(label_names - image_names):
        errors.append(
            f"{group}: Missing image for {name}"
        )

    for label in labels:

        lines = label.read_text().splitlines()

        for line_number, line in enumerate(lines, 1):

            if not line.strip():
                continue

            values = line.split()

            location = (
                f"{group}/{label.name}, "
                f"line {line_number}"
            )

            if len(values) != 5:
                errors.append(
                    f"{location}: Invalid format"
                )
                continue

            try:
                class_id = int(values[0])

                x, y, width, height = map(
                    float, values[1:]
                )

            except ValueError:
                errors.append(
                    f"{location}: Invalid number"
                )
                continue

            if class_id not in class_names:
                errors.append(
                    f"{location}: Invalid class ID"
                )
                continue

            if not (
                0 <= x <= 1
                and 0 <= y <= 1
                and 0 < width <= 1
                and 0 < height <= 1
            ):
                errors.append(
                    f"{location}: Invalid coordinates"
                )
                continue

            class_counts[class_id] += 1

    total_images += len(images)
    total_labels += len(labels)

    for class_id in class_names:
        total_classes[class_id] += class_counts[class_id]

    print(f"{group.upper()}")
    print(f"  Images: {len(images)}")
    print(f"  Annotation files: {len(labels)}")
    print(f"  Installed plates: {class_counts[0]}")
    print(f"  Missing plates: {class_counts[1]}")
    print()

print("DATASET TOTALS")
print(f"  Images: {total_images}")
print(f"  Annotation files: {total_labels}")
print(f"  Installed plates: {total_classes[0]}")
print(f"  Missing plates: {total_classes[1]}")
print(f"  Total joints: {sum(total_classes.values())}")
print()

if errors:

    print(f"Verification failed: {len(errors)} errors")

    for error in errors:
        print(f"  - {error}")

    raise SystemExit(1)

else:

    print("Dataset verification passed!")
    print("No errors found.")