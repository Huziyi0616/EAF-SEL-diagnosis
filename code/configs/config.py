"""
Central project configuration for Gastro_project.

This file intentionally keeps the legacy PATHS keys used by training,
inference, and model-loading scripts, while pointing them to the current
project layout under ``gastro_project/datasets`` and ``gastro_project/gmodels``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

import torch


# ---------------------------------------------------------------------------
# Runtime
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
DATASETS_ROOT = ROOT / "datasets"
GMODELS_ROOT = ROOT / "gmodels"
EVAL_ROOT = ROOT / "eval_results"
PAPER_FIRST_ROOT = ROOT / "paper_first"

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# ---------------------------------------------------------------------------
# Common paths
# ---------------------------------------------------------------------------

PATHS = {
    # Project roots
    "root": ROOT,
    "datasets_root": DATASETS_ROOT,
    "gmodels_root": GMODELS_ROOT,
    "eval_root": EVAL_ROOT,
    "paper_first_root": PAPER_FIRST_ROOT,

    # YOLO / detection assets
    "yolov5_root": ROOT / "yolov5_lib",
    "yolo_us": ROOT / "yolov5_lib/runs/train/exp21/weights/best.pt",
    "yolo_surface": ROOT / "yolov5_lib/runs/train/polyp_finetune_v2/weights/best.pt",

    # Surface / WLE models
    "joint_surface": GMODELS_ROOT / "joint_surface_model.pth",
    "surface_lesion_stage1": GMODELS_ROOT / "surface_lesion_stage1.pth",
    "surface_anatomy_stage2": GMODELS_ROOT / "surface_anatomy_stage2.pth",
    "resnet18_surface": GMODELS_ROOT / "resnet18_classifier.pth",

    # Ultrasound / EUS models
    "us_clf": GMODELS_ROOT / "us_classifier.pth",
    "us_clf_stage1": GMODELS_ROOT / "us_classifier_stage1.pth",
    "us_clf_v2": GMODELS_ROOT / "us_classifier_v2.pth",
    "eus_backbone": GMODELS_ROOT / "eus_backbone/best_single.pth",
    "cadsel_eus_mil": GMODELS_ROOT / "cadsel_eus_mil/best_model.pth",
    "cadsel_eus_mil_features": GMODELS_ROOT / "cadsel_eus_mil/cadsel_eus_mil_features.npz",

    # Fusion / navigation / auxiliary models
    "spectral_clf": GMODELS_ROOT / "spectral_classifier.pth",
    "fusion_model": GMODELS_ROOT / "fusion_model.pth",
    "sel_fusion_v5": GMODELS_ROOT / "sel_fusion_model_v5.pth",
    "sel_fusion_mil_eus": GMODELS_ROOT / "sel_fusion_model_mil_eus.pth",
    "dsd_litenet": GMODELS_ROOT / "weights/dsd_litenet.pth",
    "da2_weights": GMODELS_ROOT / "weights/depth_anything_v2_vits.pth",

    # CAD-SEL dataset
    "cadsel_root": DATASETS_ROOT / "CAD-SEL-Dataset",
    "cadsel_images": DATASETS_ROOT / "CAD-SEL-Dataset/Images",
    "cadsel_metadata": DATASETS_ROOT / "CAD-SEL-Dataset/metadata.xlsx",
    "cadsel_split": ROOT / "cadsel_split.json",
    "cadsel_test_patients": ROOT / "test_patients.txt",
    "cadsel_train_npz": ROOT / "cadsel_train.npz",
    "cadsel_val_npz": ROOT / "cadsel_val.npz",
    "cadsel_test_npz": ROOT / "cadsel_test.npz",

    # USD514 / GIST514-DB EUS pretraining dataset
    "usd514_root": DATASETS_ROOT / "usd",
    "usd514_roi": DATASETS_ROOT / "usd/usd514_jpeg_roi",
    "usd514_images": DATASETS_ROOT / "usd/usd514_jpeg_roi/images",
    "usd514_annotations": DATASETS_ROOT / "usd/usd514_jpeg_roi/annotations",

    # Other local datasets
    "ctrus_images": DATASETS_ROOT / "C-TRUS/images",
    "ctrus_masks": DATASETS_ROOT / "C-TRUS/masks",
    "ctrus_csv": DATASETS_ROOT / "C-TRUS/c-trus.csv",
    "gastro_dataset": DATASETS_ROOT / "gastro_dataset",
    "kvasir_surface": DATASETS_ROOT / "kvasir_surface_dataset",
    "kvasir_anatomy": DATASETS_ROOT / "kvasir_anatomy_dataset",
    "kvasir_seg": DATASETS_ROOT / "sessile-main-Kvasir-SEG",
    "kvasir_capsule": DATASETS_ROOT / "kvasir-capsule-labeled-images",
    "yolo_polyp_dataset": DATASETS_ROOT / "yolo_polyp_dataset",

    # Multi-aperture / synthetic ultrasound datasets
    "synthetic_us": DATASETS_ROOT / "data_synthesized",
    "synthetic_us_degraded": DATASETS_ROOT / "data_synthesized_degraded",
    "synthetic_us_4class": DATASETS_ROOT / "data",
    "synthetic_us_4class_degraded": DATASETS_ROOT / "dataset_4class_degraded_150",

    # Paper/evaluation outputs
    "paper_first": PAPER_FIRST_ROOT,
    "old_fusion_degradation_grid": EVAL_ROOT / "old_fusion_degradation_grid",
    "revision_evidence": EVAL_ROOT / "revision_evidence",
    "revision_strong": EVAL_ROOT / "revision_strong",
}


# ---------------------------------------------------------------------------
# Labels
# ---------------------------------------------------------------------------

ANATOMY_LABELS = {
    0: {"en": "Small Intestine", "zh": "小肠"},
    1: {"en": "Pylorus", "zh": "幽门"},
    2: {"en": "Ileocecal", "zh": "回盲部"},
}

ANATOMY_RISK = {
    0: 1.0,
    1: 1.1,
    2: 1.4,
}

MEDIUM_LABELS = {
    0: {"en": "Normal Mucosa", "zh": "正常黏膜", "risk": 0.0},
    1: {"en": "Polyp/Adenoma", "zh": "息肉/腺瘤", "risk": 0.8},
    2: {"en": "Inflammatory", "zh": "炎症", "risk": 0.5},
    3: {"en": "Malignant Tissue", "zh": "恶性组织", "risk": 1.0},
    4: {"en": "Fluid/Mucus", "zh": "液体/黏液", "risk": 0.1},
}

CADSEL_CLASS_LABELS = {
    0: "NET",
    1: "Leiomyoma",
    2: "Lipoma",
    3: "NonNeoplasm",
}

CADSEL_BINARY_LABELS = {
    0: "non-NET",
    1: "NET",
}


# ---------------------------------------------------------------------------
# Default training/evaluation settings
# ---------------------------------------------------------------------------

FUSION_BASE_THRESHOLD = 0.26

TRAIN = {
    "spectral": {"n_per_class": 800, "epochs": 60, "lr": 1e-3, "batch": 64},
    "fusion": {"epochs": 80, "lr": 3e-4, "batch": 32},
    "cadsel_split_seed": 42,
}

ULTRASOUND = {
    "center_freq_mhz": 5.0,
    "sample_rate_mhz": 40.0,
    "attenuation": 0.5,
    "max_depth_cm": 8.0,
}


def path_exists(key: str) -> bool:
    """Return whether a configured path exists."""
    return Path(PATHS[key]).exists()


def missing_paths(keys: Optional[Sequence[str]] = None) -> list:
    """Return configured keys whose files/directories are currently missing."""
    selected = keys if keys is not None else PATHS.keys()
    return [key for key in selected if not Path(PATHS[key]).exists()]
