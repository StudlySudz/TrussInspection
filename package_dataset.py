# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.


from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from config_loader import get_path

#release and sannitise dataset paths
release_folder = get_path("release_assets")
dataset_path = release_folder / "training_dataset"

release_folder.mkdir(
    parents=True,
    exist_ok=True
)

zip_path = release_folder / "training_dataset_v1.zip"

extensions = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
}

files = [
    dataset_path / "data.yaml",
    dataset_path / "DATASET_LICENSE.txt",
    dataset_path / "DATASET_CARD.md"
]


# Collect images and annotations
for group in ["train", "val", "test"]:

    image_folder = dataset_path / "images" / group
    label_folder = dataset_path / "labels" / group

    files.extend(
        file for file in image_folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in extensions
    )

    files.extend(label_folder.glob("*.txt"))

# Prevent accidentally overwriting a release
if zip_path.exists():
    raise FileExistsError(
        f"Archive already exists: {zip_path}"
    )

print("Packaging training dataset...")
print(f"Files to package: {len(files)}")

with ZipFile(zip_path, "w", ZIP_DEFLATED) as archive:

    for index, file in enumerate(files, 1):

        archive_path = (
            Path("training_dataset")
            / file.relative_to(dataset_path)
        )

        archive.write(file, archive_path)

        print(f"[{index}/{len(files)}] {file.name}")

size = zip_path.stat().st_size / (1024 ** 2)

print()
print("Dataset packaging complete!")
print(f"Archive: {zip_path}")
print(f"Archive size: {size:.2f} MB")
