# SPDX-License-Identifier: AGPL-3.0-only
# Part of the Truss Plate Inspection project.

from pathlib import Path
import yaml
import torch

# Locate project folder
project_folder = Path(__file__).resolve().parent

# Locate config file
config_path = project_folder / "config.yaml"

# Load config settings
def load_config():
    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config

# Resole project file paths
def get_path(relative_path):

    return project_folder / relative_path

# Select processing device
def get_device(setting="auto"):

    if setting == "auto":
        return 0 if torch.cuda.is_available() else "cpu"

    return setting