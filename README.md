# A Lightweight Machine Learning Approach for Loop Unrolling Decisions in GCC

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22035130.svg)](https://doi.org/10.5281/zenodo.22035130)

**Paper (Zenodo, DOI):** https://doi.org/10.5281/zenodo.22035130
**Author:** Mohammed Bakr — Independent Researcher, Egypt
**ORCID:** [0009-0005-0509-0986](https://orcid.org/0009-0005-0509-0986)

## Overview

GCC decides whether to completely unroll a loop using a cascade of
hand-crafted heuristic rules (`gcc/tree-ssa-loop-ivcanon.cc`), tuned
once to perform well *on average* rather than for any specific loop.
This project investigates whether a lightweight, fully interpretable
Decision Tree — trained on features extracted from GCC's GIMPLE
intermediate representation — can approach the decision quality of
GCC's built-in heuristic for this single, well-defined sub-problem.

## Key Result

| Method | LOOCV Accuracy | vs. Baseline |
|---|---|---|
| Majority-class baseline (always UNROLL) | 90.5% | — |
| Decision Tree, `class_weight=None` | 90.5% | +0.0 pp |
| Decision Tree, `class_weight="balanced"` | 28.6% | −61.9 pp |

On a heavily imbalanced dataset (19 UNROLL / 2 NO-UNROLL samples),
scikit-learn's standard `class_weight="balanced"` re-weighting —
widely recommended for imbalanced classification — collapses
accuracy by nearly 62 percentage points. We trace this to a single
flipped decision-tree leaf, caused by re-weighting two
minority-class samples to roughly 9.5× the weight of each
majority-class sample. Full analysis in the paper.

## Repository Contents

```
run_full_experiment_v2.py    # End-to-end pipeline: dataset generation,
                           # empirical measurement, feature extraction,
                           # model training (with class_weight ablation),
                           # and RESULTS.md report generation
dataset/
  sources/                # 30 hand-written C functions
  results.csv             # 21 valid samples (features + label)
  excluded.csv            # 9 samples GCC resolved statically
RESULTS.md                 # Full experiment report (generated)
paper/
  main.tex                 # Paper source (LaTeX, IEEEtran)
```

## Reproducing the Experiment

```bash
python3 run_full_experiment_v2.py
```

Automatically installs required Python packages (`scikit-learn`) if
missing, generates the dataset, compiles and measures each function
under `-O2` vs. `-O2 -funroll-loops`, trains the Decision Tree under
both `class_weight` settings, and writes a complete `RESULTS.md`
report.

**Requirements:** GCC, Python 3. Tested on GCC 16.1.1, Python 3.14.6,
Arch Linux (x86-64).

## Citation

If you use this code or dataset, please cite:

```bibtex
@misc{bakr2026loopunrolling,
  author       = {Bakr, Mohammed},
  title        = {A Lightweight Machine Learning Approach for Loop
                   Unrolling Decisions in GCC},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.22035130},
  url          = {https://doi.org/10.5281/zenodo.22035130}
}
```

## License

MIT License — see [LICENSE](LICENSE).
