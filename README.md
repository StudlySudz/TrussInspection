# Truss Plate Inspection System

## Project Overview

The Truss Plate Inspection System is an AI-powered
computer vision project designed to assist with
quality control in truss manufacturing.

The system uses Python, OpenCV, PyTorch, and
Ultralytics YOLO to analyze camera images and
identify truss connector plates.

The primary goal is to detect present and missing
connector plates on wooden roof trusses. Future
development may include plate placement inspection
and support for floor trusses.

## Current Features

- Real-time camera inspection
- Custom-trained YOLO object detection model
- Visual detection boxes and confidence scores
- Manual and automatic image collection
- Custom dataset preparation
- Custom model training
- Batch image testing
- Configurable camera settings
- Configurable detection settings
- NVIDIA GPU acceleration
- Automatic CPU fallback
- Centralized YAML configuration
- Camera and detection diagnostic tools

## Project Status

This project is currently under active development
and is intended for testing, evaluation, and
peer review.

The system has not yet been validated for
production-level quality control and should not
replace existing manual inspection procedures.

## System Requirements

### Hardware

Recommended hardware:

- 64-bit Intel or AMD processor
- 16 GB of system RAM or more
- NVIDIA CUDA-compatible graphics card
- 8 GB of GPU VRAM or more for model training
- OpenCV-compatible camera for live inspection
- 1080p camera or higher recommended
- SSD storage recommended
- Sufficient storage for images, datasets, and models

An NVIDIA graphics card is recommended for faster
model training and real-time detection.

The software supports automatic CPU fallback,
although performance may be significantly slower.

### Software

- Windows 10 or Windows 11 (64-bit)
- Python 3.11
- Git
- pip
- Python virtual environment (venv)
- NVIDIA graphics drivers for GPU acceleration

Visual Studio Code is recommended for development
but is not required to run the software.

### Python Dependencies

- Ultralytics YOLO
- PyTorch
- Torchvision
- OpenCV
- NumPy
- PyYAML

Installation instructions are provided in the
Installation section below.

### Tested Development Environment

The project has been developed and tested using:

| Component | Specification |
| --- | --- |
| Operating System | Windows |
| Processor | Intel Core i7-11800H |
| System RAM | 16 GB |
| Graphics Card | NVIDIA RTX 3080 Laptop GPU |
| GPU VRAM | 16 GB |
| Python | 3.11.9 |
| PyTorch | 2.11.0 |
| CUDA Build | 12.8 |
| Ultralytics | 8.4.230 |

Minimum hardware requirements have not yet been
established. CPU-only installation and performance
have not yet been independently validated.

## Installation

These instructions are intended for Windows
computers using PowerShell.

### 1. Install Required Software

Download and install the following software:

- Python 3.11: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads
- Visual Studio Code (optional): https://code.visualstudio.com/

For NVIDIA GPU acceleration, install compatible
NVIDIA graphics drivers:

https://www.nvidia.com/Download/index.aspx

### 2. Download the Repository

Open PowerShell and clone the GitHub repository.


```powershell
git clone <https://github.com/StudlySudz/TrussInspection.git> TrussInspection

cd TrussInspection
```

Access to the private repository is required.

### 3. Create a Python Virtual Environment

