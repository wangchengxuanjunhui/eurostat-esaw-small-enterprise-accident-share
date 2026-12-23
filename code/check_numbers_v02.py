# -*- coding: utf-8 -*-
"""round-005 候选 2 · 阶段 3 Manuscript_draft_v0.2 数值一致性与引文顺序断言。

只读 阶段2-Eurostat企业规模/results_stage2.json、
阶段2-Eurostat企业规模/sizeclass_panel_country_year.csv 与
阶段3-Eurostat企业规模/results_v02_supplement.json，不联网、不改数据。
所有断言必须全部通过。
"""
import json
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STAGE2 = HERE.parent / "阶段2-Eurostat企业规模"
RES = json.loads((STAGE2 / "results_stage2.json").read_text(encoding="utf-8"))
SUP = json.loads((HERE / "results_v02_supplement.json").read_text(encoding="utf-8"))
DF = pd.read_csv(STAGE2 / "sizeclass_panel_country_year.csv", encoding="utf-8-sig")
MS = (HERE / "Manuscript_draft_v0.2.md").read_text(encoding="utf-8")

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def near(a, b, tol=5e-5):
    return a is not None and abs(float(a) - float(b)) <= tol


# 1. 样本计数与剔除构成
main = DF[DF["eligible_main"] == 1]
check(len(DF) == 240 and len(main) == 205, "raw/main row counts")
for sev, n in (("FAT", 102), ("D_GE4", 103)):
    sel = main[main["severity"] == sev]
    check(len(sel) == n, f"{sev} main n")
    for yr, cnt in (("2021", 24), ("2022", 26), ("2023", 27), ("2024", 25 if sev == "FAT" else 26)):
        got = len(sel[sel["year"].astype(str) == yr])
        check(got == cnt, f"{sev} {yr} n={got} expected {cnt}")
ex = DF[DF["eligible_main"] == 0]
allunk = ex[ex["excluded_reason"] == "all_unk"]
noden = ex[ex["excluded_reason"] == "no_denominator"]
check(len(allunk) == 25 and len(noden) == 10, f"excluded counts {len(allunk)}/{len(noden)}")
check((allunk["severity"] == "FAT").sum() == 13 and (allunk["severity"] == "D_GE4").sum() == 12, "all_unk severity split")
check((noden["severity"] == "FAT").sum() == 5 and (noden["severity"] == "D_GE4").sum() == 5, "no_den split")
ie24 = DF[(DF["geo"] == "IE") & (DF["year"] == 2024) & (DF["severity"] == "FAT")].iloc[0]
check(near(ie24["unk_share"], 0.6897, 1e-4), "IE 2024 FAT unk_share")
pt_missing = sorted(DF[(DF["geo"] == "PT") & (DF["has_den"] == 0)]["year"].unique().tolist())
check(pt_missing == [2021, 2022, 2024], f"PT missing years {pt_missing}")
chcy_missing = sorted(DF[(DF["geo"].isin(["CH", "CY"])) & (DF["has_den"] == 0)]["year"].unique().tolist())
check(chcy_missing == [2021], f"CH/CY missing years {chcy_missing}")

# 2. 主结果（0–49 与 1–49 双口径）来自补充分析 JSON
a = SUP["A_dual_definition"]
fat, dge = a["FAT"], a["D_GE4"]
check(fat["n_country_years"] == 102 and dge["n_country_years"] == 103, "dual definition n")
for sev, rec, exp in (
    ("FAT", fat, {"0_49": (0.6047, 0.5198, 0.7027, 0.1429, 1.0),
                  "1_49": (0.5534, 0.4563, 0.6090, 0.1429, 1.0),
                  "c0": (0.6107, 0.5346, 0.7046),
                  "c1": (0.5496, 0.4693, 0.6005)}),
    ("D_GE4", dge, {"0_49": (0.3632, 0.2578, 0.4441, 0.1637, 0.5685),
                    "1_49": (0.3414, 0.2520, 0.4259, 0.1626, 0.5685),
                    "c0": (0.3946, 0.2657, 0.4648),
                    "c1": (0.3649, 0.2604, 0.4128)}),
):
    s0 = rec["share_0_49_incl0"]
    check(all(near(s0[k], v) for k, v in zip(("median", "q1", "q3", "min", "max"), exp["0_49"])), f"{sev} share_0_49")
    s1 = rec["share_1_49_excl0"]
    check(all(near(s1[k], v) for k, v in zip(("median", "q1", "q3", "min", "max"), exp["1_49"])), f"{sev} share_1_49")
    c0 = rec["country_level_medians_0_49"]
    check(all(near(c0[k], v) for k, v in zip(("median", "q1", "q3"), exp["c0"])), f"{sev} country 0_49")
    c1 = rec["country_level_medians_1_49_excl0"]
    check(all(near(c1[k], v) for k, v in zip(("median", "q1", "q3"), exp["c1"])), f"{sev} country 1_49")
