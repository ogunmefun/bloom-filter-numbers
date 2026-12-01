# Validation and reproducibility

## Algorithm baseline

The algorithm, demo, experiments, tests, and original result files are preserved from tested commit `dbe1355e3eff34a988f2909612107c122864a1d2`. The submission packaging adds run instructions and launchers; it does not change the algorithm or the original measurements.

## Reproduce the study

Run `python run.py all` from the extracted repository (Windows may use `py -3`; macOS/Linux may use `python3`). This runs the test suite, demo, and all 18 experimental configurations.

The study uses 250, 500, and 1,000 draws; seeds 42, 43, and 44; m = 2,000 or 8,000; and k = 3. False-positive rates use distinct known-absent queries as the denominator. Lookup measurements average 20 batches of all 1,001 in-range values in a shuffled order.

## Evidence and environment

- `results/`: original measurements cited in the paper.
- `run_output/`: newly generated results from the launcher.
- [GitHub Actions](https://github.com/ogunmefun/bloom-filter-numbers/actions/workflows/verify.yml): repeatable correctness and launcher verification.
- CI covers Python 3.12 and 3.13 on Windows and Ubuntu.
- The saved original timing CSV does not record the original processor, OS, or Python version; exact original timing reproduction is therefore limited.
- Timing differences between school computers and the paper are expected.

A passing test run verifies implementation behavior, not a promise of zero false positives or a claim that a Bloom filter is always faster than a Python list.

