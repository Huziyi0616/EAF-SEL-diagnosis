# EUS-Guided Asymmetric Fusion for CAD-SEL Diagnosis

This repository contains the reproducibility materials for the manuscript:

**WLE-EUS Multimodal Computer-Aided Diagnosis of Gastrointestinal Lesions under Constrained Imaging Conditions**

The study uses the public CAD-SEL dataset and evaluates an EUS-guided asymmetric fusion (EAF) model for patient-level four-class classification of colorectal subepithelial lesions under clean WLE and simulated WLE degradation.

## Data

The original CAD-SEL images are not redistributed in this repository.

Download the source dataset from:

- Figshare DOI: https://doi.org/10.6084/m9.figshare.29945483.v4
- Original CAD-SEL repository: https://github.com/xulouzhe/CAD-SEL

After downloading CAD-SEL, update local paths in `code/configs/config.py` or adapt the scripts to your local data directory.

## Repository Contents

```text
code/
  configs/       Project path and runtime configuration
  gmodels/       Model definitions
  gutils/        Utility functions
  training/      Training scripts
  inference/     Evaluation and robustness scripts

splits/
  cadsel_split.json
  *_patients.csv
  all_splits_long.csv
  paired_eus_test_patients.csv

results/
  manuscript_tables/   Tables exported from the revised manuscript
  source_results/      Original CSV/JSON/MD result summaries used in revision

manuscript/
  Revised manuscript, supplementary material, PDF exports, and highlights

docs/
  Data availability wording and GitHub/Zenodo upload instructions
```

## Main Reported Results

All main comparisons are performed on the paired WLE-EUS test subset of 58 patients.

- Full EAF clean accuracy: 0.862
- Full EAF blur sigma = 8 accuracy: 0.862
- Independent WLE-only clean accuracy: 0.793
- Independent WLE-only blur sigma = 8 accuracy: 0.690
- Exact two-sided McNemar comparison for EAF vs WLE-only under blur: p = 0.0020

Detailed ablation, baseline, and McNemar tables are available in `results/`.

## Environment

Install the main Python dependencies with:

```bash
pip install -r requirements.txt
```

The scripts were developed in a local PyTorch environment. Exact hardware, CUDA, and path settings may need to be adjusted for a new machine.

## Important Notes

- Do not upload the CAD-SEL raw images to this repository unless the dataset license explicitly allows redistribution.
- Large model checkpoints (`*.pth`) and cached features (`*.npz`) are excluded by default.
- The MedViT-related baseline is a cached-feature, MedViT-inspired feature-token transformer baseline, not a full end-to-end official MedViT reproduction.
- The paired test subset is small and class-imbalanced; statistical conclusions should be interpreted cautiously.