check(fat["n0_gt_20pct_of_small49"] == 19 and fat["max_country_year_n0_share"] == "IE-2022", "FAT n0 flags")
check(dge["n0_gt_20pct_of_small49"] == 0 and dge["max_country_year_n0_share"] == "DK-2023", "DGE4 n0 flags")
check(near(fat["n_0_share_of_small49"]["median"], 0.0) and near(fat["n_0_share_of_small49"]["q3"], 0.1384)
      and near(fat["n_0_share_of_small49"]["max"], 0.6842), "FAT n0 share stats")
check(near(dge["n_0_share_of_small49"]["median"], 0.0059) and near(dge["n_0_share_of_small49"]["q3"], 0.0324)
      and near(dge["n_0_share_of_small49"]["max"], 0.1965), "DGE4 n0 share stats")

# 3. 年度中位（0–49 与 1–49）
year_exp = {
    "2021": {"FAT": (24, 0.6307, 0.4964, 0.7149, 0.1429, 0.8438, 0.5356, 0.5160),
             "D_GE4": (24, 0.3471, 0.2592, 0.4193, 0.1765, 0.5301, 0.5356, 0.3338)},
    "2022": {"FAT": (26, 0.5857, 0.5070, 0.6657, 0.3600, 0.8889, 0.5263, 0.5286),
             "D_GE4": (26, 0.3610, 0.2602, 0.4404, 0.1797, 0.5618, 0.5263, 0.3339)},
    "2023": {"FAT": (27, 0.6071, 0.5212, 0.7165, 0.3548, 1.0000, 0.5256, 0.5818),
             "D_GE4": (27, 0.3632, 0.2562, 0.4778, 0.1637, 0.5685, 0.5256, 0.3440)},
    "2024": {"FAT": (25, 0.6000, 0.5370, 0.7308, 0.2500, 0.8000, 0.5235, 0.5617),
             "D_GE4": (26, 0.3773, 0.2600, 0.4409, 0.1702, 0.5606, 0.5179, 0.3497)},
}
for yr, sevs in year_exp.items():
    for sev, vals in sevs.items():
        rec = RES["by_year"][yr][sev]
        s = rec["share_1_49_known"]
        e = rec["emp_share_1_49"]
        check(rec["n_countries"] == vals[0], f"{yr} {sev} n")
        check(near(s["median"], vals[1]) and near(s["q1"], vals[2]) and near(s["q3"], vals[3]), f"{yr} {sev} med/q1/q3")
        check(near(s["min"], vals[4]) and near(s["max"], vals[5]), f"{yr} {sev} min/max")
        check(near(e["median"], vals[6]), f"{yr} {sev} emp median")
        y0 = a[sev]["by_year_0_49"][yr]
        check(near(y0["median"], vals[1]), f"{yr} {sev} 0-49 median")
        y1 = a[sev]["by_year_1_49_excl0"][yr]
        check(near(y1["median"], vals[7]), f"{yr} {sev} 1-49 median")

