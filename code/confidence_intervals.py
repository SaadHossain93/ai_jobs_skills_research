"""95% confidence intervals for the Bdjobs and Naukri keyword shares (version 1.1).
Usage (from the repo root): python code/confidence_intervals.py
Uses the Wilson score interval, which stays inside 0-100% for very small shares.
Writes data/bdjobs/bdjobs_keyword_shares_ci.csv, data/naukri/naukri_keyword_shares_ci.csv
and data/naukri/naukri_top_skills_ci.csv."""
import math
import pandas as pd

Z = 1.959964
N_BDJOBS, N_NAUKRI = 5109, 13679


def wilson(p, n, z=Z):
    """p is a share between 0 and 1; returns (low, high) as shares."""
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def add_ci(df, pct_col, n):
    lo, hi = zip(*[wilson(v / 100, n) for v in df[pct_col]])
    df["ci95_low"] = [round(x * 100, 2) for x in lo]
    df["ci95_high"] = [round(x * 100, 2) for x in hi]
    df["n_ads"] = n
    return df


bd = pd.read_csv("data/bdjobs/bdjobs_keyword_shares.csv")
bd["pct_ads"] = bd["ads"] / N_BDJOBS * 100  # exact share from the counts
bd = add_ci(bd, "pct_ads", N_BDJOBS)
bd["pct_ads"] = bd["pct_ads"].round(2)
bd.to_csv("data/bdjobs/bdjobs_keyword_shares_ci.csv", index=False)

nk = pd.read_csv("data/naukri/naukri_keyword_shares.csv").rename(columns={"Unnamed: 0": "group"})
nk = add_ci(nk, "pct_ads", N_NAUKRI)
nk.to_csv("data/naukri/naukri_keyword_shares_ci.csv", index=False)

sk = pd.read_csv("data/naukri/naukri_top_skills.csv").dropna(subset=["pct_ads"])
sk = add_ci(sk, "pct_ads", N_NAUKRI)
sk.to_csv("data/naukri/naukri_top_skills_ci.csv", index=False)

print(bd.to_string(index=False))
print(nk.to_string(index=False))
print(sk.head(8).to_string(index=False))
