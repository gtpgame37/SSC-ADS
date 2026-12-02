"""Load and prepare the University of Anbar student stress survey.

Source: Mendeley Data, DOI 10.17632/428whwsk6c.2 (Version 2, 27 March 2026).
Run from the project root so the relative paths below resolve.
"""
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
LIKERT = {"Never": 1, "Rarely": 2, "Sometimes": 3, "Often": 4, "Always": 5}
ITEM_COLS = [f"Q{i}" for i in range(1, 16)]

# Item groupings supported by correlation, PCA and factor analysis in
# notebooks/02_cleaning_features.ipynb. Q14 cross-loads on several factors
# and is left out of dimension scores (it is still part of total_score).
# Dimension names are our own labels based on item wording.
DIMENSIONS = {
    "exam_sleep": ["Q1", "Q2", "Q5", "Q6", "Q15"],
    "study_difficulty": ["Q3", "Q4", "Q7", "Q8"],
    "financial": ["Q9", "Q10"],
    "social": ["Q11", "Q12", "Q13"],
}

STRESS_LABELS = {2: "Lower", 0: "Moderate", 1: "Higher"}
STRESS_ORDER = ["Lower", "Moderate", "Higher"]


def load_raw(path: Path = RAW_DIR / "Raw_dataset.xlsx") -> pd.DataFrame:
    """Raw survey: 4 demographic columns + 15 Likert items, items encoded 1-5."""
    df = pd.read_excel(path)
    df.columns = [c.strip() for c in df.columns]  # e.g. 'Gender ' has a trailing space

    demo = df.iloc[:, :4].copy()
    demo.columns = ["gender", "age", "marital_status", "stage"]
    for col in ["gender", "marital_status", "stage"]:
        demo[col] = demo[col].str.strip()
    # Only 7 respondents are Master/PhD, so group them for modelling.
    demo["stage_group"] = demo["stage"].where(
        demo["stage"].str.startswith("Stage"), "Postgraduate"
    )
    demo["age_group"] = pd.cut(
        demo["age"], bins=[16, 20, 22, 25, 60],
        labels=["17-20", "21-22", "23-25", "26+"]
    )

    items = df.iloc[:, 4:].copy()
    items.columns = ITEM_COLS
    items = items.apply(lambda s: s.str.strip().map(LIKERT))
    if items.isna().any().any():
        raise ValueError("Unmapped Likert label found in raw items")
    return pd.concat([demo, items], axis=1)


def add_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Add total and per-dimension mean scores (1-5 scale)."""
    out = df.copy()
    out["total_score"] = out[ITEM_COLS].sum(axis=1)
    for name, cols in DIMENSIONS.items():
        out[f"{name}_score"] = out[cols].mean(axis=1)
    return out


def load_clustered(path: Path = RAW_DIR / "Clustering_dataset.xlsx") -> pd.DataFrame:
    """Raw data plus the dataset authors' K-means 'Stress_Class' label.

    Row order of the three files was checked to match, so labels are attached by position.
    """
    df = load_raw()
    labels = pd.read_excel(path)["Stress_Class"]
    if len(labels) != len(df):
        raise ValueError("Row count mismatch between raw and clustering files")
    df["Stress_Class"] = labels.values
    df["stress_group"] = pd.Categorical(
        df["Stress_Class"].map(STRESS_LABELS), categories=STRESS_ORDER, ordered=True
    )
    return add_scores(df)


if __name__ == "__main__":
    data = load_clustered()
    print(data.shape)
    print(data.head())