# 4. 2023 两端国家（据 CSV 复核）
f23 = main[(main["year"] == 2023) & (main["severity"] == "FAT")].sort_values("share_1_49_known")
d23 = main[(main["year"] == 2023) & (main["severity"] == "D_GE4")].sort_values("share_1_49_known")
check(f23.iloc[0]["geo"] == "NL" and near(f23.iloc[0]["share_1_49_known"], 0.3548) and int(f23.iloc[0]["n_total"]) == 31, "FAT min NL")
check(f23.iloc[1]["geo"] == "LT" and near(f23.iloc[1]["share_1_49_known"], 0.3750) and int(f23.iloc[1]["n_total"]) == 32, "FAT 2nd LT")
check(f23.iloc[2]["geo"] == "CZ" and near(f23.iloc[2]["share_1_49_known"], 0.3846) and int(f23.iloc[2]["n_total"]) == 78, "FAT 3rd CZ")
check(f23.iloc[-1]["geo"] == "CY" and near(f23.iloc[-1]["share_1_49_known"], 1.0) and int(f23.iloc[-1]["n_total"]) == 14, "FAT max CY")
check(f23.iloc[-2]["geo"] == "IE" and near(f23.iloc[-2]["share_1_49_known"], 0.8824) and int(f23.iloc[-2]["n_total"]) == 40, "FAT 2nd IE")
check(f23.iloc[-3]["geo"] == "EL" and near(f23.iloc[-3]["share_1_49_known"], 0.8246) and int(f23.iloc[-3]["n_total"]) == 60, "FAT 3rd EL")
check(d23.iloc[0]["geo"] == "HR" and near(d23.iloc[0]["share_1_49_known"], 0.1637) and int(d23.iloc[0]["n_total"]) == 9161, "D_GE4 min HR")
check(d23.iloc[1]["geo"] == "LV" and near(d23.iloc[1]["share_1_49_known"], 0.1903), "D_GE4 2nd LV")
check(d23.iloc[2]["geo"] == "LT" and near(d23.iloc[2]["share_1_49_known"], 0.2076), "D_GE4 3rd LT")
check(d23.iloc[-1]["geo"] == "CY" and near(d23.iloc[-1]["share_1_49_known"], 0.5685), "D_GE4 max CY")
check(d23.iloc[-2]["geo"] == "FR" and near(d23.iloc[-2]["share_1_49_known"], 0.5234), "D_GE4 2nd FR")
check(d23.iloc[-3]["geo"] == "IT" and near(d23.iloc[-3]["share_1_49_known"], 0.5221), "D_GE4 3rd IT")

# 5. 同国年配对：事故份额 vs SBS 就业份额（表 5）
b = SUP["B_paired_employment"]
exp_b = {
    ("FAT", "caliber_0_49"): (102, 73, 71.6, 0.0890, -0.0040, 0.1960, 1.1855, 0.9920, 1.4123),
    ("FAT", "caliber_1_49_excl0"): (102, 56, 54.9, 0.0370, -0.0503, 0.1006, 1.0635, 0.9088, 1.2032),
    ("D_GE4", "caliber_0_49"): (103, 18, 17.5, -0.1871, -0.2897, -0.0273, 0.6900, 0.4845, 0.9380),
    ("D_GE4", "caliber_1_49_excl0"): (103, 12, 11.7, -0.1871, -0.2911, -0.0570, 0.6860, 0.4655, 0.8965),
}
for (sev, cal), e in exp_b.items():
    rec = b[sev][cal]
    d = rec["diff_share_minus_emp"]
    r = rec["ratio_share_over_emp"]
    check(rec["n_pairs"] == e[0] and rec["n_exceed"] == e[1] and near(rec["pct_exceed"], e[2], 1e-4), f"paired {sev} {cal} counts")
    check(near(d["median"], e[3]) and near(d["q1"], e[4]) and near(d["q3"], e[5]), f"paired {sev} {cal} diff")
    check(near(r["median"], e[6]) and near(r["q1"], e[7]) and near(r["q3"], e[8]), f"paired {sev} {cal} ratio")
fat0 = b["FAT"]["caliber_0_49"]
for yr, (n, ex, dm, rm) in {"2021": (24, 18, 0.0857, 1.1715), "2022": (26, 17, 0.1014, 1.2050),
                            "2023": (27, 19, 0.1257, 1.2180), "2024": (25, 19, 0.0858, 1.1690)}.items():
    rec = fat0["by_year"][yr]
    check(rec["n_pairs"] == n and rec["n_exceed"] == ex, f"paired FAT {yr} counts")
    check(near(rec["diff"]["median"], dm) and near(rec["ratio"]["median"], rm), f"paired FAT {yr} medians")
dge0 = b["D_GE4"]["caliber_0_49"]
for yr, ex in {"2021": 4, "2022": 4, "2023": 5, "2024": 5}.items():
    check(dge0["by_year"][yr]["n_exceed"] == ex, f"paired D_GE4 {yr} exceed")

