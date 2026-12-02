"""Simple checks for src/scoring.py. Run from the project root:  python tests/test_scoring.py"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import pandas as pd

from src.data_loader import ITEM_COLS, load_clustered
from src.scoring import assign_group, load_reference, score_answers

ref = load_reference()

# 1. Extreme answer patterns land in the expected groups
assert assign_group([1] * 15, ref) == "Lower"
assert assign_group([5] * 15, ref) == "Higher"

# 2. Results are well-formed
result = score_answers([3] * 15, ref)
assert result["total_score"] == 45
assert set(result["dimensions"]) == {"exam_sleep", "study_difficulty", "financial", "social"}
assert all(0 <= d["percentile"] <= 100 for d in result["dimensions"].values())

# 3. Bad input is rejected
for bad in ([1] * 14, [0] * 15, [6] + [1] * 14, [2.5] + [1] * 14):
    try:
        score_answers(bad, ref)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Invalid input accepted: {bad}")

# 4. The rule reproduces the survey's own stress groups for almost all respondents
df = load_clustered()
assigned = pd.Series([assign_group(row, ref) for row in df[ITEM_COLS].values])
agreement = (assigned.values == df["stress_group"].astype(str).values).mean()
print(f"Agreement with survey stress groups: {agreement:.3f}")
assert agreement > 0.95

print("All scoring checks passed.")