```powershell
py -3.11 -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

The PowerShell terminal should now display
(venv) before the current directory.

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

### 4. Install PyTorch

Choose ONE of the following installation options
based on your computer's hardware.

#### Option A: NVIDIA GPU Installation (Recommended)

For computers with a compatible NVIDIA GPU
and graphics driver:

```powershell
python -m pip install torch==2.11.0 torchvision --index-url https://download.pytorch.org/whl/cu128
```

This installs PyTorch with CUDA 12.8 support.

#### Option B: CPU-Only Installation

For computers without a compatible NVIDIA GPU:

```powershell
python -m pip install torch==2.11.0 torchvision --index-url https://download.pytorch.org/whl/cpu
```

CPU-only operation may result in significantly
slower detection and model training.

### 5. Install Remaining Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Verify the Installation

Check for dependency conflicts:

```powershell
python -m pip check
```

Expected result:

```text
No broken requirements found.
```

Verify that the required Python libraries
can be imported:

```powershell
python -c "import ultralytics, torch, torchvision, cv2, yaml, numpy; print('All imports successful')"
```

Expected result:

```text
All imports successful
```

### 7. Verify GPU Acceleration

```powershell
python -c "import torch; print(torch.cuda.is_available())"
```

Expected results:

- True: CUDA GPU acceleration is available.
- False: CUDA GPU acceleration is unavailable.

For GPU installations, verify the detected GPU:

```powershell
python -c "import torch; print(torch.cuda.get_device_name(0))"
```

Only run the GPU name command if CUDA is available.

### 8. Obtain the Trained Model

The trained model and training dataset are distributed
seperately thorugh GitHub Releases.

Create the models directory if it does not exist:

```powershell
New-Item -ItemType Directory -Path models -Force
```

Obtain the model from the GitHub Release
and place it in the following location:

```text
models/roof_truss_v2.pt
```

### Release Assets

| File | Size | Description |
|---|---:|---|
| roof_truss_v2.pt | 5.26 MiB | Trained YOLO model |
| training_dataset_v1.zip | 621.57 MiB | Training, validation, and testing dataset |
| SHA256SUMS.txt | Less than 1 KB | File integrity checksums |

### Downloading Release Assets

1. Open the Releases section of this GitHub repository.
2. Select the appropriate release.
3. Download the required release assets.

The trained model is required for custom model inference.

The dataset is only required for dataset verification,
model training, and testing against the original test images.

### Installing the Trained Model

Create a folder named models in the main project
directory if it does not already exist.

Place roof_truss_v2.pt inside the models folder.

The resulting path should be:

    models/roof_truss_v2.pt

### Installing the Training Dataset

Extract training_dataset_v1.zip into the main
TrussInspection project directory.

The resulting directory structure should be:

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

After extraction, verify the dataset by running:

    python verify_dataset.py

### Verifying Download Integrity

Before installing the downloaded files, open
PowerShell in the download directory.

Verify the model:

    Get-FileHash roof_truss_v2.pt -Algorithm SHA256

Verify the dataset:

    Get-FileHash training_dataset_v1.zip -Algorithm SHA256

Compare the resulting hashes against the values
provided in SHA256SUMS.txt.

The hashes must match exactly, ignoring letter case.

If a checksum does not match, download the file again
before using it.

### Additional Documentation

- MODEL_CARD.md — Model information and performance.
- DATASET_CARD.md — Dataset information and limitations.
- THIRD_PARTY_NOTICES.md — Third-party software licenses.

### 9. Test the Camera

Connect a compatible camera and run:

```powershell
python check_camera.py
```

### 10. Test YOLO Detection

```powershell
python test_detector.py
```

The standard YOLO model may be downloaded
automatically on the first run.

Press Q to stop the program.

### Installation Validation Status

- NVIDIA GPU installation: Tested successfully.
- Camera diagnostics: Tested successfully.
- Standard YOLO detection: Tested successfully.
- Custom model live inspection: Tested successfully.
- Image collection: Tested successfully.
- Batch image prediction: Tested successfully.
- CPU-only installation: Pending validation.
- Fresh GitHub repository installation: Pending validation.

## Project Structure

```text
TrussInspection/
├── dataset/
├── models/
├── predictions/
├── raw_images/
├── runs/
├── training_dataset/
├── venv/
├── .gitignore
├── check_camera.py
├── collect_images.py
├── config.yaml
├── config_loader.py
├── live_inspection.py
├── prepare_dataset.py
├── README.md
├── requirements-cpu.txt
├── requirements-gpu.txt
├── requirements.txt
├── requirements_snapshot.txt
├── test_detector.py
├── test_model.py
├── train_model.py
└── yolo11n.pt
```

### Python Scripts

| File | Description |
| --- | --- |
| check_camera.py | Verifies camera resolution, frame rate, and connectivity. |
| collect_images.py | Captures images manually or automatically for training. |
| config_loader.py | Loads configuration settings and resolves file paths. |
| live_inspection.py | Performs real-time truss plate detection. |
| prepare_dataset.py | Organizes images and annotations into training, validation, and testing datasets. |
| test_detector.py | Tests standard YOLO detection and hardware compatibility. |
| test_model.py | Runs the custom model against saved test images. |
| train_model.py | Trains a custom YOLO object detection model. |

### Configuration and Installation Files

| File | Description |
| --- | --- |
| config.yaml | Centralized project configuration. |
| requirements.txt | Main Python package requirements. |
| requirements-cpu.txt | CPU-specific installation requirements. |
| requirements-gpu.txt | NVIDIA GPU-specific installation requirements. |
| requirements_snapshot.txt | Reference snapshot of the development environment. |
| .gitignore | Defines files and folders excluded from Git. |
| README.md | Project documentation and installation instructions. |

### Project Directories

| Directory | Description |
| --- | --- |
| dataset/ | Original exported and labeled dataset. |
| models/ | Custom-trained model weights. |
| predictions/ | Saved detection results. |
| raw_images/ | Original camera images collected for training. |
| runs/ | Model training results and checkpoints. |
| training_dataset/ | Prepared training, validation, and testing datasets. |
| venv/ | Local Python virtual environment. |

### Files Excluded from GitHub

The repository excludes the following:

- Python virtual environments
- Python cache files
- Raw camera images
- Training datasets
- Dataset backups
- Prediction results
- Training results
- Model weight files
- Local editor settings
- Environment variables and secrets

These files are either generated locally or must
be obtained separately.

The complete local project structure may therefore
differ from a fresh GitHub download.

## Configuration

All major project settings are managed through
the config.yaml file.

Users can modify these settings without editing
the Python source code.

### Camera Settings

| Setting | Default | Description |
| --- | --- | --- |
| index | 0 | Camera device number. |
| width | 1920 | Requested camera resolution width. |
| height | 1080 | Requested camera resolution height. |
| fps | 30 | Requested camera frames per second. |

Actual resolution and frame rate depend on the
connected camera and its supported settings.

### AI Inspection Settings

| Setting | Default | Description |
| --- | --- | --- |
| model | models/roof_truss_v2.pt | Path to the trained inspection model. |
| confidence | 0.25 | Minimum detection confidence. |
| image_size | 1280 | Image size used for AI detection. |
| device | auto | Automatically selects GPU or CPU. |

Increasing the image size may improve detection
of smaller or distant objects but requires more
processing power.

Lowering the confidence threshold may increase
detections but can also increase false positives.

### Image Collection Settings

| Setting | Default | Description |
| --- | --- | --- |
| table_number | 1 | Identifies the production table. |
| camera_number | 1 | Identifies the camera position. |
| truss_number | auto | Selects the next unused truss number across all table and camera folders |
| capture_interval | 1.0 | Seconds between automatic image captures. |
| jpeg_quality | 100 | JPEG image quality. |
| output_folder | raw_images | Location of collected images. |

### Model Training Settings

| Setting | Default | Description |
| --- | --- | --- |
| base_model | yolo11n.pt | Starting model for training. |
| dataset | training_dataset/data.yaml | Dataset configuration file. |
| epochs | 100 | Maximum number of training cycles. |
| image_size | 640 | Training image resolution. |
| batch_size | 16 | Number of images processed per batch. |
| workers | 4 | Number of data loading workers. |
| patience | 25 | Epochs without improvement before early stopping. |
| device | auto | Automatically selects GPU or CPU. |
| output_folder | runs | Location of training results. |
| run_name | roof_truss_v2 | Name of the training run. |

Increasing the batch size or image size may
increase GPU memory usage.

Increasing the number of workers may improve
data loading performance but uses additional
system resources.

### Model Testing Settings

| Setting | Default | Description |
| --- | --- | --- |
| image_folder | training_dataset/images/test | Location of test images. |
| image_size | 640 | Image size used during testing. |
| confidence | 0.25 | Minimum detection confidence. |
| output_folder | predictions | Location of prediction results. |
| run_name | roof_truss_v2 | Name of the prediction run. |

### Diagnostics Settings

| Setting | Default | Description |
| --- | --- | --- |
| model | yolo11n.pt | Standard YOLO diagnostic model. |
| confidence | 0.5 | Minimum detection confidence. |
| image_size | 640 | Diagnostic detection image size. |
| device | auto | Automatically selects GPU or CPU. |

### Device Selection

The device setting controls which hardware
is used for AI processing.

| Value | Description |
| --- | --- |
| auto | Automatically selects GPU when available, otherwise CPU. |
| cpu | Forces CPU processing. |
| 0 | Selects the first CUDA-compatible GPU. |

### Configuration Notes

- File paths are relative to the project folder.
- YAML indentation must be preserved.
- Use spaces instead of tabs.
- Restart the program after changing settings.
- Default settings are development settings and
  have not been validated for production use.

## Running the Programs

Before running any of the following programs,
open PowerShell in the project directory and
activate the Python virtual environment.

```powershell
.\venv\Scripts\Activate.ps1
```

### Camera Diagnostics

```powershell
python check_camera.py
```

Checks camera connectivity, resolution, and
frame rate.

### Standard YOLO Detection

```powershell
python test_detector.py
```

Tests standard YOLO object detection using
a connected camera.

Press Q to stop the program.

### Live Truss Inspection

```powershell
python live_inspection.py
```

Runs real-time truss plate detection using
the custom-trained model.

The model detects two classes:

- plate_installed
- plate_missing

Detection boxes and confidence scores are
displayed on the live camera preview.

Press Escape to close the program.

### Image Collection

```powershell
python collect_images.py
```

Captures and saves camera images for future
dataset development and model training.

The image collection program includes a resizable live camera
preview with semi-transparent capture information and keyboard
control overlays.

Operators can switch between Table 1 and Table 2 without
restarting the program. Switching tables pauses automatic
capture while preserving the current physical truss ID.

All interface overlays are displayed only in the preview.
Saved training images remain unaltered.

Keyboard controls:

| Key | Action |
| --- | --- |
| Spacebar | Capture a single image |
| a | Toggle automatic image collection |
| n | Advance to the next truss and pause automatic capture |
| t | Switch between Tables
| + | Increase capture interval |
| - | Decrease capture interval |
| Escape | Close the program |

Images are saved in the configured image
collection directory.

### Dataset Preparation

```powershell
python prepare_dataset.py
```

Prepares an annotated YOLO dataset by
organizing images and labels into training,
validation, and testing groups.

An annotated source dataset is required
before running this program.

### Model Training

```powershell
python train_model.py
```

Trains a custom YOLO detection model using
the prepared dataset.

Training parameters are managed through
config.yaml.

An NVIDIA GPU is recommended for training.

### Saved Image Testing

```powershell
python test_model.py
```

Loads the configured trained model and
performs object detection on saved test images.

Annotated prediction images are saved in
the configured prediction output directory.

A trained model and test images are required
before running this program.

## Model and Dataset Requirements

### Trained Inspection Model

The current custom-trained inspection model is:

```text
models/roof_truss_v2.pt
```

The model is based on the Ultralytics YOLO11 Nano
object detection architecture.

The trained model is required for:

- Live truss inspection
- Saved image testing

The model weights are not included directly in
the Git repository and must be obtained separately.

### Detection Classes

The current model uses two detection classes:

| Class ID | Class Name | Description |
| --- | --- | --- |
| 0 | plate_installed | A joint with a connector plate installed. |
| 1 | plate_missing | A joint where a required connector plate is missing. |

### Original Dataset

The original annotated dataset was created using CVAT
and exported in Ultralytics YOLO Detection format.

The initial dataset contains:

| Category | Count |
| --- | --- |
| Total images | 137 |
| Installed plate annotations | 182 |
| Missing plate annotations | 67 |
| Total annotations | 249 |

### Prepared Dataset Structure

The dataset preparation program organizes the
dataset into the following structure:

```text
training_dataset/
    images/
        train/
        val/
        test/
    labels/
        train/
        val/
        test/
    data.yaml