# 6. 致命 vs 非致命（表 3，沿用阶段 2）
gap = RES["fatal_nonfatal_gap"]
check(gap["n_country_years"] == 102 and gap["n_countries"] == 27 and gap["fat_gt_dge4"] == 98, "gap counts")
check(near(gap["diff"]["median"], 0.2672) and near(gap["diff"]["q1"], 0.1883) and near(gap["diff"]["q3"], 0.3463), "gap diff")
check(near(gap["diff"]["min"], -0.2673) and near(gap["diff"]["max"], 0.5550), "gap diff range")
check(near(gap["ratio"]["median"], 1.7685) and near(gap["ratio"]["q1"], 1.4683) and near(gap["ratio"]["q3"], 2.2313), "gap ratio")
by_expect = {
    "2021": (24, 23, 0.2665, 0.2300, 0.3645, 1.8655, 1.4467, 2.3865),
    "2022": (26, 25, 0.2700, 0.1883, 0.3297, 1.8740, 1.4852, 2.2043),
    "2023": (27, 26, 0.2602, 0.1762, 0.3614, 1.7510, 1.4900, 2.1195),
    "2024": (25, 24, 0.2650, 0.1966, 0.3242, 1.7750, 1.4680, 2.2080),
}
for yr, e in by_expect.items():
    g = gap["by_year"][yr]
    check(g["n"] == e[0] and g["fat_gt_dge4"] == e[1], f"gap {yr} n")
    check(near(g["diff"]["median"], e[2]) and near(g["diff"]["q1"], e[3]) and near(g["diff"]["q3"], e[4]), f"gap {yr} diff")
    check(near(g["ratio"]["median"], e[5]) and near(g["ratio"]["q1"], e[6]) and near(g["ratio"]["q3"], e[7]), f"gap {yr} ratio")

# 7. 敏感性 A–G（表 4）
sens = RES["sensitivity"]
for sev, exp in (
    ("FAT", {"main_known": (102, 0.6047), "unk_gt_10pct_excluded": (79, 0.6042), "flag_b_excluded": (100, 0.6041),
             "lower_bound_denom_includes_unk": (102, 0.5918), "upper_bound_all_unk_to_small": (102, 0.6276)}),
    ("D_GE4", {"main_known": (103, 0.3632), "unk_gt_10pct_excluded": (95, 0.3601), "flag_b_excluded": (102, 0.3617),
               "lower_bound_denom_includes_unk": (103, 0.3333), "upper_bound_all_unk_to_small": (103, 0.4030)}),
):
    for key, (n, med) in exp.items():
        rec = sens[sev][key]
        nn = rec.get("n_country_years", rec.get("n"))
        check(nn == n and near(rec["median"], med), f"sens {sev} {key}: {nn}/{rec['median']}")
    mic = RES["pooled_2021_2024"][sev]["share_0_9_known"]
    check(near(mic["median"], 0.2918 if sev == "FAT" else 0.1117), f"{sev} micro median")
check(sens["FAT"]["unk_gt_10pct_list"] == ["AT-2021", "AT-2022", "AT-2023", "AT-2024", "CZ-2021", "CZ-2022", "CZ-2023", "CZ-2024",
                                             "DE-2021", "DE-2022", "DE-2023", "DE-2024", "DK-2021", "DK-2022", "DK-2023", "DK-2024",
                                             "IE-2022", "IE-2023", "IT-2021", "IT-2022", "MT-2021", "SK-2022", "SK-2024"], "FAT high UNK list")
check(sens["D_GE4"]["unk_gt_10pct_list"] == ["EL-2021", "EL-2022", "EL-2023", "EL-2024", "IE-2021", "IE-2022", "IE-2023", "IE-2024"], "D_GE4 high UNK list")
check(RES["stage1_crosscheck"]["n_compared"] == 105 and RES["stage1_crosscheck"]["n_match"] == 105, "stage1 crosscheck")

c = SUP["C_small_count_sensitivity"]
exp_c = {"10": (95, 0.6042), "20": (83, 0.6111), "30": (69, 0.6286), "50": (45, 0.6238)}
for k, (n, med) in exp_c.items():
    rec = c["FAT"]["excluded_by_threshold"][k]
    check(rec["kept_n"] == n and near(rec["median"], med), f"FAT count threshold {k}")
