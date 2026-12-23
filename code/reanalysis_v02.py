# -*- coding: utf-8 -*-
"""round-005 候选 2 · 阶段 3 v0.2 补充分析（回应 Gate B P0/P1）。

只读 阶段2-Eurostat企业规模/sizeclass_panel_country_year.csv（无联网），
不修改任何原文件；输出：
  - results_v02_supplement.json
  - Table_S1_country_year_full.md
  - Table_S1_country_year_full.csv

覆盖：
  A 双口径（0–49 含 0 人档 vs 1–49 剔除 0 人档）与 n_0 占比
  B 同国年配对：事故份额 vs SBS 就业份额 的差值/比值/超出比例
  C 小计数敏感性（known_total 下限）
  D 未知规模切点（>5/10/20/30%）与 unk_share 分布
  E p 旗标频次与剔除敏感性；b 旗标
  F 国家级数据质量汇总
  G Table S1 全量国家年表（240 行，含排除行）
"""
import csv
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "阶段2-Eurostat企业规模" / "sizeclass_panel_country_year.csv"
OUT_JSON = HERE / "results_v02_supplement.json"
OUT_MD = HERE / "Table_S1_country_year_full.md"
OUT_CSV = HERE / "Table_S1_country_year_full.csv"


def dist(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return {"n": 0}
    def q(p):
        idx = (len(xs) - 1) * p
        lo = int(idx)
        hi = min(lo + 1, len(xs) - 1)
        return xs[lo] + (xs[hi] - xs[lo]) * (idx - lo)
    return {
        "n": len(xs),
        "median": round(st.median(xs), 4),
        "q1": round(q(0.25), 4),
        "q3": round(q(0.75), 4),
        "min": round(xs[0], 4),
        "max": round(xs[-1], 4),
    }


def fnum(x):
    return float(x) if x not in ("", None) else None


def load():
    rows = []
    with SRC.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            row = dict(r)
            for k in ("year", "n_total", "n_0", "n_1_9", "n_10_49", "n_50_249", "n_ge250",
                      "n_unk", "known_total", "has_den", "eligible_main"):
                row[k] = int(row[k])
            for k in ("unk_share", "share_1_49_known", "share_1_49_lower", "share_1_49_upper",
                      "share_0_9_known", "emp_0_9", "emp_10_19", "emp_20_49", "emp_50_249",
                      "emp_ge250", "emp_total", "emp_share_1_49", "emp_share_0_9",
                      "rate_1_49_per100k", "rate_ge250_per100k"):
                row[k] = fnum(row[k])
            # 双口径：0–49（含 hsw 0 档）即原 share_1_49_known；1–49（剔除 0 档）
            known = row["known_total"]
            n149 = row["n_1_9"] + row["n_10_49"]
            row["share_0_49_known"] = row["share_1_49_known"]
            row["share_1_49_excl0_known"] = round(n149 / known, 4) if known > 0 else None
            row["share_0_49_lower"] = row["share_1_49_lower"]
            row["share_1_49_excl0_lower"] = round(n149 / row["n_total"], 4) if row["n_total"] > 0 else None
            row["n_0_share_of_small49"] = (
                round(row["n_0"] / (row["n_0"] + n149), 4) if (row["n_0"] + n149) > 0 else None)
            row["n_0_share_of_known"] = round(row["n_0"] / known, 4) if known > 0 else None
            rows.append(row)
    return rows


def main():
    rows = load()
    main_rows = [r for r in rows if r["eligible_main"] == 1]
    assert len(rows) == 240, len(rows)
    assert len(main_rows) == 205, len(main_rows)
    out = {"source": "基于 阶段2/sizeclass_panel_country_year.csv 的离线补充分析（无联网）",
           "n_rows_total": len(rows), "n_rows_main": len(main_rows)}

    # ---------- A 双口径 ----------
    A = {}
    for sev in ("FAT", "D_GE4"):
        sel = [r for r in main_rows if r["severity"] == sev]
        A[sev] = {
            "n_country_years": len(sel),
            "share_0_49_incl0": dist([r["share_0_49_known"] for r in sel]),
            "share_1_49_excl0": dist([r["share_1_49_excl0_known"] for r in sel]),
            "n_0_share_of_small49": dist([r["n_0_share_of_small49"] for r in sel]),
            "n_0_share_of_known": dist([r["n_0_share_of_known"] for r in sel]),
            "by_year_0_49": {str(y): dist([r["share_0_49_known"] for r in sel if r["year"] == y])
                             for y in (2021, 2022, 2023, 2024)},
            "by_year_1_49_excl0": {str(y): dist([r["share_1_49_excl0_known"] for r in sel if r["year"] == y])
                                   for y in (2021, 2022, 2023, 2024)},
        }
        # n_0 占小企业事故份额的中位与上限，以及 0 档 > 20% 的国家年数
        n0s = [r["n_0_share_of_small49"] for r in sel if r["n_0_share_of_small49"] is not None]
        # 国家层（先按国家取中位，再跨国家取中位），缓解重复国家年聚类
        by_country_med = {}
        for r in sel:
            by_country_med.setdefault(r["geo"], []).append(r["share_0_49_known"])
        meds0 = [st.median(v) for v in by_country_med.values()]
        by_country_med1 = {}
        for r in sel:
            if r["share_1_49_excl0_known"] is not None:
                by_country_med1.setdefault(r["geo"], []).append(r["share_1_49_excl0_known"])
        meds1 = [st.median(v) for v in by_country_med1.values()]
        A[sev]["country_level_medians_0_49"] = dist(meds0)
        A[sev]["country_level_medians_1_49_excl0"] = dist(meds1)
        A[sev]["n0_gt_20pct_of_small49"] = sum(1 for x in n0s if x > 0.20)
        A[sev]["max_country_year_n0_share"] = (
            max(sel, key=lambda r: r["n_0_share_of_small49"] or 0)["geo"] + "-" +
            str(max(sel, key=lambda r: r["n_0_share_of_small49"] or 0)["year"])
            if sel else None)
    out["A_dual_definition"] = A

    # ---------- B 同国年配对：事故份额 vs 就业份额 ----------
    B = {}
    for sev in ("FAT", "D_GE4"):
        sel = [r for r in main_rows if r["severity"] == sev and r["emp_share_1_49"] is not None]
        for key, lab in (("share_0_49_known", "caliber_0_49"), ("share_1_49_excl0_known", "caliber_1_49_excl0")):
            pairs = [(r[key], r["emp_share_1_49"], r) for r in sel if r[key] is not None]
            diffs = [round(a - b, 4) for a, b, _ in pairs]
            ratios = [round(a / b, 3) for a, b, _ in pairs if b > 0]
            exceed = sum(1 for a, b, _ in pairs if a > b)
            rec = {
                "n_pairs": len(pairs),
                "n_exceed": exceed,
                "pct_exceed": round(100.0 * exceed / len(pairs), 1) if pairs else None,
                "diff_share_minus_emp": dist(diffs),
                "ratio_share_over_emp": dist(ratios),
                "accident_share": dist([a for a, _, _ in pairs]),
                "employment_share": dist([b for _, b, _ in pairs]),
            }
            if lab == "caliber_0_49":
                rec["by_year"] = {
                    str(y): {
                        "n_pairs": len([1 for a, b, r in pairs if r["year"] == y]),
                        "n_exceed": sum(1 for a, b, r in pairs if r["year"] == y and a > b),
                        "diff": dist([round(a - b, 4) for a, b, r in pairs if r["year"] == y]),
                        "ratio": dist([round(a / b, 3) for a, b, r in pairs if r["year"] == y and b > 0]),
                    } for y in (2021, 2022, 2023, 2024)}
                # 国家层：每个国家超出年数 / 有效年数
                byc = {}
                for a, b, r in pairs:
                    c = byc.setdefault(r["geo"], {"n": 0, "exceed": 0})
                    c["n"] += 1
                    c["exceed"] += 1 if a > b else 0
                rec["by_country"] = {k: byc[k] for k in sorted(byc)}
            B.setdefault(sev, {})[lab] = rec
    out["B_paired_employment"] = B

    # ---------- C 小计数敏感性 ----------
    C = {}
    for sev, thresholds in (("FAT", (10, 20, 30, 50)), ("D_GE4", (50, 100, 200, 500))):
        sel = [r for r in main_rows if r["severity"] == sev]
        known = [r["known_total"] for r in sel]
        rec = {
            "known_total": dist(known),
            "n_lt_20": sum(1 for x in known if x < 20),
            "n_lt_50": sum(1 for x in known if x < 50),
            "n_lt_100": sum(1 for x in known if x < 100),
            "excluded_by_threshold": {},
        }
        for t in thresholds:
            keep = [r["share_0_49_known"] for r in sel if r["known_total"] >= t]
            rec["excluded_by_threshold"][str(t)] = {
                "kept_n": len(keep), "dropped_n": len(sel) - len(keep),
                **dist(keep),
            }
        rec["smallest_rows"] = sorted(
            [{"geo": r["geo"], "year": r["year"], "known_total": r["known_total"],
              "share_0_49": r["share_0_49_known"], "share_1_49_excl0": r["share_1_49_excl0_known"]}
             for r in sel], key=lambda x: x["known_total"])[:8]
        C[sev] = rec
    out["C_small_count_sensitivity"] = C

    # ---------- D 未知规模切点 ----------
    D = {}
    for sev in ("FAT", "D_GE4"):
        sel = [r for r in main_rows if r["severity"] == sev]
        du = {
            "unk_share": dist([r["unk_share"] for r in sel]),
            "n_unk_gt": {str(t): sum(1 for r in sel if r["unk_share"] > t)
                         for t in (0.0, 0.05, 0.10, 0.20, 0.30, 0.50)},
            "sensitivity": {},
        }
        for t in (0.05, 0.10, 0.20, 0.30):
            keep = [r["share_0_49_known"] for r in sel if r["unk_share"] <= t]
            du["sensitivity"]["unk_le_%.2f" % t] = {
                "kept_n": len(keep), "dropped_n": len(sel) - len(keep), **dist(keep)}
        du["bounds"] = {
            "lower_all_main": dist([r["share_0_49_lower"] for r in sel]),
            "upper_all_main": dist([r["share_1_49_upper"] for r in sel]),
        }
        D[sev] = du
    out["D_unknown_size_cutpoints"] = D

    # ---------- E p / b 旗标 ----------
    E = {}
    for sev in ("FAT", "D_GE4"):
        sel = [r for r in main_rows if r["severity"] == sev]
        p_rows = [r for r in sel if r["flag_p"]]
        b_rows = [r for r in sel if r["flag_b"]]
        E[sev] = {
            "p_flag_n": len(p_rows),
            "p_flag_list": sorted("%s-%d" % (r["geo"], r["year"]) for r in p_rows),
            "p_flag_excluded": {"kept_n": len(sel) - len(p_rows),
                                **dist([r["share_0_49_known"] for r in sel if not r["flag_p"]])},
            "b_flag_n": len(b_rows),
            "b_flag_list": sorted("%s-%d" % (r["geo"], r["year"]) for r in b_rows),
            "b_flag_excluded": {"kept_n": len(sel) - len(b_rows),
                                **dist([r["share_0_49_known"] for r in sel if not r["flag_b"]])},
        }
    out["E_flags_p_b"] = E

    # ---------- F 国家级数据质量 ----------
    F = {}
    for r in rows:
        c = F.setdefault(r["geo"], {"rows": 0, "main": 0, "all_unk": 0, "no_denominator": 0,
                                    "high_unk_gt10": 0, "flag_b": 0, "flag_p": 0, "sbs_flag_b": 0})
        c["rows"] += 1
        c["main"] += r["eligible_main"]
        if r["excluded_reason"] == "all_unk":
            c["all_unk"] += 1
        if r["excluded_reason"] == "no_denominator":
            c["no_denominator"] += 1
        if r["eligible_main"] == 1 and r["unk_share"] > 0.10:
            c["high_unk_gt10"] += 1
        if r["flag_b"]:
            c["flag_b"] += 1
        if r["flag_p"]:
            c["flag_p"] += 1
        if r["sbs_flag"] == "b":
            c["sbs_flag_b"] += 1
    out["F_country_data_quality"] = {k: F[k] for k in sorted(F)}

    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------- G Table S1 全量国家年表 ----------
    cols = ["year", "geo", "severity", "n_total", "n_0", "n_1_9", "n_10_49", "n_50_249",
            "n_ge250", "n_unk", "unk_share", "known_total", "share_0_49_known",
            "share_1_49_excl0_known", "emp_share_1_49", "flag_b", "flag_p", "sbs_flag",
            "eligible_main", "excluded_reason"]
    with OUT_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    lines = ["# Table S1. Full country-year panel (all 240 rows, main and excluded)",
             "",
             "| " + " | ".join(cols) + " |",
             "|" + "|".join(["---"] * len(cols)) + "|"]
    for r in rows:
        vals = []
        for k in cols:
            v = r.get(k, "")
            if v is None:
                v = ""
            elif isinstance(v, float):
                v = f"{v:.4f}".rstrip("0").rstrip(".")
            vals.append(str(v))
        lines.append("| " + " | ".join(vals) + " |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 控制台摘要
    print("=== A dual definition ===")
    for sev in ("FAT", "D_GE4"):
        a = A[sev]
        print(sev, "0-49:", a["share_0_49_incl0"],
              "1-49 excl0:", a["share_1_49_excl0"],
              "n0 share of small:", a["n_0_share_of_small49"],
              "n0>20% n:", a["n0_gt_20pct_of_small49"], a["max_country_year_n0_share"])
    print("=== B paired ===")
    for sev in ("FAT", "D_GE4"):
        for lab, rec in B[sev].items():
            print(sev, lab, "n=", rec["n_pairs"], "exceed=", rec["n_exceed"],
                  "pct=", rec["pct_exceed"], "diff=", rec["diff_share_minus_emp"],
                  "ratio=", rec["ratio_share_over_emp"])
    print("=== C small count ===")
    for sev in ("FAT", "D_GE4"):
        print(sev, "known:", C[sev]["known_total"], "n<20:", C[sev]["n_lt_20"],
              "n<50:", C[sev]["n_lt_50"], "thresholds:",
              {k: (v["kept_n"], v["median"]) for k, v in C[sev]["excluded_by_threshold"].items()})
        print("  smallest:", C[sev]["smallest_rows"][:3])
    print("=== D unknown ===")
    for sev in ("FAT", "D_GE4"):
        print(sev, "unk:", D[sev]["unk_share"], "gt:", D[sev]["n_unk_gt"])
        print("  sens:", {k: (v["kept_n"], v["median"]) for k, v in D[sev]["sensitivity"].items()})
    print("=== E flags ===")
    for sev in ("FAT", "D_GE4"):
        print(sev, "p:", E[sev]["p_flag_n"], E[sev]["p_flag_list"],
              "b:", E[sev]["b_flag_n"])
    print("=== F countries ===")
    print({k: v for k, v in F.items() if v["all_unk"] or v["no_denominator"] or v["high_unk_gt10"] or v["flag_p"]})
    print("wrote", OUT_JSON, OUT_MD, OUT_CSV)


if __name__ == "__main__":
    main()
