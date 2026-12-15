# Safety-Aware Reward Shaping for Robot Motion Planning

Research project studying whether adding an obstacle-proximity penalty to a Soft Actor-Critic (SAC) reward improves collision avoidance for a simulated two-link planar robot arm in environments with moving obstacles.

## Project overview

This repository contains the LaTeX full-paper source, figures, experiment summary data, and a chart-regeneration script for the study:

**Evaluating Safety-Aware Reward Shaping for Reinforcement-Learning-Based Robot Motion Planning in Dynamic Environments**

The study compares:

- **Baseline SAC:** rewards goal progress and task completion, with a terminal collision penalty.
- **Safety-aware SAC:** uses the same setup with an additional quadratic obstacle-proximity penalty.

The proximity term is a heuristic reward-shaping component; it is **not** a hard safety constraint or a formal safety guarantee.

## Main findings

In the primary matched evaluation (five dynamic fine-tuning seeds and 100 matched scenarios per seed):

| Policy | Success rate | Collision rate |
|---|---:|---:|
| Baseline SAC | 25.8% | 32.4% |
| Safety-aware SAC | 25.6% | 34.8% |

The primary results do not show a consistent safety benefit from the tested proximity penalty. Additional obstacle-motion conditions and reward ablations are reported in the manuscript and should be interpreted as exploratory, with the limitations described there.

## Repository contents

```text
.
├── main.tex
├── sections/
│   ├── 01_introduction.tex
│   ├── 02_related_work.tex
│   ├── 03_methodology.tex
│   ├── 03b_figures_and_settings.tex
│   ├── 04_experiments.tex
│   ├── 05_results.tex
│   ├── 06_discussion.tex
│   ├── 07_conclusion.tex
│   └── 08_references.tex
├── figures/                 # PDF figures used by the paper
├── source_data/             # CSV evaluation summaries and paired data
├── regenerate_charts.py     # Regenerates data-driven figures 3–5
├── references.bib            # Editable bibliography backup
├── SOURCE_APPROVED_Abstract_2026_11_07.txt
├── SOURCE_SUBMITTED_Methodology_2026_11_07.tex
├── README_START_HERE.txt
└── README_BANGLA.txt
```

## Open and compile the paper

### Overleaf (recommended)

1. Create a new project in [Overleaf](https://www.overleaf.com/).
2. Choose **New Project → Upload Project**.
3. Upload this repository ZIP (or upload the repository files).
4. Open `main.tex` as the main document.
5. Compile using **pdfLaTeX**.

The project uses the IEEE conference LaTeX class (`IEEEtran`) and standard packages listed in the preamble of `main.tex`.

### Local LaTeX installation

Use a LaTeX distribution that includes `IEEEtran` and the packages imported by `main.tex`, then compile from the project root:

```bash
pdflatex main.tex
pdflatex main.tex
```

## Regenerate the data-driven charts

The optional script regenerates figures 3–5 from the CSV files in `source_data/`.

Install the Python dependencies:

```bash
pip install numpy pandas matplotlib
```

Run from the repository root:

```bash
python regenerate_charts.py
```

The script writes updated PDF charts into `figures/`.

## Important scope and reproducibility notes

- The main comparison uses five dynamic fine-tuning seeds that share an initial pretrained checkpoint; these are not five independent pretraining runs.
- The selected fast-obstacle and periodic-reversal conditions are limited motion-shift evaluations, not an exhaustive robustness suite.
- The factorial reward ablation is a single-seed exploratory evaluation on development scenarios. It is not an independent multi-seed confirmation.
- The archive contains manuscript sources, figures, and experiment summary CSVs. It does **not** include the complete simulation environment implementation, SAC training scripts, trained model checkpoints, or all raw rollout logs. Therefore, this archive alone is not a turnkey reproduction package for retraining the agents.
- Review author details, affiliations, references, and all reported results before formal submission or publication.

## Authors

- Md. Abdullah Toufiq
- Md. Abu Nasim

Department of Computer Science and Engineering, University of Information Technology and Sciences, Bangladesh.

## Keywords

Reinforcement Learning · Soft Actor-Critic · Robot Motion Planning · Reward Shaping · Dynamic Obstacles · Collision Avoidance · Robotic Manipulation
