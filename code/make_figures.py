"""Make every figure in paper.md from the processed CSVs in data/.
Usage (from the repo root): python code/make_figures.py
Needs pandas and matplotlib. Writes PNGs to figures/."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D, F = "data", "figures"
os.makedirs(F, exist_ok=True)

# Palette (validated default palette, light mode)
TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e3e3e3", "#ffffff"
BLUE, ORANGE, AQUA, RED, GRAY = "#257de0", "#f47230", "#00b894", "#ec4647", "#a8a8a8"
ORDINAL = {"Low": "#84b9f3", "Moderate": "#338ced", "High": "#1b64be", "Very high": "#0e3d7e"}
EXPO = ["Low", "Moderate", "High", "Very high"]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": TEXT,
    "axes.labelcolor": TEXT2, "axes.edgecolor": GRID, "axes.titlesize": 12,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.6, "axes.axisbelow": True, "figure.facecolor": SURF,
    "axes.facecolor": SURF, "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "savefig.dpi": 200, "savefig.bbox": "tight",
})


def source(fig, text):
    fig.text(0.01, -0.02, text, ha="left", va="top", fontsize=8, color=TEXT2)


def save(fig, name):
    fig.savefig(f"{F}/{name}.png")
    plt.close(fig)
    print("wrote", name)


# Fig 1. BLS: share of 2025 jobs and projected growth, by AI exposure group
bls = pd.read_csv(f"{D}/bls/bls_ai_exposure.csv")
g = bls.groupby("exp_cat")[["e25", "e35"]].sum().reindex(EXPO)
g["share"] = 100 * g.e25 / g.e25.sum()
g["growth"] = 100 * (g.e35 / g.e25 - 1)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for ax, col, title, fmt in [(axes[0], "share", "Share of US jobs in 2025", "{:.1f}%"),
                            (axes[1], "growth", "Projected job growth, 2025 to 2035", "{:.1f}%")]:
    bars = ax.bar(EXPO, g[col], color=[ORDINAL[e] for e in EXPO], width=0.62)
    for b, v in zip(bars, g[col]):
        ax.text(b.get_x() + b.get_width() / 2, v, fmt.format(v), ha="center", va="bottom", fontsize=9, color=TEXT)
    ax.set_title(title)
    ax.set_xlabel("BLS AI exposure group")
    ax.grid(axis="x", visible=False)
    ax.set_yticklabels([])
    ax.tick_params(axis="y", length=0)
source(fig, "Source: BLS Employment Projections 2025-35, AI exposure categories (831 occupations). Jobs summed within each group.")
save(fig, "fig01_bls_exposure_share_growth")

# Fig 2. BLS: biggest projected losses and gains inside the Very high exposure group
vh = bls[bls.exp_cat == "Very high"].sort_values("chg")
sel = pd.concat([vh.head(6), vh.tail(6)])
labels = sel.title.str.replace(", except legal, medical, and executive", "", regex=False)
fig, ax = plt.subplots(figsize=(9, 5))
cols = [RED if c < 0 else BLUE for c in sel.chg]
ax.barh(labels, sel.chg, color=cols, height=0.62)
for y, (v, p) in enumerate(zip(sel.chg, sel.pct)):
    ax.text(v + (4 if v > 0 else -4), y, f"{v:+.0f}k ({p:+.1f}%)", va="center",
            ha="left" if v > 0 else "right", fontsize=8.5, color=TEXT)
ax.axvline(0, color=TEXT2, linewidth=0.8)
ax.set_xlim(-230, 250)
ax.set_xlabel("Projected change in jobs, 2025 to 2035 (thousands)")
ax.set_title("Inside the most AI-exposed group: clerical jobs shrink, analytical jobs grow")
ax.grid(axis="y", visible=False)
source(fig, "Source: BLS Employment Projections 2025-35, occupations in the 'Very high' AI exposure group. Red = projected loss, blue = projected gain.")
save(fig, "fig02_bls_very_high_losses_gains")

# Fig 3. USAJOBS: share of federal ads with an AI tech term or AI tool, by year, with 95% interval
ai = pd.read_csv(f"{D}/usajobs/ai_scores_by_year.csv")
ai = ai[ai.group.str.fullmatch(r"\d{4}")].copy()
ai["year"] = ai.group.astype(int)
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.fill_between(ai.year, 100 * ai.ai_concept_tech_ci_low, 100 * ai.ai_concept_tech_ci_high, color=BLUE, alpha=0.15, linewidth=0)
ax.plot(ai.year, 100 * ai.share_ai_concept_tech, color=BLUE, linewidth=2, marker="o", markersize=6)
for x, v in zip(ai.year, ai.share_ai_concept_tech):
    ax.text(x, 100 * v + 0.12, f"{100*v:.2f}%", ha="center", fontsize=8.5, color=TEXT)
ax.axvline(2022.92, color=TEXT2, linestyle="--", linewidth=0.8)
ax.text(2022.95, 1.75, "ChatGPT\nlaunch", fontsize=8, color=TEXT2, va="top")
ax.set_ylim(0, 1.8)
ax.set_ylabel("% of sampled ads")
ax.set_title("US federal job ads naming an AI term or AI tool barely moved after ChatGPT")
ax.grid(axis="x", visible=False)
source(fig, "Source: USAJOBS coded (Loyola), 420 random ads a month, 5,040 a year. Band = 95% interval. 'AI tech term' or 'AI Specific tool' concept.")
save(fig, "fig03_usajobs_ai_terms")

# Fig 4. USAJOBS: share of ads by BLS exposure group of the occupation, by year
mix = pd.read_csv(f"{D}/usajobs/bls_exposure_mix.csv").set_index("bls_exposure")
years = [str(y) for y in range(2020, 2026)]
fig, ax = plt.subplots(figsize=(8, 4))
for e in EXPO:
    vals = 100 * mix.loc[e, years].astype(float)
    ax.plot([int(y) for y in years], vals, color=ORDINAL[e], linewidth=2, marker="o", markersize=5)
    nudge = {"Low": 1.3, "Moderate": -1.3}.get(e, 0)  # keep the two close end labels apart
    ax.text(2025.12, vals.iloc[-1] + nudge, f"{e} {vals.iloc[-1]:.0f}%", va="center", fontsize=9, color=TEXT)
ax.set_xticks(range(2020, 2026))
ax.set_xlim(2019.8, 2026.1)
ax.set_ylim(0, 55)
ax.set_ylabel("% of sampled ads")
ax.set_title("Federal ads for highly AI-exposed jobs fell in 2025, not in 2023")
ax.grid(axis="x", visible=False)
source(fig, "Source: USAJOBS coded sample joined to BLS AI exposure groups by 6-digit SOC (96.4% matched; unmatched ads not shown).")
save(fig, "fig04_usajobs_exposure_mix")

# Fig 5. USAJOBS: occupation groups, 2024 vs 2025
soc = pd.read_csv(f"{D}/usajobs/soc_major_group_mix.csv")
soc["absch"] = (soc["2025"] - soc["2024"]).abs()
top = soc.sort_values("absch", ascending=False).head(8).sort_values("2025")
fig, ax = plt.subplots(figsize=(8.5, 4.4))
for i, (a, b) in enumerate(zip(100 * top["2024"], 100 * top["2025"])):
    ax.plot([a, b], [i, i], color=GRID, linewidth=3, zorder=1)
ax.scatter(100 * top["2024"], range(len(top)), color=GRAY, s=60, zorder=2, label="2024", edgecolor=SURF, linewidth=1.5)
ax.scatter(100 * top["2025"], range(len(top)), color=BLUE, s=60, zorder=3, label="2025", edgecolor=SURF, linewidth=1.5)
for i, (a, b) in enumerate(zip(top["2024"], top["2025"])):
    ax.text(max(a, b) * 100 + 0.6, i, f"{100*a:.1f}% to {100*b:.1f}%", va="center", fontsize=8.5, color=TEXT)
ax.set_yticks(range(len(top)))
ax.set_yticklabels(top.group)
ax.set_xlim(0, 25)
ax.set_xlabel("% of sampled ads")
ax.set_title("Federal ads shifted from business and office jobs to healthcare in 2025")
ax.legend(loc="lower right")
ax.grid(axis="y", visible=False)
source(fig, "Source: USAJOBS coded sample, 2-digit SOC major groups. The 8 groups with the largest 2024-25 change.")
save(fig, "fig05_usajobs_occupation_shift")

# Fig 6. Indeed: monthly share of postings mentioning AI, US against other countries
ind = pd.read_csv(f"{D}/indeed/indeed_ai_share_monthly.csv", parse_dates=["date"])
fig, ax = plt.subplots(figsize=(9, 4.2))
for c in [c for c in ind.columns if c not in ("date", "US", "AU")]:
    ax.plot(ind.date, ind[c], color=GRAY, linewidth=1, alpha=0.8)
    ax.text(ind.date.iloc[-1] + pd.Timedelta(days=20), ind[c].iloc[-1], c, fontsize=7.5, color=TEXT2, va="center")
# Version 1.1: Australia highlighted beside the US
ax.plot(ind.date, ind.AU, color=ORANGE, linewidth=2.2)
ax.text(ind.date.iloc[-1] + pd.Timedelta(days=20), ind.AU.iloc[-1] + 0.1, "Australia", fontsize=9, color=ORANGE, va="center", fontweight="bold")
ax.plot(ind.date, ind.US, color=BLUE, linewidth=2.2)
ax.text(ind.date.iloc[-1] + pd.Timedelta(days=20), ind.US.iloc[-1] + 0.7, "US", fontsize=9, color=BLUE, va="center", fontweight="bold")
ax.axvline(pd.Timestamp("2022-11-30"), color=TEXT2, linestyle="--", linewidth=0.8)
ax.text(pd.Timestamp("2022-12-20"), ind.drop(columns="date").max().max() * 0.95, "ChatGPT launch", fontsize=8, color=TEXT2)
ax.set_ylabel("% of postings mentioning AI")
ax.set_title("On Indeed, AI mentions dipped in 2023, then rose to 2 to 3 times the 2022 level")
ax.grid(axis="x", visible=False)
source(fig, "Source: Indeed Hiring Lab AI Tracker (CC BY 4.0), monthly mean of the 7-day average share. India and Bangladesh are not covered.")
save(fig, "fig06_indeed_ai_share")

# Fig 7. O*NET: skill importance in Low vs Very high exposure jobs
sk = pd.read_csv(f"{D}/onet/onet_skill_importance_by_exposure.csv").sort_values("gap_vh_minus_low")
fig, ax = plt.subplots(figsize=(8, 4.4))
y = range(len(sk))
ax.hlines(y, sk.Low, sk["Very high"], color=GRID, linewidth=3, zorder=1)
ax.scatter(sk.Low, y, color=ORDINAL["Low"], s=60, zorder=2, label="Low exposure jobs", edgecolor=SURF, linewidth=1.5)
ax.scatter(sk["Very high"], y, color=ORDINAL["Very high"], s=60, zorder=3, label="Very high exposure jobs", edgecolor=SURF, linewidth=1.5)
for i, (v, gp) in enumerate(zip(sk["Very high"], sk.gap_vh_minus_low)):
    ax.text(v + 0.06, i, f"+{gp:.2f}", va="center", fontsize=8.5, color=TEXT)
ax.set_yticks(list(y))
ax.set_yticklabels(sk["Element Name"])
ax.set_xlim(1, 4.5)
ax.set_xlabel("Importance (1 = not important, 5 = extremely important), employment-weighted")
ax.set_title("AI-exposed jobs lean hardest on writing, reading and speaking")
ax.legend(loc="upper left")
ax.grid(axis="y", visible=False)
source(fig, "Source: O*NET 31.1 Skills (CC BY 4.0) joined to BLS AI exposure groups; weighted by 2025 employment. Labels = gap.")
save(fig, "fig09_onet_skill_gap")

# Fig 8. O*NET: share saying the job needs a bachelor's or higher
ed = pd.read_csv(f"{D}/onet/onet_edu_training_by_exposure.csv").set_index("exp_cat").reindex(EXPO)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
bars = ax.bar(EXPO, ed.pct_ba_plus, color=[ORDINAL[e] for e in EXPO], width=0.62)
for b, v in zip(bars, ed.pct_ba_plus):
    ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.1f}%", ha="center", fontsize=9, color=TEXT)
ax.set_title("AI-exposed jobs are degree jobs")
ax.set_ylabel("% of workers saying a bachelor's\nor higher is required")
ax.set_xlabel("BLS AI exposure group")
ax.set_ylim(0, 60)
ax.grid(axis="x", visible=False)
source(fig, "Source: O*NET 31.1 Education, Training and Experience (CC BY 4.0), weighted by 2025 employment.")
save(fig, "fig07_onet_education")

# Fig 9. Naukri: most common skill tags
nk = pd.read_csv(f"{D}/naukri/naukri_top_skills.csv").head(15).iloc[::-1]
fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.barh(nk.tagsAndSkills, nk.pct_ads, color=BLUE, height=0.62)
for i, v in enumerate(nk.pct_ads):
    ax.text(v + 0.3, i, f"{v:.1f}%", va="center", fontsize=8.5, color=TEXT)
ax.set_xlabel("% of ads with the skill tag")
ax.set_title("India (Naukri, late 2024): Python, machine learning and SQL lead")
ax.grid(axis="y", visible=False)
ax.set_xlim(0, 22)
source(fig, "Source: Naukri jobs dataset (Hugging Face, CC BY-NC 4.0), 13,679 unique ads, mostly data and tech roles.")
save(fig, "fig10_naukri_skills")

# Fig 10. Bangladesh LFS: 2022 vs 2024
lfs = pd.read_csv(f"{D}/bd_lfs/lfs_2022_vs_2024.csv", dtype=str)
def pick(ind, br):
    r = lfs[(lfs.indicator == ind) & (lfs.breakdown == br)].iloc[0]
    return float(r.value_2022), float(r.value_2024.split()[0])
rows = [
    ("Participation, all 15+", "Labour force participation rate 15+", "Total"),
    ("Participation, men", "Labour force participation rate 15+", "Male"),
    ("Participation, women", "Labour force participation rate 15+", "Female"),
    ("Participation, rural women", "Labour force participation rate 15+", "Rural female"),
    ("Participation, youth 15-29", "Labour force participation rate", "Age 15-29"),
    ("Participation, women graduates", "Labour force participation rate by education", "Tertiary female"),
    ("Youth not in work, school or training", "NEET rate, youth 15-29", "Total"),
]
vals = [pick(i, b) for _, i, b in rows][::-1]
names = [n for n, _, _ in rows][::-1]
tr = pick("Received vocational training in last 12 months", "Total")
fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [3, 1.1]})
for i, (a, b) in enumerate(vals):
    ax.plot([a, b], [i, i], color=GRID, linewidth=3, zorder=1)
    ax.text(max(a, b) + 1.5, i, f"{a:g}% to {b:g}%", va="center", fontsize=8.5, color=TEXT)
ax.scatter([v[0] for v in vals], range(len(vals)), color=GRAY, s=60, zorder=2, label="2022", edgecolor=SURF, linewidth=1.5)
ax.scatter([v[1] for v in vals], range(len(vals)), color=ORANGE, s=60, zorder=3, label="2024", edgecolor=SURF, linewidth=1.5)
ax.set_yticks(range(len(vals)))
ax.set_yticklabels(names)
ax.set_xlim(0, 100)
ax.set_xlabel("%")
ax.set_title("Bangladesh: women left the labour force")
ax.legend(loc="lower right")
ax.grid(axis="y", visible=False)
bars = ax2.bar(["2022", "2024"], tr, color=[GRAY, ORANGE], width=0.55)
for b, v in zip(bars, tr):
    ax2.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{v:g}%", ha="center", fontsize=9, color=TEXT)
ax2.set_title("Vocational training\nin the last 12 months")
ax2.set_ylabel("% of people 15+")
ax2.set_ylim(0, 1.8)
ax2.grid(axis="x", visible=False)
source(fig, "Source: BBS Labour Force Survey 2022 (Tables 5.3.1, 5.3.2, 9.6.1, 4.3.1) and 2024 (Tables 5.3.1, 5.3.2, 4.3.1; executive summary p. I).")
save(fig, "fig08_bd_lfs_2022_2024")

# Fig 11. Bdjobs: keyword shares
bk = pd.read_csv(f"{D}/bdjobs/bdjobs_keyword_shares.csv")
lab = {"sales_targets": "Sales or targets", "digital_marketing": "Digital marketing, SEO, social media",
       "english": "English", "communication": "Communication", "ai_terms_broad": "AI terms (broad, incl. bare 'AI')",
       "ai_terms_strict": "AI terms (strict)", "excel": "Excel", "ms_office": "MS Office", "python": "Python",
       "data_analysis": "Data analysis", "sql": "SQL"}
bk = bk.iloc[::-1]
fig, ax = plt.subplots(figsize=(7.5, 4.4))
ax.barh([lab[g] for g in bk.group], bk.pct_ads, color=ORANGE, height=0.62)
for i, v in enumerate(bk.pct_ads):
    ax.text(v + 0.2, i, f"{v:.2f}%", va="center", fontsize=8.5, color=TEXT)
ax.set_xlabel("% of unique ads mentioning the term")
ax.set_xlim(0, 15)
ax.set_title("Bangladesh (Bdjobs, 2025-26): sales dominates, AI is rare")
ax.grid(axis="y", visible=False)
source(fig, "Source: Career Bridge Bdjobs dataset (Mendeley Data, CC BY 4.0), 5,109 unique ads; title + short description + experience text.")
save(fig, "fig11_bdjobs_keywords")

# Fig 12. Bangladesh LFS: employment share by occupation, 2022 vs 2024
oc = pd.read_csv(f"{D}/bd_lfs/lfs_occupation_2022_vs_2024.csv")
oc = oc[oc.occupation_bsco2020 != "Others"].sort_values("total_2024_pct")
oc["name"] = oc.occupation_bsco2020.str.replace("Skilled agricultural forestry and fishery", "Skilled agriculture, forestry, fishery", regex=False)
fig, ax = plt.subplots(figsize=(9, 4.6))
y = range(len(oc))
ax.hlines(y, oc.total_2022_pct, oc.total_2024_pct, color=GRID, linewidth=3, zorder=1)
ax.scatter(oc.total_2022_pct, y, color=GRAY, s=60, zorder=2, label="2022", edgecolor=SURF, linewidth=1.5)
ax.scatter(oc.total_2024_pct, y, color=ORANGE, s=60, zorder=3, label="2024", edgecolor=SURF, linewidth=1.5)
for i, (a, b) in enumerate(zip(oc.total_2022_pct, oc.total_2024_pct)):
    ax.text(max(a, b) + 0.8, i, f"{a:g}% to {b:g}%", va="center", fontsize=8.5, color=TEXT)
ax.set_yticks(list(y))
ax.set_yticklabels(oc.name)
ax.set_xlim(0, 52)
ax.set_xlabel("% of employed people aged 15+")
ax.set_title("Bangladesh: technician and professional jobs shrank as a share of work")
ax.legend(loc="lower right")
ax.grid(axis="y", visible=False)
source(fig, "Source: BBS Labour Force Survey 2022 Table 6.2.1 (one decimal) and 2024 Table 6.2.1 (two decimals). BSCO 2020 major groups.")
save(fig, "fig12_bd_lfs_occupations")

# Fig 13. Bangladesh LFS: employment trend 2010-2024, with the 2022 survey-design break
tr = pd.read_csv(f"{D}/bd_lfs/lfs_employment_trend_2010_2024.csv")
xpos = {"2010": 2010, "2013": 2013, "2015-16": 2015.5, "2016-17": 2016.5, "2022": 2022, "2023": 2023, "2024": 2024}
tr["x"] = tr.year.astype(str).map(xpos)
pre, post = tr[tr.x < 2020], tr[tr.x > 2020]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
panels = [
    (axes[0], "Employed people, total and by sex", [("employed_total_m", "Total", BLUE), ("employed_male_m", "Men", AQUA), ("employed_female_m", "Women", ORANGE)]),
    (axes[1], "Employed people by sector", [("agriculture_m", "Agriculture", BLUE), ("service_m", "Services", AQUA), ("industry_m", "Industry", ORANGE)]),
]
for ax, title, series in panels:
    for col, name, colr in series:
        ax.plot(pre.x, pre[col], color=colr, linewidth=2, marker="o", markersize=5)
        ax.plot(post.x, post[col], color=colr, linewidth=2, marker="o", markersize=5)
        ax.plot([pre.x.iloc[-1], post.x.iloc[0]], [pre[col].iloc[-1], post[col].iloc[0]], color=colr, linewidth=1, linestyle=":")
        ax.text(2024.3, post[col].iloc[-1], f"{name} {post[col].iloc[-1]:g}m", va="center", fontsize=8.5, color=TEXT)
    ax.axvspan(2017.2, 2021.6, color=GRID, alpha=0.45, linewidth=0)
    lab_y, lab_va = (3, "bottom") if ax is axes[0] else (76, "top")  # keep the label clear of the lines
    ax.text(2019.4, lab_y, "survey\ndesign\nchanged", ha="center", va=lab_va, fontsize=8, color=TEXT2)
    ax.set_title(title)
    ax.set_xticks([2010, 2013, 2015.5, 2016.5, 2022, 2023, 2024])
    ax.set_xticklabels(["2010", "2013", "2015-16", "2016-17", "2022", "2023", "2024"], rotation=45, fontsize=8.5)
    ax.set_xlim(2009.3, 2027.6)
    ax.grid(axis="x", visible=False)
axes[0].set_ylim(0, 78)
axes[0].set_ylabel("Million people aged 15+")
source(fig, "Source: BBS Labour Force Survey 2024, Figures 6.6 and 6.7 (values as printed). LFS 2022 was the first round drawn from the 2022 census frame,\nso levels before and after the shaded gap are not strictly comparable.")
save(fig, "fig13_bd_lfs_employment_trend")

# Fig 14. Bangladesh LFS: unemployment rate by education, 2022 vs 2024, all and women
ue = pd.read_csv(f"{D}/bd_lfs/lfs_unemployment_by_education_2022_vs_2024.csv")
ue = ue[~ue.education.isin(["Others"])]
names = ["None", "Primary", "Secondary", "Higher\nsec.", "Tertiary", "All"]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
import numpy as np
xx = np.arange(len(ue))
for ax, (c22, c24, title) in zip(axes, [("unemp_rate_total_2022_pct", "unemp_rate_total_2024_pct", "Everyone aged 15+"),
                                         ("unemp_rate_female_2022_pct", "unemp_rate_female_2024_pct", "Women aged 15+")]):
    w = 0.38
    b1 = ax.bar(xx - w / 2 - 0.01, ue[c22], width=w, color=GRAY, label="2022")
    b2 = ax.bar(xx + w / 2 + 0.01, ue[c24], width=w, color=ORANGE, label="2024")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3, f"{b.get_height():g}", ha="center", fontsize=7.5, color=TEXT)
    ax.set_xticks(xx)
    ax.set_xticklabels(names, fontsize=8.5)
    ax.set_title(title)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Unemployment rate (%)")
axes[0].set_ylim(0, 23)
axes[0].legend(loc="upper left")
fig.suptitle("Bangladesh: graduates have the highest unemployment rate, and it rose", x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.03)
source(fig, "Source: BBS Labour Force Survey 2022 and 2024, Table 8.4.1 (unemployment rate by education). 'Others' (4.87% to 4.52%) not shown.")
save(fig, "fig14_bd_lfs_unemployment_education")

# Fig 15 (version 1.1). Bangladesh: where Bdjobs ads are against where unemployed people are, by division
dv = pd.read_csv(f"{D}/bdjobs/bdjobs_ads_by_division.csv").dropna(subset=["pct_of_unemployed_2024"])
dv = dv.sort_values("pct_of_unemployed_2024")
fig, ax = plt.subplots(figsize=(9, 4.4))
yy = np.arange(len(dv))
h = 0.38
b1 = ax.barh(yy + h / 2 + 0.01, dv.pct_of_ads_naming_one_division, height=h, color=BLUE, label="Share of Bdjobs ads (2025-26)")
b2 = ax.barh(yy - h / 2 - 0.01, dv.pct_of_unemployed_2024, height=h, color=ORANGE, label="Share of unemployed people (LFS 2024)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_width() + 0.8, b.get_y() + b.get_height() / 2, f"{b.get_width():.1f}%", va="center", fontsize=8, color=TEXT)
ax.set_yticks(yy)
ax.set_yticklabels(dv.division)
ax.set_xlim(0, 90)
ax.set_xlabel("% of the Bangladesh total")
ax.grid(axis="y", visible=False)
ax.legend(loc="lower right")
ax.set_title("Bangladesh: 80% of job ads name Dhaka division, which has 26% of the unemployed")
source(fig, "Sources: Bdjobs ads that name places in exactly one division (4,114 of 5,109; see code/bdjobs_divisions.py); BBS LFS 2024, Table 8.7.1.\nAds for 'Anywhere in Bangladesh' (730), several divisions (177), abroad (63) or no place (25) are left out.")
save(fig, "fig15_bd_ads_vs_unemployed_by_division")
