
# Truss Plate Inspection — Dataset Card

## Dataset Overview

The Roof Truss Inspection Dataset is a custom
image dataset developed for training and evaluating
artificial intelligence models that detect installed
and missing metal connector plates on wooden roof
trusses.

## Dataset Information

| Property | Value |
|---|---|
| Dataset name | Roof Truss Inspection Dataset |
| Dataset version | 1.0 |
| Total images | 137 |
| Total annotations | 249 |
| Detection classes | 2 |
| Annotation tool | CVAT |
| Annotation format | Ultralytics YOLO Detection |
| Annotation type | Bounding boxes |
| Development status | Experimental |

## Detection Classes

| Class ID | Class Name | Description |
|---|---|---|
| 0 | plate_installed | Joint with an installed connector plate |
| 1 | plate_missing | Joint with a missing connector plate |

## Dataset Distribution

| Dataset Split | Images | Installed | Missing | Total Annotations |
|---|---:|---:|---:|---:|
| Training | 96 | 94 | 54 | 148 |
| Validation | 27 | 33 | 10 | 43 |
| Testing | 14 | 55 | 3 | 58 |
| Total | 137 | 182 | 67 | 249 |

The dataset was divided using an approximately
70/20/10 training, validation, and testing split.

The original dataset splits are preserved to support
reproducibility of the Roof Truss V2 model.

## Dataset Structure

    training_dataset/
    ├── data.yaml
    ├── images/
    │   ├── train/
    │   ├── val/
    │   └── test/
    └── labels/
        ├── train/
        ├── val/
        └── test/

Each image has a corresponding annotation file
with the same filename stem.

## Annotation Format

Annotations use the standard YOLO object detection
format:

    class_id x_center y_center width height

Each line represents one annotated object.

Bounding box coordinates are normalized relative
to the image dimensions.

Class IDs correspond to the detection classes
defined in data.yaml.

## Dataset Configuration

The portable dataset configuration is stored in
training_dataset/data.yaml.

The training script automatically generates a
local runtime configuration based on the dataset
location.

Users do not need to manually configure absolute
file paths when using train_model.py.

## Dataset Installation

Extract the distributed dataset archive into the
main TrussInspection project directory.

The resulting folder should be:

    TrussInspection/training_dataset/

Do not create an additional nested
training_dataset folder.

## Dataset Verification

After installing the dataset, run:

    python verify_dataset.py

The verification script checks:

- Image and annotation file counts.
- Missing annotation files.
- Missing corresponding images.
- Duplicate image filename stems within each split.
- Invalid class IDs.
- Incorrect annotation formatting.
- Invalid normalized coordinate values.
- Annotation totals for each detection class.

The original dataset passed these automated checks.

Automated verification does not guarantee visual
annotation accuracy or dataset independence.

## Training

To train a new model using the dataset, run:

    python train_model.py

Training settings are defined in config.yaml.

The original dataset was used to train the
Roof Truss V2 model.

See MODEL_CARD.md for additional information
about the trained model and its performance.

## Testing

To test the existing trained model against the
test images, run:

    python test_model.py

The trained model must be installed separately
in the models directory.

## Intended Use

- AI model training.
- Object detection research.
- Roof truss connector plate inspection development.
- Software testing and peer review.
- Experimental manufacturing quality control.
- Evaluation of model performance.

## Known Limitations

- Relatively small dataset.
- Uneven distribution of detection classes.
- Only three missing plate annotations in the
  testing dataset.
- Limited camera angle diversity.
- Limited lighting condition diversity.
- Limited examples of distant connector plates.
- Limited examples of conveyor obstructions.
- Independence of physical trusses between dataset
  splits has not been fully verified.
- Visual annotation accuracy has not been
  independently audited.
- Floor trusses are not currently supported.
- Connector plate placement and size are not
  currently evaluated.

## Future Dataset Development

- Collect additional images from both production
  tables.
- Collect images from multiple camera positions.
- Increase missing connector plate examples.
- Improve lighting condition diversity.
- Include additional truss designs.
- Include additional connector plate sizes.
- Collect more distant connector plate examples.
- Include representative background images.
- Group images by physical truss before splitting.
- Expand the independent testing dataset.
- Improve annotation quality and consistency.
- Expand support to floor trusses.

## Safety and Production Use

This dataset is intended for experimental
development and evaluation.

Models trained using this dataset must not be
considered production-ready without additional
validation.

Existing manual quality control procedures must
remain in place until the inspection system has
been properly validated.

## Metadata Sanitization

The distributed dataset has been sanitized to reduce the
exposure of sensitive image metadata.

- GPS metadata was removed.
- Original image dimensions were preserved.
- Original image orientation was preserved.
- Original ICC color profiles were preserved.
- Decoded image pixels were verified to be unchanged.
- All 137 annotation files were verified to be unchanged.
- Original filenames and dataset splits were preserved.

The original dataset remains unchanged.

The sanitized distribution archive is 621.56 MiB.

## Licensing

The original images and annotations contained in
Truss Plate Inspection Dataset v1.0 are distributed
under the Creative Commons Attribution 4.0
International license (CC BY 4.0).

License identifier: CC-BY-4.0

Full license terms:
https://creativecommons.org/licenses/by/4.0/legalcode

### Permitted Use

Subject to the license terms, users may:

- Use the dataset for personal and commercial purposes.
- Conduct research and development.
- Train and evaluate machine learning models.
- Modify and expand the dataset.
- Redistribute original or modified dataset content.

Appropriate attribution must be provided, a link to
the license must be included, and any modifications
must be indicated when sharing the licensed material.

### Attribution

Suggested attribution:

Truss Plate Inspection Dataset v1.0
Truss Plate Inspection Project
https://github.com/StudlySudz/TrussInspection
Licensed under CC BY 4.0.

### Copyright and Ownership

Formal copyright ownership and intellectual property
assignment documentation are currently under review.

Distribution under this license is authorized by
the applicable rights holder(s).

The pending ownership documentation does not alter
the rights granted under this license.

### Separate Software and Model Licensing

This dataset license applies to the original images
and annotations distributed with Dataset v1.0.

The application source code and distributed trained
model weights are separately licensed under AGPL-3.0.

### Future Dataset Releases

Future dataset releases may contain newly collected
images and annotations distributed under different
licensing terms.

Any future licensing changes will not revoke the
CC BY 4.0 rights granted for Dataset v1.0.

## Version History

### Version 1.0

- Initial dataset containing 137 images.
- 249 annotated connector plate joints.
- Two object detection classes.
- Training, validation, and testing splits.
- Used to train the Roof Truss V2 model.
- Passed automated dataset verification.
