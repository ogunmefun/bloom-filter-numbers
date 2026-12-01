"""Run the classroom demo, experiments, or tests without extra packages."""
import argparse
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="?", default="demo",
                        choices=("demo", "experiments", "test", "all"))
    parser.add_argument("--output-dir", type=Path, default=ROOT / "run_output",
                        help="Folder for new results; saved paper results stay unchanged.")
    args = parser.parse_args()
    if sys.version_info < (3, 12):
        parser.error("Please use Python 3.12 or newer (verified with 3.12 and 3.13).")
    output = args.output_dir.resolve()
    print("Bloom filter numbers | Python", platform.python_version(), flush=True)
    tasks = ("test", "demo", "experiments") if args.task == "all" else (args.task,)
    for task in tasks:
        if task == "test":
            command = [sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"]
        else:
            command = [sys.executable, str(ROOT / (task + ".py")), "--output-dir", str(output)]
        print("\nRunning " + task + "...", flush=True)
        result = subprocess.run(command, cwd=ROOT)
        if result.returncode:
            print("Stopped: this step failed. See the message above.", file=sys.stderr)
            return result.returncode
    if any(task != "test" for task in tasks):
        print("\nNew results:", output)
    print("Finished successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

