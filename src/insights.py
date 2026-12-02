"""Build models/insights.json: group averages and group comparisons for the
Campus Insights page.

The file holds only summary numbers (means, counts, shares, test results),
never individual survey rows, so the deployed app does not need the raw data.
Build it once from the project root:  python src/insights.py
"""
import json
import sys
from itertools import permutations
from pathlib import Path

from scipy import stats

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.data_loader import DIMENSIONS, STRESS_ORDER, load_clustered  # noqa: E402

INSIGHTS_PATH = Path(__file__).resolve().parents[1] / "models" / "insights.json"

VARIABLES = {
    "gender": "Gender",
    "age_group": "Age group",
    "stage_group": "Stage of study",
    "marital_status": "Marital status",
}
AREAS = list(DIMENSIONS)
MIN_N = 30      # groups smaller than this are not compared
CLEAR_P = 0.01  # stricter than 0.05 because four areas are compared at once


def _means(sub) -> dict:
    return {a: round(float(sub[f"{a}_score"].mean()), 3) for a in AREAS}


def _shares(sub) -> dict:
    counts = sub["stress_group"].value_counts()
    return {g: round(100 * float(counts.get(g, 0)) / len(sub), 1) for g in STRESS_ORDER}


def _ordered_categories(df, var: str) -> list:
    if var == "stage_group":
        order = ["Stage 1", "Stage 2", "Stage 3", "Stage 4", "Postgraduate"]
    elif var == "age_group":
        order = ["17-20", "21-22", "23-25", "26+"]
    elif var == "marital_status":
        order = ["Single", "Married"]
    else:
        order = sorted(df[var].astype(str).unique())
    return [c for c in order if (df[var].astype(str) == c).any()]


def build_insights(df) -> dict:
    df = df.copy()
    for var in VARIABLES:
        df[var] = df[var].astype(str)

    out = {
        "n_total": int(len(df)),
        "min_n": MIN_N,
        "clear_p": CLEAR_P,
        "areas": AREAS,
        "overall": {
            "area_means": _means(df),
            "group_shares": _shares(df),
            "group_sizes": {g: int((df["stress_group"] == g).sum()) for g in STRESS_ORDER},
            "group_profile": {g: _means(df[df["stress_group"] == g]) for g in STRESS_ORDER},
        },
        "variables": {},
    }

    for var, label in VARIABLES.items():
        cats = _ordered_categories(df, var)
        info = {"label": label, "categories": cats, "groups": {}, "pairs": {}}
        for c in cats:
            sub = df[df[var] == c]
            info["groups"][c] = {"n": int(len(sub)), "means": _means(sub), "shares": _shares(sub)}
        for a, b in permutations(cats, 2):
            sa, sb = df[df[var] == a], df[df[var] == b]
            small = min(len(sa), len(sb)) < MIN_N
            result = {}
            for area in AREAS:
                col = f"{area}_score"
                p = float(stats.mannwhitneyu(sa[col], sb[col]).pvalue)
                result[area] = {
                    "diff": round(float(sa[col].mean() - sb[col].mean()), 3),
                    "p": p,
                    "clear": bool((not small) and p < CLEAR_P),
                }
            info["pairs"][f"{a}|{b}"] = {"small_n": bool(small), "areas": result}
        out["variables"][var] = info
    return out


def save_insights(data: dict, path: Path = INSIGHTS_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_insights(path: Path = INSIGHTS_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    insights = build_insights(load_clustered())
    save_insights(insights)
    print(f"Saved {INSIGHTS_PATH} ({insights['n_total']} respondents)")