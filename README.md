<div align="center">

# Bloom Filter · Number Search

### A probabilistic membership study with random integers

**Dem · Renee · Jacob**  
COSC 428/528 · Bowie State University · Fall 2026

[![Verify Bloom filter](https://github.com/ogunmefun/bloom-filter-numbers/actions/workflows/verify.yml/badge.svg)](https://github.com/ogunmefun/bloom-filter-numbers/actions/workflows/verify.yml)

**[Download project ZIP](https://github.com/ogunmefun/bloom-filter-numbers/archive/refs/heads/main.zip)** · **[Quick start](START_HERE.md)** · **[Paper](submission/paper.pdf)** · **[Slides](submission/slides.pdf)**

</div>

---

## Final submission

This repository contains the completed implementation, reproducible experiments, saved results, seven-page paper, and ten-slide presentation.

| Deliverable | View / download |
|---|---|
| Paper · 7 pages | [PDF](submission/paper.pdf) · [Download PDF](https://github.com/ogunmefun/bloom-filter-numbers/raw/refs/heads/main/submission/paper.pdf) |
| Presentation · 10 slides | [PDF](submission/slides.pdf) · [Download PowerPoint](https://github.com/ogunmefun/bloom-filter-numbers/raw/refs/heads/main/submission/slides.pptx) |
| All code and deliverables | [Download ZIP](https://github.com/ogunmefun/bloom-filter-numbers/archive/refs/heads/main.zip) |
| Recorded evidence | [Demo output](results/demo.txt) · [Experiment CSV](results/results.csv) |

## Run in one minute

**Download → Extract All → Double-click `RUN_WINDOWS.cmd`.**

Python **3.12+** must be installed. There are **no extra packages** and no installation commands. The code runs offline after downloading.

To run the demo, experiments, and tests together, open a terminal in the extracted folder:

```text
py -3 run.py all
```

On macOS/Linux use `python3 run.py all`. See [START_HERE.md](START_HERE.md) for individual commands and school-computer troubleshooting.

## What the algorithm does

1. Generate **1,000 random integers** between **2,000 and 3,000**, inclusive.
2. Insert each number using **three salted SHA-256 hashes**.
3. Search for a known-present number and a known-absent number.
4. Compare the filter with the original list and measure lookup time and false positives.

| Filter answer | Meaning |
|---|---|
| **False** | Definitely absent |
| **True** | Possibly present; confirm with an exact check |

A false positive occurs when an absent number's required positions were already set by other inserted numbers. An insertion-only filter has no false negatives when hashing and storage remain unchanged.

## Results at a glance

| Measurement | Recorded result |
|---|---|
| Seed-42 demo | 1,000 draws; 637 distinct values; 364 absent values |
| Present query | 2654 → possibly present; exact check confirms |
| Absent query | 2004 → definitely absent |
| Study | 18 configurations: 3 draw counts × 3 seeds × 2 filter sizes |
| False negatives | 0 across all 18 configurations |
| Pooled false-positive rate | 8.61% at 2,000 positions; 0.40% at 8,000 positions |
| Lookup timing | Bloom lookups stayed near 4 µs; the Python list was faster at the tested sizes |

These are the saved measurements used in the paper, not promised timings for another computer. The implementation stores one byte per logical bit, rather than using a packed bit array.

## Repository map

```text
bloom_filter.py       BloomFilter implementation
demo.py               Dataset generation and two-query demo
experiments.py        Timing and false-positive study
run.py                Portable classroom launcher
RUN_WINDOWS.cmd       Windows double-click launcher
START_HERE.md         Setup and troubleshooting
submission/           Final paper and presentation files
results/              Original evidence used in the paper
tests/                Automated correctness and integration checks
docs/                 Reproducibility notes and project history
```

New runs through `run.py` write to **run_output/**, keeping the original evidence intact.

## Team contributions

| Member | Contribution |
|---|---|
| **Dem** | Bloom filter, algorithm explanation, slides 1–4, integration and final verification |
| **Renee** | Data generator, membership demo, experimental methods, slides 5–7 |
| **Jacob** | Experiments, results and analysis, slides 8–10, document formatting |

## Reproducibility and supporting material

- [Validation and provenance](docs/VALIDATION.md)
- [Project history](docs/history/README.md)
- [Editable paper](https://docs.google.com/document/d/1n6r_RNnZF4_JKkvL_ajq9tNtQcpMoi3ajJ07_u9zYlE/edit)
- [Editable slides](https://docs.google.com/presentation/d/1yE4NqbIkax0z4iZ3ZzpTb0OBpdWHKArRkACLLi1wjIc/edit)

Use the files in **submission/** for the fixed submission copy. The Google links are collaborative working copies and can change.