```

### Dataset Distribution

The initial dataset was divided using an
approximately 70/20/10 split.

| Dataset | Images | Installed | Missing |
| --- | --- | --- | --- |
| Training | 96 | 94 | 54 |
| Validation | 27 | 33 | 10 |
| Testing | 14 | 55 | 3 |
| Total | 137 | 182 | 67 |

### Dataset Configuration

The data.yaml file defines the dataset location,
image directories, and detection classes.

Example configuration:

```yaml
path: .
train: images/train
val: images/val
test: images/test
names:
  0: plate_installed
  1: plate_missing
```

The dataset preparation program generates the
dataset configuration using the local project path.

### Required Files by Program

| Program | Custom Model Required | Dataset Required |
| --- | --- | --- |
| check_camera.py | No | No |
| test_detector.py | No | No |
| live_inspection.py | Yes | No |
| collect_images.py | No | No |
| prepare_dataset.py | No | Yes |
| train_model.py | No | Yes |
| test_model.py | Yes | Test images only |

Standard pretrained YOLO weights may be downloaded
automatically when required.

### Dataset and Model Distribution

Production images, annotated datasets, and trained
model weights are maintained separately from the
Git repository.

Distribution requires appropriate company permission
and compliance with applicable software and model
licensing requirements.

### Dataset Limitations

The current dataset is an initial development dataset.

Additional training images are needed to improve
detection under different production conditions,
including:

- Different camera positions
- Different lighting conditions
- Different truss designs
- Partially obstructed connector plates
- Small or distant connector plates
- Missing connector plates

The initial test dataset contains only three missing
plate annotations and is insufficient to establish
production-level inspection accuracy.

Future datasets should keep images of the same
physical truss within a single dataset split to
reduce data leakage.

## Troubleshooting

### Python Is Not Recognized

Verify that Python is installed:

```powershell
py -3.11 --version
```

If Python is not recognized, verify that Python 3.11
is installed and restart the terminal.

### Virtual Environment Will Not Activate

If PowerShell prevents the activation script
from running, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

This execution policy change only applies to
the current PowerShell session.

### Missing Python Modules

If a ModuleNotFoundError occurs, verify that
the virtual environment is active.

Install the required dependencies:

```powershell
python -m pip install -r requirements.txt
```

Verify package compatibility:

```powershell
python -m pip check
```

### CUDA Is Not Available

Check whether PyTorch detects CUDA:

```powershell
python -c "import torch; print(torch.cuda.is_available())"
```

If the result is False:

- Verify that a compatible NVIDIA GPU is installed.
- Verify that NVIDIA graphics drivers are installed.
- Verify that the CUDA-enabled version of PyTorch
  is installed.
- Verify that the correct virtual environment is active.

Check the NVIDIA GPU and driver information:

```powershell
nvidia-smi
```

The system can automatically fall back to CPU
processing when device is set to auto.

### Camera Will Not Open

Run the camera diagnostic program:

```powershell
python check_camera.py
```

If the camera cannot be opened:

- Verify that the camera is connected.
- Close other programs using the camera.
- Verify Windows camera privacy permissions.
- Try a different USB port.
- Change the camera index in config.yaml.

Common camera index values are 0, 1, and 2.

### Incorrect Camera Resolution

Verify the camera width, height, and FPS
settings in config.yaml.

Run check_camera.py to verify the actual
resolution reported by the camera.

Some cameras may not support the requested
resolution or frame rate.

### Model File Not Found

Verify that the trained model exists:

```powershell
Test-Path models/roof_truss_v2.pt
```

Expected result:

```text
True
```

If the result is False, obtain the trained
model and place it in the correct directory.

Verify the model path under the inspection
section of config.yaml.

### Dataset Not Found

Verify that the dataset configuration exists:

```powershell
Test-Path training_dataset/data.yaml
```

If the result is False, obtain the prepared
dataset or run the dataset preparation program
using an annotated source dataset.

Verify the dataset path in config.yaml.

### Dataset Preparation Directory Already Exists

The dataset preparation program may prevent
overwriting an existing prepared dataset.

Back up or rename the existing training_dataset
directory before preparing a replacement dataset.

Do not delete existing datasets without
verifying that a backup is available.

### Incorrect Training Dataset

Verify that training_dataset/data.yaml points
to the correct image directories:

```yaml
train: images/train
val: images/val
test: images/test
```

Review the training output to verify that
the expected number of training and validation
images are being loaded.

### GPU Out of Memory

If model training exceeds available GPU memory,
try reducing the training batch size.

Example batch sizes:

- 16
- 8
- 4
- 2

Reducing the training image size may also
reduce GPU memory usage.

These settings are located under the training
section of config.yaml.

### Slow Detection Performance

Possible causes include:

- CPU processing instead of GPU processing
- High detection image resolution
- Limited GPU performance
- Other programs using system resources

Verify CUDA availability and the inspection
device setting.

Reducing the inspection image size may improve
performance but can reduce detection accuracy.

### Poor Detection Accuracy

Possible causes include:

- Insufficient training images
- Poor lighting
- Motion blur
- Obstructed connector plates
- Unfamiliar truss designs
- Small or distant connector plates

Possible improvements include:

- Collect additional representative training images.
- Improve lighting and camera positioning.
- Increase the detection image size.
- Evaluate different confidence thresholds.
- Retrain the model using an expanded dataset.

Lowering the confidence threshold may increase
false positive detections.

Failure to detect a missing plate does not
confirm that a truss has passed inspection.

### Configuration Errors

Verify that config.yaml uses:

- Correct indentation
- Spaces instead of tabs
- Correct setting names
- Valid file paths
- Appropriate setting values

Verify that the configuration can be loaded:

```powershell
python -c "from config_loader import load_config; print(load_config())"
```

### Reporting an Issue

When reporting a problem, include:

- The Python script being executed
- The complete error message
- Python version
- Operating system
- GPU model, if applicable
- Relevant configuration settings
- Steps required to reproduce the problem

Do not include confidential production images,
datasets, credentials, or company information
without appropriate authorization.

## Known Limitations

The Truss Plate Inspection System is currently
a development prototype and has not been
validated for production use.

### Detection Accuracy

The current model was trained using a limited
initial dataset.

Detection accuracy may be affected by:

- Poor lighting conditions
- Camera positioning
- Distance from the camera
- Motion blur
- Conveyor roller obstructions
- Unfamiliar truss designs
- Small or partially visible connector plates

Missing connector plates are currently more
difficult to detect at greater distances
from the camera.

### Inspection Coverage

The current live inspection program processes
a single camera feed.

Complete inspection coverage of a truss has
not yet been established.

Failure to detect a missing connector plate
does not guarantee that all required connector
plates are installed.

### Supported Truss Types

The current model is designed for wooden
roof trusses.

Floor truss inspection has not yet been
developed or validated.

### Plate Placement

The current model identifies installed and
missing connector plates.

It does not currently verify:

- Correct plate positioning
- Correct plate orientation
- Correct plate dimensions
- Plate embedment
- Structural compliance

### Hardware Limitations

The system has primarily been tested using
an NVIDIA GPU and a 1080p camera.

CPU-only performance, alternative hardware,
and simultaneous multi-camera processing
have not yet been validated.

## Future Development

### Dataset and Model Improvements

- [x] Collect initial training images.
- [x] Annotate initial dataset using CVAT.
- [x] Train initial custom YOLO model.
- [x] Perform initial saved image testing.
- [x] Perform initial live camera testing.
- [ ] Expand the training dataset.
- [ ] Collect images from both production tables.
- [ ] Improve distant missing plate detection.
- [ ] Improve detection under difficult lighting.
- [ ] Evaluate alternative model sizes.
- [ ] Evaluate higher training resolutions.
- [ ] Establish reliable inspection accuracy metrics.

### Camera and Hardware Development

- [x] Verify 1080p camera operation.
- [x] Verify NVIDIA GPU acceleration.
- [ ] Finalize camera mounting positions.
- [ ] Improve inspection area lighting.
- [ ] Implement simultaneous multi-camera support.
- [ ] Support two cameras per production table.
- [ ] Support both production tables.
- [ ] Verify complete truss inspection coverage.

### Software Development

- [x] Implement centralized configuration.
- [x] Implement automatic CPU fallback.
- [x] Implement manual and automatic image collection.
- [x] Implement dataset preparation.
- [x] Implement custom model training.
- [x] Implement saved image testing.
- [ ] Develop a graphical user interface.
- [ ] Implement inspection event logging.
- [ ] Implement defect image capture.
- [ ] Implement missing plate alerts.
- [ ] Implement individual truss tracking.
- [ ] Implement inspection history and reporting.
- [ ] Investigate MiTek integration.
- [ ] Investigate automated software startup.

### Advanced Inspection Features

- [ ] Detect incorrect connector plate placement.
- [ ] Verify expected connector plate locations.
- [ ] Investigate connector plate size verification.
- [ ] Develop floor truss inspection support.
- [ ] Investigate integration with truss design data.

### Production Equipment Integration

- [ ] Investigate finish press control integration.
- [ ] Implement communication with the finish press
      control system.
- [ ] Request an automatic production stop when
      a missing connector plate is detected.
- [ ] Display the reason for the production stop.
- [ ] Save an image of the detected defect.
- [ ] Require operator acknowledgment and defect
      correction before authorizing a restart.
- [ ] Implement communication failure detection.
- [ ] Verify safe stopping and restart procedures.
- [ ] Validate equipment integration under
      production conditions.
 - [ ] Preserve existing emergency stops and safety interlocks.
- [ ] Verify stopping distance before the truss leaves the inspection area.
- [ ] Obtain approval from a qualified industrial controls specialist.

### Production Validation

- [ ] Validate CPU-only installation.
- [ ] Validate installation from GitHub.
- [ ] Complete independent peer review.
- [ ] Verify software and model licensing compliance.
- [ ] Measure false positive rates.
- [ ] Measure false negative rates.
- [ ] Establish inspection acceptance criteria.
- [ ] Validate inspection accuracy on both tables.
- [ ] Perform extended production environment testing.
- [ ] Establish inspection failure handling procedures.
- [ ] Obtain approval for production deployment.

## Quality Control Disclaimer

This software is intended to assist quality
control personnel and is not currently a
replacement for manual truss inspection.

All inspection results must be verified using
established quality control procedures until
the system has been appropriately validated
and approved for production use.


## Licensing

This project uses separate licenses for its application
source code, trained model weights, and dataset.

| Component | License |
| --- | --- |
| Application source code | AGPL-3.0-only |
| Trained model weights | AGPL-3.0-only |
| Dataset v1.0 | CC BY 4.0 |

### Application Source Code

The application source code is licensed under the
GNU Affero General Public License v3.0 (AGPL-3.0).

See [LICENSE](LICENSE) for the full license terms.

### Trained Model Weights

The distributed trained model weights are licensed
under AGPL-3.0.

The model was developed using Ultralytics YOLO11n
and the Ultralytics training framework.

See [MODEL_CARD.md](MODEL_CARD.md) for model
information, performance, limitations, and licensing.

### Dataset

Truss Plate Inspection Dataset v1.0, containing
137 images and 249 annotated joints, is licensed
under the Creative Commons Attribution 4.0
International license (CC BY 4.0).

Commercial and noncommercial use, modification,
and redistribution are permitted subject to the
license terms.

See the following files for additional information:

- [DATASET_LICENSE.txt](DATASET_LICENSE.txt)
- [DATASET_CARD.md](DATASET_CARD.md)

Future datasets may be distributed under different
licensing terms. These changes will not revoke
the rights granted for Dataset v1.0.

### Copyright and Ownership

Formal copyright ownership and intellectual property
assignment documentation are currently under review.

Public distribution has been authorized by the
applicable rights holder(s).

The pending ownership documentation does not alter
the rights validly granted under the applicable licenses.

### Third-Party Components

Third-party software and components remain subject
to their respective licenses and copyright notices.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
for additional information.