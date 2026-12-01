# Run the project at school

## 1. Download and extract

[Download the complete project ZIP](https://github.com/ogunmefun/bloom-filter-numbers/archive/refs/heads/main.zip). Right-click it and choose **Extract All**. Open the extracted folder containing `run.py`.

Use a writable folder such as Documents. Do not run from inside the ZIP.

## 2. Run the demo

**Windows:** double-click **RUN_WINDOWS.cmd**. The window stays open so you can read the results.

Or open a terminal in the extracted folder:

```text
py -3 run.py
```

**macOS / Linux:**

```text
python3 run.py
```

Requires **Python 3.12 or newer**; verified on 3.12 and 3.13. No third-party packages, pip install, Git, internet connection, or editor is needed after downloading. Python itself must already be installed.

## 3. Run everything

On Windows:

```text
py -3 run.py all
```

On macOS / Linux, replace `py -3` with `python3`.

| Command | What it does |
|---|---|
| `py -3 run.py` | Shows the two required membership queries |
| `py -3 run.py experiments` | Runs all 18 configurations |
| `py -3 run.py test` | Runs the automated checks |
| `py -3 run.py all` | Runs tests, demo, then experiments; stops on failure |

New results go to **run_output/**. The **results/** folder contains the saved measurements used in the paper and is not overwritten by this launcher. Timing values will differ between computers.

To choose another writable folder:

```text
py -3 run.py all --output-dir "C:\Users\YOUR_NAME\Documents\bloom-results"
```

## Expected demo

- 1,000 draws in the inclusive range 2,000–3,000
- Seed 42: 637 distinct values
- **2654:** exact membership True; filter True (**possibly present**)
- **2004:** exact membership False; filter False (**definitely absent**)

The experiments should report **zero false negatives** in all 18 configurations. False positives are expected and are part of the study.

## If something does not work

| Symptom | What to do |
|---|---|
| `py` is not recognized | Try `python run.py`; on Mac/Linux try `python3 run.py`. |
| Python is missing or too old | Ask the lab instructor for Python 3.12+. Do not change school security settings. |
| A window opens and closes | Use RUN_WINDOWS.cmd or run from a terminal. |
| Cannot find `run.py` | Extract the ZIP and open the folder containing that file. |
| Permission denied when saving | Move the extracted project to Documents or use `--output-dir`. |
| Scripts are blocked by school policy | Ask the instructor to run the Python command in an approved terminal. |
| No Python is available during the talk | Show `results/demo.txt`, `results/results.csv`, and the PDF slides as the recorded-results backup; these are not a live run. |

## Present offline

Open **submission/paper.pdf** and **submission/slides.pdf** in any PDF reader. **submission/slides.pptx** is included for PowerPoint and contains speaker notes. The PDF is the layout-verified presentation copy.

