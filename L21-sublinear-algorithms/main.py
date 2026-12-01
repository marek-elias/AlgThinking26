"""Starter scaffold for the sketching algorithms: sublinear algorithm for monotonicity testing"""

import random
import networkx as nx
import matplotlib
from pathlib import Path


TASK_DIR = Path(__file__).resolve().parent
DATA_DIR = TASK_DIR / "data"
RESULTS_DIR = TASK_DIR / "results"
DATA_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    """Run the sketching experiments when implemented"""
    pass

if __name__ == "__main__":
    main()
