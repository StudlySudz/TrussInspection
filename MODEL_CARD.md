
# Truss Plate Inspection — Model Card

## Model Overview

The Roof Truss V2 model is a custom-trained object
detection model designed to identify installed and
missing metal connector plates on wooden roof trusses.

The model is part of the Truss Plate Inspection System.

## Model Information

| Property | Value |
|---|---|
| Model name | Roof Truss V2 |
| Model filename | roof_truss_v2.pt |
| Base model | YOLO11n |
| Framework | Ultralytics |
| Model type | Object detection |
| Training date | December 9, 2026 |
| File size | 5,513,114 bytes |
| Detection classes | 2 |
| Development status | Experimental prototype |

## Detection Classes

| Class ID | Class Name | Description |
|---|---|---|
| 0 | plate_installed | Joint with an installed connector plate |
| 1 | plate_missing | Joint with a missing connector plate |

## Training Dataset

The model was trained using custom images of wooden
roof trusses annotated using CVAT.

| Dataset Split | Images | Installed | Missing |
|---|---:|---:|---:|
| Training | 96 | 94 | 54 |
| Validation | 27 | 33 | 10 |
| Testing | 14 | 55 | 3 |
| Total | 137 | 182 | 67 |

Total annotated joints: 249

## Training Configuration

| Setting | Value |
|---|---|
| Base weights | yolo11n.pt |
| Maximum epochs | 100 |
| Completed epochs | 83 |
| Best epoch | 58 |
| Training image size | 640 |
| Batch size | 16 |
| Workers | 4 |
| Early stopping patience | 25 |
| Training duration | Approximately 3 minutes 47 seconds |
| Training device | NVIDIA GPU |

## Training Environment

- Operating system: Windows
- Python: 3.11.9
- Ultralytics: 8.4.230
- PyTorch: 2.11.0+cu128
- GPU: NVIDIA GeForce RTX 3080 Laptop GPU
- GPU memory: 16 GB
- System memory: 16 GB
- Processor: Intel Core i7-11800H

## Validation Performance

The following metrics were recorded during validation
of the Roof Truss V2 model.

| Class | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|
| All classes | 0.871 | 0.759 | 0.822 | 0.371 |
| plate_installed | 0.932 | 0.818 | 0.884 | 0.439 |
| plate_missing | 0.810 | 0.700 | 0.760 | 0.303 |

These results are preliminary and are based on a
limited validation dataset.

## Initial Testing Results

During visual testing of the 14 test images, the model
successfully detected all three annotated missing
connector plates.

However, the number of missing plates in the test
dataset is too small to establish reliable production
accuracy.

The model also demonstrated occasional false positives
and missed detections.

## Live Inspection Configuration

| Setting | Value |
|---|---|
| Camera resolution | 1920 x 1080 |
| Requested camera FPS | 30 |
| Inference image size | 1280 |
| Confidence threshold | 0.25 |
| Device selection | Automatic |

Live inspection settings can be modified in config.yaml.

## Intended Use

- Experimental roof truss inspection.
- Detection of installed connector plates.
- Detection of missing connector plates.
- Research and development.
- Software development and peer review.
- Evaluation of automated quality control systems.

## Known Limitations

- Limited training dataset.
- Limited examples of missing connector plates.
- Reduced detection accuracy at greater distances.
- Reduced accuracy under poor lighting conditions.
- Potential obstruction from conveyor rollers.
- Potential false positives from visually similar objects.
- Limited camera angle diversity.
- Dataset independence between splits has not been
  fully verified.
- No validated connector plate placement inspection.
- No validated connector plate size inspection.
- No validated floor truss inspection capability.
- Production inspection accuracy has not been established.

## Safety and Production Use

This model is an experimental prototype and must not
be used as the sole method of structural quality
control.

Existing manual inspection procedures must remain
in place until the system has been properly validated.

The absence of a detected missing plate does not
guarantee that every required connector plate is
installed.

The model is not a safety-rated machine control system.

## Future Development

- Expand the training dataset.
- Improve missing plate detection.
- Improve detection at greater distances.
- Collect images from both production tables.
- Support multiple inspection cameras.
- Improve inspection lighting.
- Evaluate larger YOLO model architectures.
- Evaluate higher training image resolutions.
- Implement connector plate placement inspection.
- Implement connector plate size inspection.
- Expand support to floor trusses.
- Validate production inspection accuracy.
- Develop controlled production equipment integration.

## File Integrity

Filename:

    roof_truss_v2.pt

SHA256 checksum:

    0D4514182EC08A80ABC0919ECFA82B4B4C988A13728B7F60DBCEF6BFF69242BA

The distributed model should match this checksum.

## Licensing

The trained model weights (`roof_truss_v2.pt`) are
distributed under the GNU Affero General Public
License v3.0 (AGPL-3.0).

This model was developed using Ultralytics YOLO11n
pretrained weights and the Ultralytics training framework.

### Upstream Components

- Framework: Ultralytics
- Framework version: 8.4.230
- Base model: YOLO11n
- Base model file: `yolo11n.pt`
- Upstream license: AGPL-3.0
- Upstream repository: https://github.com/ultralytics/ultralytics
- Licensing information: https://www.ultralytics.com/license

### Copyright and Ownership

Distribution of the trained model has been authorized
by the applicable rights holder(s).

Formal copyright ownership and intellectual property
assignment documentation are currently under review.

Third-party copyright notices and applicable licensing
obligations remain in effect.

### Source Availability

The application source code, model training scripts,
configuration files, dependency information, and training
dataset are made available alongside the trained model.

See `LICENSE` and `THIRD_PARTY_NOTICES.md` for
additional licensing information.