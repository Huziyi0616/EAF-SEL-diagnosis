# P0 McNemar comparisons

Reference model: eaf_full_retrained.

| Model | Scenario | 4-class Acc | Binary Acc | AUC | McNemar p (4-class) | n01 | n10 |
|---|---|---:|---:|---:|---:|---:|---:|
| eaf_full_retrained | clean | 0.862 | 0.931 | 0.899 |  |  |  |
| eaf_full_retrained | blur8 | 0.862 | 0.931 | 0.859 |  |  |  |
| eaf_gamma0 | clean | 0.845 | 0.931 | 0.916 | 1.0000 | 2 | 1 |
| eaf_gamma0 | blur8 | 0.845 | 0.931 | 0.902 | 1.0000 | 2 | 1 |
| eaf_loss_03502 | clean | 0.828 | 0.931 | 0.840 | 0.6250 | 3 | 1 |
| eaf_loss_03502 | blur8 | 0.828 | 0.931 | 0.853 | 0.6250 | 3 | 1 |
| eaf_no_eus_dropout | clean | 0.793 | 0.931 | 0.916 | 0.2188 | 5 | 1 |
| eaf_no_eus_dropout | blur8 | 0.793 | 0.931 | 0.907 | 0.2188 | 5 | 1 |
| no_gate_retrained | clean | 0.828 | 0.931 | 0.859 | 0.6250 | 3 | 1 |
| no_gate_retrained | blur8 | 0.828 | 0.931 | 0.868 | 0.6250 | 3 | 1 |
| eaf_wle_query_ablation | clean | 0.845 | 0.931 | 0.845 | 1.0000 | 2 | 1 |
| eaf_wle_query_ablation | blur8 | 0.845 | 0.931 | 0.860 | 1.0000 | 2 | 1 |
| eaf_attention_pooling | clean | 0.828 | 0.931 | 0.833 | 0.6250 | 3 | 1 |
| eaf_attention_pooling | blur8 | 0.828 | 0.931 | 0.850 | 0.6250 | 3 | 1 |
| concat_mlp | clean | 0.724 | 0.793 | 0.820 | 0.0215 | 9 | 1 |
| concat_mlp | blur8 | 0.759 | 0.793 | 0.645 | 0.0703 | 7 | 1 |
| late_logit_fusion | clean | 0.793 | 0.810 | 0.845 | 0.1250 | 4 | 0 |
| late_logit_fusion | blur8 | 0.724 | 0.759 | 0.741 | 0.0078 | 8 | 0 |
| symmetric_cross_attention | clean | 0.845 | 0.948 | 0.924 | 1.0000 | 2 | 1 |
| symmetric_cross_attention | blur8 | 0.828 | 0.948 | 0.960 | 0.5000 | 2 | 0 |
| mmtm | clean | 0.810 | 0.914 | 0.902 | 0.3750 | 4 | 1 |
| mmtm | blur8 | 0.845 | 0.914 | 0.921 | 1.0000 | 2 | 1 |
| perceiver | clean | 0.810 | 0.914 | 0.918 | 0.3750 | 4 | 1 |
| perceiver | blur8 | 0.810 | 0.966 | 0.943 | 0.2500 | 3 | 0 |
| medvit_style | clean | 0.793 | 0.914 | 0.926 | 0.1250 | 4 | 0 |
| medvit_style | blur8 | 0.810 | 0.897 | 0.946 | 0.2500 | 3 | 0 |