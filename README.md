# Digimouse-FLUKA

## Overview

This repository contains Python scripts developed to preprocess and analyze the Digimouse voxel phantom for Monte Carlo simulations using the FLUKA code.

The workflow includes connected-component analysis of anatomical segmentations, generation of an ASCII representation compatible with subsequent voxel-geometry conversion, and geometric analysis of segmented anatomical structures.

## Digimouse Phantom

The Digimouse phantom is a three-dimensional voxelized anatomical model with the following characteristics:

- Matrix dimensions: 380 × 992 × 208 voxels
- Total number of voxels: 78,407,680
- Voxel size: 0.1 × 0.1 × 0.1 mm³
- Anatomical labels: 0–21

## Python Scripts

### 1. digimouse_clean.py

This script performs connected-component analysis to identify and remove small disconnected anatomical regions.

For each anatomical label, disconnected components containing fewer than 50 voxels are reassigned to label 0 (background), when multiple connected components are detected.

The processed segmentation is exported as an ASCII file containing four columns:

`i j k organ_ID`

An optional NIfTI volume of the processed segmentation is also generated for visualization and further analysis.

### 2. boundingbox.py

This script analyzes the spatial characteristics of each segmented anatomical structure from the generated ASCII file. It calculates:

- Minimum and maximum voxel coordinates along the X, Y, and Z axes.
- Mean voxel-index coordinates for each anatomical label.
- Number of voxels assigned to each anatomical structure.

The calculated coordinates are expressed as voxel indices rather than physical distances.

### 3. diff.py

This script compares the original and processed Digimouse segmentations.

It identifies voxels whose anatomical labels differ between the two volumes and generates a binary NIfTI difference volume:

- 0: unchanged voxel.
- 1: voxel with a modified anatomical label.

The resulting file can be used to visualize and examine the changes introduced during preprocessing.

## Requirements

Python 3 and the following libraries are required:

- NumPy
- SciPy
- NiBabel

Install the dependencies using:

`pip install -r requirements.txt`

## Usage

Place the original Digimouse Analyze files (`atlas_380x992x208.hdr` and its associated `.img` file) in the repository working directory.

Run the preprocessing script:

`python scripts/digimouse_clean.py`

The script generates:

- `ascii_segm_digimouse_corrige.txt`
- `atlas_380x992x208_corrige.nii.gz`

To analyze the spatial characteristics of the segmented structures, run:

`python scripts/boundingbox.py`

To compare the original and processed segmentations, run:

`python scripts/diff.py`

The ASCII file can subsequently be used to prepare a FLUKA-compatible voxel geometry using the appropriate conversion utility.

## Scientific Application

This preprocessing workflow was developed to support the implementation of the Digimouse voxel phantom in FLUKA for internal photon dosimetry and the calculation of specific absorbed fractions (SAFs).

The generated ASCII representation can be further converted into a FLUKA-compatible voxel geometry using the appropriate conversion procedure.

## Notes

The original Digimouse anatomical dataset is not included in this repository.

The preprocessing scripts do not independently perform radiation transport simulations. FLUKA is required for the subsequent Monte Carlo calculations.
