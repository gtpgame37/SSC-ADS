"""Scoring logic for the Student Stress Check app.

A respondent's 15 answers (1 = Never ... 5 = Always) are placed in the stress
group (Lower, Moderate, Higher) whose average answer pattern is closest, and
compared with the surveyed students on four dimensions.

The app only needs the small reference file models/reference.json (group
averages and score percentiles). It does not need the survey rows.
Build the file once from the project root:  python src/scoring.py
"""
import json
import sys
from pathlib import Path

import numpy as np

# Lets this file run directly (python src/scoring.py) as well as be imported.
sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.data_loader import DIMENSIONS, ITEM_COLS, STRESS_ORDER, load_clustered

REFERENCE_PATH = Path(__file__).resolve().parents[1] / "models" / "reference.json"
DIMENSION_NAMES = list(DIMENSIONS)


def build_reference(df) -> dict:
    """Summarise the survey into the numbers the app needs (no individual rows)."""
    centroids = {
        g: df.loc[df["stress_group"] == g, ITEM_COLS].mean().round(4).tolist()
        for g in STRESS_ORDER
    }
    score_cols = [f"{d}_score" for d in DIMENSION_NAMES]
    return {
        "n_respondents": int(len(df)),
        "item_cols": ITEM_COLS,
        "dimensions": DIMENSIONS,
        "group_order": STRESS_ORDER,
        "group_sizes": {g: int((df["stress_group"] == g).sum()) for g in STRESS_ORDER},
        "centroids": centroids,
        "cohort_mean": {d: round(float(df[f"{d}_score"].mean()), 3) for d in DIMENSION_NAMES},
        "group_mean": {
            g: {d: round(float(df.loc[df["stress_group"] == g, f"{d}_score"].mean()), 3)
                for d in DIMENSION_NAMES}
            for g in STRESS_ORDER
        },
        # 101 values (0th to 100th percentile) per dimension, for "higher than X% of students"
        "percentiles": {
            d: np.percentile(df[f"{d}_score"], np.arange(0, 101)).round(4).tolist()
            for d in DIMENSION_NAMES
        },
        "total_score_mean": round(float(df[ITEM_COLS].sum(axis=1).mean()), 2),
    }


def save_reference(ref: dict, path: Path = REFERENCE_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(ref, indent=2), encoding="utf-8")


def load_reference(path: Path = REFERENCE_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _validate(answers) -> np.ndarray:
    arr = np.asarray(answers, dtype=float)
    if arr.shape != (15,):
        raise ValueError("Exactly 15 answers are required.")
    if not np.all(np.isin(arr, [1, 2, 3, 4, 5])):
        raise ValueError("Each answer must be a whole number from 1 (Never) to 5 (Always).")
    return arr


def assign_group(answers, ref: dict) -> str:
    """Nearest group average (Euclidean distance); ties go to the lower group."""
    arr = _validate(answers)
    dists = {g: float(np.linalg.norm(arr - np.asarray(ref["centroids"][g])))
             for g in ref["group_order"]}
    return min(ref["group_order"], key=lambda g: (dists[g], ref["group_order"].index(g)))


def percentile_rank(value: float, table: list) -> int:
    """Share of surveyed students (0-100) whose score is at or below `value`."""
    rank = int(np.searchsorted(np.asarray(table), value, side="right")) - 1
    return max(0, min(100, rank))


def score_answers(answers, ref: dict) -> dict:
    """Full result for one respondent."""
    arr = _validate(answers)
    answer_by_item = dict(zip(ref["item_cols"], arr))
    dims = {}
    for d, items in ref["dimensions"].items():
        score = float(np.mean([answer_by_item[i] for i in items]))
        dims[d] = {
            "score": round(score, 2),
            "cohort_mean": ref["cohort_mean"][d],
            "percentile": percentile_rank(score, ref["percentiles"][d]),
        }
    return {
        "group": assign_group(arr, ref),
        "total_score": int(arr.sum()),
        "dimensions": dims,
    }


if __name__ == "__main__":
    data = load_clustered()
    reference = build_reference(data)
    save_reference(reference)
    print(f"Saved {REFERENCE_PATH} ({reference['n_respondents']} respondents)")