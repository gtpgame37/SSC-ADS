"""Checks for src/insights.py. Run from the project root:  python tests/test_insights.py"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.insights import load_insights

ins = load_insights()

# Counts add up in every variable
for var, info in ins["variables"].items():
    assert sum(g["n"] for g in info["groups"].values()) == ins["n_total"] == 610, var

# Known results from the EDA notebook
gender = ins["variables"]["gender"]
assert gender["groups"]["Female"]["n"] == 368 and gender["groups"]["Male"]["n"] == 242
pair = gender["pairs"]["Female|Male"]["areas"]
assert pair["exam_sleep"]["clear"] and pair["exam_sleep"]["diff"] > 0.6
assert not pair["financial"]["clear"]

# Reversing the order flips the sign of the difference
rev = gender["pairs"]["Male|Female"]["areas"]
assert abs(rev["exam_sleep"]["diff"] + pair["exam_sleep"]["diff"]) < 1e-9

# Tiny groups are never judged
assert ins["variables"]["stage_group"]["pairs"]["Stage 1|Postgraduate"]["small_n"]

# Group shares add to about 100
for var, info in ins["variables"].items():
    for cat, g in info["groups"].items():
        assert abs(sum(g["shares"].values()) - 100) < 0.5, (var, cat)

print("All insights checks passed.")