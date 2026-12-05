"""Single entry point: re-runs the analysis from the frozen data in data/processed/.

    python run_all.py              full run (about 5 minutes), writes results/
    python run_all.py --quick      reduced run (about 1 minute), writes results/quick/
    python run_all.py --download   also re-downloads the data first (60-90 minutes; needs the
                                   SEC_USER_AGENT environment variable; may change the numbers,
                                   because the SEC and Yahoo keep revising their data)
"""
import argparse
import os
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = ROOT / "notebooks"


def run(name, output):
    nb = nbformat.read(NOTEBOOKS / name, as_version=4)
    start = time.time()
    print(f"Running {name} ...", flush=True)
    NotebookClient(nb, timeout=None, kernel_name="python3", record_timing=False,
                   resources={"metadata": {"path": str(NOTEBOOKS)}}).execute()
    output.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, output)
    print(f"  done in {time.time() - start:.0f} s -> {output.relative_to(ROOT)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--quick", action="store_true", help="reduced run, results in results/quick/")
    parser.add_argument("--download", action="store_true", help="re-download the data first")
    args = parser.parse_args()

    os.environ["QUICK"] = "1" if args.quick else "0"      # read by the notebook kernel
    if args.download:
        if not os.environ.get("SEC_USER_AGENT"):
            raise SystemExit('Set SEC_USER_AGENT first, e.g. export SEC_USER_AGENT="Your Name you@example.com"')
        run("01_data_collection.ipynb", NOTEBOOKS / "01_data_collection.ipynb")
    if args.quick:
        run("02_analysis.ipynb", ROOT / "results" / "quick" / "02_analysis_quick.ipynb")
    else:
        run("02_analysis.ipynb", NOTEBOOKS / "02_analysis.ipynb")
    folder = "results/quick" if args.quick else "results"
    print(f"Finished. Headline numbers: {folder}/tables/test_metrics.csv and {folder}/tables/summary.json")


if __name__ == "__main__":
    main()