check(c["FAT"]["known_total"]["median"] == 47 and c["FAT"]["n_lt_20"] == 19 and c["FAT"]["n_lt_50"] == 57, "FAT known_total stats")
check(c["D_GE4"]["known_total"]["median"] == 23439 and c["D_GE4"]["known_total"]["min"] == 1314, "DGE4 known_total stats")

d = SUP["D_unknown_size_cutpoints"]
for k, (nf, nf_med, nn, nn_med) in {
    "unk_le_0.05": (76, 0.6020, 77, 0.3552),
    "unk_le_0.20": (91, 0.6111, 99, 0.3668),
    "unk_le_0.30": (100, 0.6047, 101, 0.3668),
}.items():
    rf = d["FAT"]["sensitivity"][k]
    rn = d["D_GE4"]["sensitivity"][k]
    check(rf["kept_n"] == nf and near(rf["median"], nf_med), f"FAT unk cutoff {k}")
    check(rn["kept_n"] == nn and near(rn["median"], nn_med), f"DGE4 unk cutoff {k}")
check(near(d["FAT"]["unk_share"]["median"], 0.0012) and near(d["FAT"]["unk_share"]["q3"], 0.0534)
      and near(d["FAT"]["unk_share"]["max"], 0.3438), "FAT unk share stats")
check(near(d["D_GE4"]["unk_share"]["median"], 0.0032) and near(d["D_GE4"]["unk_share"]["q3"], 0.0525)
      and near(d["D_GE4"]["unk_share"]["max"], 0.3409), "DGE4 unk share stats")

e = SUP["E_flags_p_b"]
check(e["FAT"]["p_flag_n"] == 0 and e["D_GE4"]["p_flag_n"] == 0, "p flags")
check(e["FAT"]["b_flag_list"] == ["EL-2023", "FR-2022"] and e["D_GE4"]["b_flag_list"] == ["FR-2022"], "b flags")

# 8. 摘要词数、关键词与引文顺序
abs_txt = MS.split("## Abstract", 1)[1].split("**Key words:**", 1)[0]
words = [w for w in re.split(r"\s+", abs_txt.strip()) if w]
check(150 <= len(words) <= 200, f"abstract words {len(words)}")
kw = MS.split("**Key words:**", 1)[1].split("\n", 1)[0].strip()
check(len([k for k in kw.split(",") if k.strip()]) == 6, "keywords != 6")
body = MS.split("## References", 1)[0]
marks = [int(m) for m in re.findall(r"\[(\d+(?:,\d+)*)\]", body) for m in m.split(",")]
seen = []
for m in marks:
    if m not in seen:
        seen.append(m)
check(seen == list(range(1, 17)), f"citation first-appearance order: {seen}")
refs = MS.split("## References", 1)[1]
ref_nums = [int(x) for x in re.findall(r"^(\d+)\. ", refs, flags=re.M)]
check(ref_nums == list(range(1, 17)), f"reference numbering {ref_nums}")

# 9. 关键数字与表述出现在稿件中
must = ["0.6047", "0.5198", "0.7027", "0.3632", "0.2578", "0.4441", "0.5272", "0.5256",
        "0.5534", "0.4563", "0.6090", "0.3414", "0.2520", "0.4259",
        "73 of 102", "71.6%", "0.0890", "1.1855", "56 of 102", "54.9%",
        "18 of 103", "17.5%", "0.1871", "0.6900",
        "0.2918", "0.1117", "98 of 102", "96.1%", "0.2672", "1.7685",
        "0.6042", "0.3601", "0.5918", "0.6276", "0.3333", "0.4030", "0.6041", "0.3617",
        "0.6020", "0.6111", "0.6286", "0.6238", "0.3552", "0.3668",
        "0.6107", "0.5346", "0.7046", "0.3946", "0.2657", "0.4648",
        "0.6842", "0.1965", "0.6897", "205", "102", "103"]
for s in must:
    check(s in MS, f"missing in manuscript: {s}")
check("small enterprises (0–49 employees)" in MS, "main definition label")
check("30 European countries × 4 years × 2 severities" in MS, "figure 1 raw rows")

print(f"abstract_words={len(words)} keywords={len(kw.split(','))} citations={len(marks)} first_order_ok={seen == list(range(1,17))}")
if fails:
    print("FAILS", len(fails))
    for f in fails:
        print(" -", f)
    raise SystemExit(1)
print("FAILS 0")
