# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat enterprise-size-share manuscript v0.2.

All plotted values are read from the stage-2 outputs and asserted against the
manuscript values. Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB
LZW) and figures/figure_sources.json.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
ST2 = BASE / "阶段2-Eurostat企业规模"
OUT = Path(__file__).parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
sup = json.loads((Path(__file__).parent / "results_v02_supplement.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "sizeclass_panel_country_year.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

sources = {"manuscript": "Manuscript_draft_v0.2.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ---------------------------------------------------------------- assertions
main = panel[panel["eligible_main"] == 1].copy()
assert res["n_rows_total"] == 240 and res["n_rows_main"] == 205
assert len(main) == 205 and len(panel) == 240
assert main["severity"].value_counts().to_dict() == {"D_GE4": 103, "FAT": 102}
by_year = res["by_year"]
for y in ("2021", "2022", "2023", "2024"):
    assert by_year[y]["FAT"]["n_countries"] == int(main[(main.year == int(y)) & (main.severity == "FAT")].shape[0])
    assert by_year[y]["D_GE4"]["n_countries"] == int(main[(main.year == int(y)) & (main.severity == "D_GE4")].shape[0])
assert [by_year[y]["FAT"]["n_countries"] for y in ("2021", "2022", "2023", "2024")] == [24, 26, 27, 25]
assert [by_year[y]["D_GE4"]["n_countries"] for y in ("2021", "2022", "2023", "2024")] == [24, 26, 27, 26]

excl = panel[panel["eligible_main"] == 0]
assert len(excl) == 35
assert excl["excluded_reason"].value_counts().to_dict() == {"all_unk": 25, "no_denominator": 10}
all_unk = excl[excl.excluded_reason == "all_unk"]
no_den = excl[excl.excluded_reason == "no_denominator"]
assert sorted(all_unk.geo.unique()) == ["FI", "IE", "IS", "NO"]
assert len(all_unk[all_unk.geo.isin(["FI", "IS", "NO"])]) == 24
assert len(all_unk[(all_unk.geo == "IE") & (all_unk.year == 2024) & (all_unk.severity == "FAT")]) == 1
assert sorted(no_den.geo.unique()) == ["CH", "CY", "PT"]
assert no_den.groupby(["geo", "year"]).size().to_dict() == {
    ("CH", 2021): 2, ("CY", 2021): 2,
    ("PT", 2021): 2, ("PT", 2022): 2, ("PT", 2024): 2,
}
assert all_unk.severity.value_counts().to_dict() == {"FAT": 13, "D_GE4": 12}
assert no_den.severity.value_counts().to_dict() == {"FAT": 5, "D_GE4": 5}

gap = res["fatal_nonfatal_gap"]
assert gap["n_country_years"] == 102 and gap["n_countries"] == 27
assert gap["fat_gt_dge4"] == 98
assert round(gap["diff"]["median"], 4) == 0.2672 and round(gap["ratio"]["median"], 4) == 1.7685

# ---------------------------------------------------------------- Figure 1
fig, ax = plt.subplots(figsize=(9.8, 7.2))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")


def box(x, y, w, h, text, fc="#eef4fb", ec="#2c5aa0", fs=8.2, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                linewidth=0.9, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.42)


def arrow(x1, y1_, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1_), (x2, y2), arrowstyle="-|>", mutation_scale=10,
                                 linewidth=0.9, color="#333333", shrinkA=0, shrinkB=0))


box(5, 80, 90, 14,
    "Eurostat accident counts (hsw_n2_05) and SBS employment by enterprise size (sbs_sc_ovw), 2021–2024\n"
    "30 countries × 4 years × 2 severities (FAT; non-fatal with >3 days of absence, D_GE4)\n"
    "Raw country-year-severity rows: 240 (120 fatal, 120 non-fatal)",
    fc="#e8f0fb", fs=8.4)

box(3, 57, 45, 15,
    "Excluded: unknown-size share > 0.5\n"
    "25 rows (13 fatal, 12 non-fatal)\n"
    "Finland, Iceland, Norway: all rows (24)\n"
    "Ireland 2024 fatal: unknown share 0.6897",
    fc="#fdecea", ec="#b23b3b", fs=7.9)

box(52, 57, 45, 15,
    "Excluded: incomplete SBS size-class employment\n"
    "10 rows (5 fatal, 5 non-fatal)\n"
    "Switzerland, Cyprus: 2021 (both severities)\n"
    "Portugal: 2021, 2022, 2024 (both severities)",
    fc="#fff6e5", ec="#b26a00", fs=7.9)

box(5, 34, 90, 15,
    "Main sample: 205 country-year-severity rows (102 fatal, 103 non-fatal)\n"
    "Fatal countries by year: 24 (2021), 26 (2022), 27 (2023), 25 (2024)\n"
    "Non-fatal countries by year: 24 (2021), 26 (2022), 27 (2023), 26 (2024)",
    fc="#e4f2e8", ec="#2e7d32", fs=8.3, bold=True)

box(5, 8, 90, 17,
    "Paired fatal and non-fatal shares within the same country-year: 102 pairs in 27 countries\n"
    "Fatal share > non-fatal share in 98 / 102 pairs (96.1%)\n"
    "Median difference 0.2672 (IQR 0.1883–0.3463); median ratio 1.7685 (IQR 1.4683–2.2313)\n"
    "Four negative pairs: Luxembourg 2021, 2024; Netherlands 2022, 2023",
    fc="#eef2f7", ec="#44546a", fs=8.0)

arrow(50, 80, 26, 72.5)
arrow(50, 80, 74, 72.5)
arrow(26, 57, 50, 49.6)
arrow(74, 57, 50, 49.6)
arrow(50, 34, 50, 25.6)

ax.text(50, 97.5, "Figure 1. Flow diagram of sample construction", ha="center", va="center",
        fontsize=11.5, fontweight="bold")
save(fig, "Figure1", {
    "sources": ["阶段2-Eurostat企业规模/results_stage2.json",
                "阶段2-Eurostat企业规模/sizeclass_panel_country_year.csv"],
    "values": {"raw_rows": 240, "excluded_unknown": 25, "excluded_unknown_fatal": 13,
               "excluded_unknown_nonfatal": 12, "excluded_denominator": 10,
               "excluded_denominator_fatal": 5, "excluded_denominator_nonfatal": 5,
               "main_rows": 205, "main_fatal": 102, "main_nonfatal": 103,
               "countries_by_year_fatal": [24, 26, 27, 25],
               "countries_by_year_nonfatal": [24, 26, 27, 26],
               "paired_country_years": 102, "paired_countries": 27,
               "fat_gt_dge4": 98, "median_diff": 0.2672, "median_ratio": 1.7685,
               "negative_pairs": ["LU 2021", "LU 2024", "NL 2022", "NL 2023"]},
    "note": "Figure legend corrected in Manuscript_draft_v0.2.md: Portugal excluded for both "
            "severities in 2021, 2022 and 2024 (5 fatal + 5 non-fatal = 10 rows), together "
            "with Switzerland and Cyprus in 2021.",
})

# ---------------------------------------------------------------- Figure 2
y23 = main[main.year == 2023]
piv = y23.pivot_table(index="geo", columns="severity", values="share_1_49_known")
emp23 = y23.groupby("geo")["emp_share_1_49"].first()
piv["emp"] = emp23
piv = piv.sort_values("FAT", ascending=True)  # plotted bottom-up

assert len(piv) == 27
assert round(piv.loc["CY", "FAT"], 4) == 1.0000
assert round(piv.loc["NL", "FAT"], 4) == 0.3548
assert round(piv.loc["IE", "FAT"], 4) == 0.8824
assert round(piv.loc["EL", "FAT"], 4) == 0.8246
assert round(piv.loc["HR", "D_GE4"], 4) == 0.1637
assert round(piv.loc["CY", "D_GE4"], 4) == 0.5685
assert round(piv.loc["FR", "D_GE4"], 4) == 0.5234
assert round(piv.loc["IT", "D_GE4"], 4) == 0.5221

fig, ax = plt.subplots(figsize=(8.6, 9.6))
yy = np.arange(len(piv))
for i, (geo, row) in enumerate(piv.iterrows()):
    xs = [row["D_GE4"], row["FAT"]]
    ax.plot(xs, [i, i], color="0.82", lw=3.2, solid_capstyle="round", zorder=1)
ax.scatter(piv["FAT"], yy, s=46, color="#c0504d", zorder=4, label="Fatal accidents (FAT)")
ax.scatter(piv["D_GE4"], yy, s=46, color="#4c78a8", marker="s", zorder=4,
           label="Non-fatal accidents (D_GE4)")
ax.scatter(piv["emp"], yy, s=48, facecolor="white", edgecolor="#2e7d32", marker="D",
           linewidth=1.3, zorder=5, label="Employment share (SBS)")
ax.set_yticks(yy)
ax.set_yticklabels(piv.index, fontsize=8.5)
ax.set_ylim(-0.6, len(piv) - 0.4)
ax.set_xlim(0.10, 1.04)
ax.set_xlabel("Share of accidents in enterprises with 0–49 employees (known enterprise size)\n"
              "2023, 27 countries: fatal median 0.6071 · non-fatal median 0.3632 · "
              "employment median 0.5256")
ax.set_ylabel("Country (ordered by fatal share)")
ax.grid(True, axis="x", color="0.9", lw=0.6, zorder=0)
ax.set_axisbelow(True)
leg = ax.legend(loc="lower right", fontsize=8.2, frameon=True, framealpha=0.95)
ax.set_title("Figure 2. Share of accidents in small enterprises and employment share, 2023 (27 countries)",
             fontsize=10.6, fontweight="bold", pad=10)
fig.tight_layout()
save(fig, "Figure2", {
    "sources": ["阶段2-Eurostat企业规模/results_stage2.json",
                "阶段2-Eurostat企业规模/sizeclass_panel_country_year.csv"],
    "values": {"year": 2023, "n_countries": 27,
               "fatal_median": 0.6071, "nonfatal_median": 0.3632, "employment_median": 0.5256,
               "fatal_min": {"country": "NL", "value": 0.3548},
               "fatal_max": {"country": "CY", "value": 1.0},
               "nonfatal_min": {"country": "HR", "value": 0.1637},
               "nonfatal_max": {"country": "CY", "value": 0.5685}},
})

# ---------------------------------------------------------------- Figure 3
diffs, labels = [], []
for y in ("2021", "2022", "2023", "2024"):
    for geo, v in gap["by_year"][y]["detail"].items():
        diffs.append(v["diff"])
        labels.append((y, geo, v["diff"], v["ratio"]))
diffs = np.array(diffs)
assert len(diffs) == 102
assert int((diffs > 0).sum()) == 98 and int((diffs < 0).sum()) == 4
assert abs(np.median(diffs) - gap["diff"]["median"]) < 5e-5
neg = [(y, g, d) for y, g, d, r in labels if d < 0]
assert sorted((g, y) for y, g, d in neg) == [("LU", "2021"), ("LU", "2024"), ("NL", "2022"), ("NL", "2023")]

fig, ax = plt.subplots(figsize=(9.4, 5.6))
bins = np.arange(-0.30, 0.625, 0.05)
counts, edges, patches = ax.hist(diffs, bins=bins, color="#9fb8d8", edgecolor="#41587a",
                                 linewidth=0.8, zorder=3)
ax.set_ylim(0, 23)
ax.axvline(0, color="#c0504d", lw=1.6, zorder=4)
ax.axvline(gap["diff"]["median"], color="#222222", lw=1.4, ls="--", zorder=5)
ax.text(gap["diff"]["median"] + 0.008, 22.4,
        f"Median = {gap['diff']['median']:.4f}\n(IQR {gap['diff']['q1']:.4f}–{gap['diff']['q3']:.4f})",
        fontsize=8.2, va="top")
ax.text(-0.008, 22.4, "0", color="#c0504d", fontsize=8.5, ha="right", va="top")
# list the four negative pairs in the empty upper-left region, arrows to their bars
neg_sorted = sorted(neg, key=lambda t: t[2])
text_y = [16.5, 13.0, 9.5, 6.0]
for (y, g, d), ty in zip(neg_sorted, text_y):
    idx = np.searchsorted(edges, d, side="right") - 1
    idx = min(max(idx, 0), len(counts) - 1)
    ax.annotate(f"{g} {y} ({d:.4f})", xy=(d, counts[idx] + 0.35), xytext=(-0.315, ty),
                fontsize=7.8, ha="left", va="center", color="#7a1f1f",
                arrowprops=dict(arrowstyle="-|>", lw=0.75, color="#7a1f1f",
                                shrinkA=2, shrinkB=2))
ax.set_xlabel("Difference in share of accidents in small enterprises (fatal share − non-fatal share)")
ax.set_ylabel("Paired country-years (n)")
ax.set_xlim(-0.33, 0.62)
ax.grid(True, axis="y", color="0.9", lw=0.6, zorder=0)
ax.set_axisbelow(True)
ax.set_title("Figure 3. Within-country-year difference between fatal and non-fatal shares, "
             "102 paired country-years, 2021–2024",
             fontsize=10.4, fontweight="bold", pad=10)
fig.tight_layout()
save(fig, "Figure3", {
    "sources": ["阶段2-Eurostat企业规模/results_stage2.json"],
    "values": {"n_paired": 102, "n_positive": 98, "n_negative": 4,
               "median_diff": 0.2672, "q1": 0.1883, "q3": 0.3463,
               "min": -0.2673, "max": 0.555,
               "negative_pairs": ["LU 2021 (-0.2673)", "NL 2022 (-0.0656)",
                                  "NL 2023 (-0.0586)", "LU 2024 (-0.1505)"]},
})

# ---------------------------------------------------------------- Figure 4
sens = res["sensitivity"]
rows = [
    ("Main analysis (known-size share)",
     sens["FAT"]["main_known"]["median"], sens["FAT"]["main_known"]["n"],
     sens["D_GE4"]["main_known"]["median"], sens["D_GE4"]["main_known"]["n"]),
    ("A. Excluding unknown-size share >10%",
     sens["FAT"]["unk_gt_10pct_excluded"]["median"], sens["FAT"]["unk_gt_10pct_excluded"]["n"],
     sens["D_GE4"]["unk_gt_10pct_excluded"]["median"], sens["D_GE4"]["unk_gt_10pct_excluded"]["n"]),
    ("B. Lower bound (unknown in denominator)",
     sens["FAT"]["lower_bound_denom_includes_unk"]["median"], sens["FAT"]["lower_bound_denom_includes_unk"]["n"],
     sens["D_GE4"]["lower_bound_denom_includes_unk"]["median"], sens["D_GE4"]["lower_bound_denom_includes_unk"]["n"]),
    ("B. Upper bound (all unknown to small)",
     sens["FAT"]["upper_bound_all_unk_to_small"]["median"], sens["FAT"]["upper_bound_all_unk_to_small"]["n"],
     sens["D_GE4"]["upper_bound_all_unk_to_small"]["median"], sens["D_GE4"]["upper_bound_all_unk_to_small"]["n"]),
    ("C. Excluding series-break flag (b)",
     sens["FAT"]["flag_b_excluded"]["median"], sens["FAT"]["flag_b_excluded"]["n"],
     sens["D_GE4"]["flag_b_excluded"]["median"], sens["D_GE4"]["flag_b_excluded"]["n"]),
    ("D. Micro enterprises (0–9 employees)",
     res["pooled_2021_2024"]["FAT"]["share_0_9_known"]["median"],
     res["pooled_2021_2024"]["FAT"]["share_0_9_known"]["n"],
     res["pooled_2021_2024"]["D_GE4"]["share_0_9_known"]["median"],
     res["pooled_2021_2024"]["D_GE4"]["share_0_9_known"]["n"]),
    ("E. Excluding the 0-employee class (1–49 employees)",
     sup["A_dual_definition"]["FAT"]["share_1_49_excl0"]["median"],
     sup["A_dual_definition"]["FAT"]["share_1_49_excl0"]["n"],
     sup["A_dual_definition"]["D_GE4"]["share_1_49_excl0"]["median"],
     sup["A_dual_definition"]["D_GE4"]["share_1_49_excl0"]["n"]),
]
pooled = res["pooled_2021_2024"]
assert round(pooled["FAT"]["share_0_9_known"]["median"], 4) == 0.2918
assert round(pooled["D_GE4"]["share_0_9_known"]["median"], 4) == 0.1117
assert round(pooled["FAT"]["emp_share_1_49"]["median"], 4) == 0.5272
assert round(pooled["D_GE4"]["emp_share_1_49"]["median"], 4) == 0.5256
assert [round(r[1], 4) for r in rows] == [0.6047, 0.6042, 0.5918, 0.6276, 0.6041, 0.2918, 0.5534]
assert [round(r[3], 4) for r in rows] == [0.3632, 0.3601, 0.3333, 0.4030, 0.3617, 0.1117, 0.3414]
assert [r[2] for r in rows] == [102, 79, 102, 102, 100, 102, 102]
assert [r[4] for r in rows] == [103, 95, 103, 103, 102, 103, 103]

fig, ax = plt.subplots(figsize=(9.4, 5.2))
yy = np.arange(len(rows))[::-1]
for i, (lab, fm, fn, nm, nn) in zip(yy, rows):
    ax.plot([nm, fm], [i, i], color="0.84", lw=3.0, solid_capstyle="round", zorder=1)
    ax.scatter(fm, i, s=58, color="#c0504d", zorder=4)
    ax.scatter(nm, i, s=58, color="#4c78a8", marker="s", zorder=4)
    ax.text(fm, i + 0.24, f"{fm:.4f} (n={fn})", fontsize=7.8, ha="center", va="bottom", color="#8c2f2c")
    ax.text(nm, i - 0.26, f"{nm:.4f} (n={nn})", fontsize=7.8, ha="center", va="top", color="#2f5d8a")
ax.axvline(0.5272, color="#2e7d32", lw=1.2, ls="--", zorder=2)
ax.text(0.545, 6.98,
        "Employment share (SBS):\n0.5272 fatal, 0.5256 non-fatal",
        fontsize=7.4, color="#2e7d32", va="top", ha="left", linespacing=1.3)
ax.set_yticks(yy)
ax.set_yticklabels([r[0] for r in rows], fontsize=8.8)
ax.set_xlim(0.03, 0.86)
ax.set_ylim(-0.7, len(rows))
ax.set_xlabel("Median share of accidents in small enterprises (pooled 2021–2024)")
ax.grid(True, axis="x", color="0.9", lw=0.6, zorder=0)
ax.set_axisbelow(True)
handles = [Line2D([0], [0], marker="o", color="w", markerfacecolor="#c0504d", markersize=8, label="Fatal (FAT)"),
           Line2D([0], [0], marker="s", color="w", markerfacecolor="#4c78a8", markersize=8, label="Non-fatal (D_GE4)")]
ax.legend(handles=handles, loc="lower right", fontsize=8.4, frameon=True, framealpha=0.95)
ax.set_title("Figure 4. Sensitivity of median shares to unknown-size handling, break flags "
             "and the small-enterprise definition",
             fontsize=10.3, fontweight="bold", pad=10)
fig.tight_layout()
save(fig, "Figure4", {
    "sources": ["阶段2-Eurostat企业规模/results_stage2.json"],
    "values": {"rows": [{"analysis": r[0], "fatal_median": r[1], "fatal_n": r[2],
                         "nonfatal_median": r[3], "nonfatal_n": r[4]} for r in rows],
               "employment_median_fatal": 0.5272, "employment_median_nonfatal": 0.5256},
})

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", OUT / "figure_sources.json")
