# P0 Completion Summary

All P0 experiments were evaluated on the same 58-case paired EUS test subset under clean WLE and WLE motion blur sigma=8 unless noted otherwise.

## P0-3 Ablation Matrix

| ID | Configuration | Clean 4-class Acc | Blur8 4-class Acc | Status |
|---|---|---:|---:|---|
| A1 | Full EAF, retrained | 0.862 | 0.862 | Complete |
| A2 | No gate, fixed 0.5/0.5 fusion, retrained | 0.828 | 0.828 | Complete |
| A3 | Remove EUS auxiliary loss, gamma=0, retrained | 0.845 | 0.845 | Complete |
| A4 | Remove EUS dropout, retrained | 0.793 | 0.793 | Complete |
| A5 | WLE-query architecture ablation, retrained | 0.845 | 0.845 | Complete |
| A6 | Frame attention pooling instead of mean pooling, retrained | 0.828 | 0.828 | Complete |
| A7 | Loss weights alpha:beta:gamma = 0.3:0.5:0.2, retrained | 0.828 | 0.828 | Complete |

## P0-4 Baseline Matrix

| Baseline | Clean 4-class Acc | Blur8 4-class Acc | Status |
|---|---:|---:|---|
| Concatenation MLP | 0.724 | 0.759 | Complete |
| Late-logit fusion | 0.793 | 0.724 | Complete |
| Cross-Attention Fusion | 0.845 | 0.828 | Complete |
| MMTM | 0.810 | 0.845 | Complete |
| Perceiver | 0.810 | 0.810 | Complete |
| MedViT-style feature-token baseline | 0.793 | 0.810 | Complete with caveat |

## Statistical Comparison

The full McNemar table is saved at `eval_results/p0_experiments/p0_mcnemar_comparisons.md`.

Several strong baselines are close to full EAF, and some pairwise differences are not statistically significant on the 58-case paired subset. The manuscript should avoid claiming universal statistically significant superiority. A safer conclusion is that full EAF achieved the highest clean and blur8 four-class accuracy among the tested configurations, while the evidence should be interpreted cautiously due to the small paired test set and rare-class imbalance.

## Caveat for MedViT

The MedViT entry is a MedViT-style multimodal transformer baseline implemented in the cached-feature setting. It is not a full end-to-end image-level official MedViT reproduction. In the manuscript, label it as a "MedViT-style feature-token transformer" unless a full image-level MedViT implementation is added later.
