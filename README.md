# Digimouse-FLUKA

## Overview

This repository contains Python scripts developed to preprocess and analyze the Digimouse voxel phantom for Monte Carlo simulations using the FLUKA code.

The workflow supports anatomical segmentation preprocessing, generation of an ASCII representation, and geometric analysis of the segmented organs.

## Digimouse Phantom

The Digimouse phantom consists of a three-dimensional anatomical dataset with the following characteristics:

- Matrix dimensions: 380 × 992 × 208 voxels
- Total number of voxels: 78,407,680
- Voxel size: 0.1 × 0.1 × 0.1 mm³
- Anatomical labels: 0–21

## Python Scripts

### 1. digimouse_clean.py

This script performs connected-component analysis to identify and remove small disconnected anatomical regions.

Components containing fewer than 50 voxels are reassigned to the background label (ID = 0).

The corrected segmentation is exported as an ASCII file containing:

`i j k organ_ID`

An optional corrected NIfTI volume is also generated.

### 2. boundingbox.py

This script calculates the spatial characteristics of each segmented anatomical structure, including:

- Minimum and maximum voxel coordinates
- Mean voxel coordinates
- Number of voxels belonging to each anatomical label

### 3. diff.py

This script compares the original and corrected Digimouse segmentations.

It generates a NIfTI difference volume identifying voxels whose anatomical labels have changed.

## Requirements

Python 3 and the following libraries are required:

- NumPy
- SciPy
- NiBabel
- Matplotlib

Install the dependencies using:

`pip install -r requirements.txt`

## Usage

Place the original Digimouse Analyze files (`atlas_380x992x208.hdr` and its associated `.img` file) in the working directory.

Run the preprocessing script:

`python scripts/digimouse_clean.py`

The script generates:

- `ascii_segm_digimouse_corrige.txt`
- `atlas_380x992x208_corrige.nii.gz`

The ASCII file can subsequently be used to prepare a FLUKA-compatible voxel geometry using the appropriate conversion utility.

The remaining scripts can be used to examine the corrected anatomy and identify segmentation changes.

## Scientific Application

This preprocessing workflow was developed to support the implementation of the Digimouse voxel phantom in FLUKA for internal photon dosimetry and the calculation of specific absorbed fractions (SAFs).

## Notes

The original Digimouse anatomical dataset is not included in this repository.

The preprocessing scripts do not independently perform radiation transport simulations. FLUKA is required for the subsequent Monte Carlo calculations.
