# -*- coding: utf-8 -*-
"""round-005 候选 2 · 阶段 2：按企业规模事故份额面板构建与首轮描述（Eurostat ESAW + SBS）。

只读 阶段1-Eurostat企业规模/_cache/ 下两份 Eurostat JSON-stat 原始响应（2026-12-23 抓取，不联网）：
  - hsw_n2_05_total.json  : Accidents at work by NACE Rev. 2 activity and size of enterprise
  - sbs_sc_ovw_emp_nr.json: Enterprise statistics by size class and NACE Rev. 2 activity, EMP_NR

口径（见 分析计划.md）：
  - 主指标：1–49 人小企业（hsw 0 + 1-9 + 10-49，对应 SBS 0-9 + 10-19 + 20-49）占已知规模事故的份额。
  - 主分析剔除全 UNK 国家（unk_share > 0.5，即 FI/IS/NO）。
  - UNK 敏感性：A 高 UNK 国家年（unk_share > 0.10）剔除；B 分母含 UNK 的下界与全归小企业的上界；C 断点旗标剔除。
  - 发生率只作敏感性附注（分子全行业，分母企业经济 B-S_X_O_S94，口径不一致）。
"""
import json
import csv
import collections
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "阶段1-Eurostat企业规模" / "_cache"
OUT_CSV = HERE / "sizeclass_panel_country_year.csv"
OUT_JSON = HERE / "results_stage2.json"
YEARS = ("2021", "2022", "2023", "2024")
SBS_NACE = "B-S_X_O_S94"
SBS_CLASSES = ("0-9", "10-19", "20-49", "50-249", "GE250")
HSW_CLASSES = ("0", "1-9", "10-49", "50-249", "250-499", "GE500", "UNK", "TOTAL")


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"].get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    status = d.get("status", {}) or {}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, v, status.get(k) or status.get(str(k)) or ""))
    return rows


def med(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return round(st.median(xs), 4)


def q1q3(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None, None
    def q(p):
        idx = (len(xs) - 1) * p
        lo = int(idx)
        hi = min(lo + 1, len(xs) - 1)
        return xs[lo] + (xs[hi] - xs[lo]) * (idx - lo)
    return round(q(0.25), 4), round(q(0.75), 4)


def dist(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"n": 0}
    a, b = q1q3(xs)
    return {"n": len(xs), "median": round(st.median(xs), 4), "min": round(min(xs), 4),
            "max": round(max(xs), 4), "q1": a, "q3": b}


def main():
    h = json.loads((CACHE / "hsw_n2_05_total.json").read_text(encoding="utf-8"))
    sb = json.loads((CACHE / "sbs_sc_ovw_emp_nr.json").read_text(encoding="utf-8"))
    rh, rs = unpack(h), unpack(sb)

    # 分子：hsw 分国分年分严重度分规模档
    H = collections.defaultdict(dict)
    for rec, v, stt in rh:
        if rec["severity"] in ("FAT", "D_GE4") and rec["nace_r2"] == "TOTAL":
            if rec["geo"].isalpha() and len(rec["geo"]) == 2:
                H[(rec["geo"], rec["time"], rec["severity"])][rec["sizeclas"]] = (float(v), stt)
    # 分母：SBS B-S_X_O_S94 EMP_NR
    S = {}
    for rec, v, stt in rs:
        if rec["nace_r2"] == SBS_NACE:
            S[(rec["geo"], rec["time"], rec["size_emp"])] = (float(v), stt)

    def g(dd, k):
        if dd is None:
            return 0.0, ""
        return dd.get(k, (0.0, ""))

    rows = []
    for (geo, year, sev), dd in sorted(H.items()):
        if year not in YEARS:
            continue
        n = {k: g(dd, k)[0] for k in HSW_CLASSES}
        flags = {k: g(dd, k)[1] for k in HSW_CLASSES}
        n_total = n["TOTAL"]
        if n_total <= 0:
            continue
        n_unk = n["UNK"]
        n_small09 = n["0"] + n["1-9"]
        n_small49 = n_small09 + n["10-49"]
        n_known = n_total - n_unk
        den = {c: None for c in SBS_CLASSES}
        den_flags = {}
        for c in SBS_CLASSES:
            if (geo, year, c) in S:
                den[c] = S[(geo, year, c)][0]
                den_flags[c] = S[(geo, year, c)][1]
        has_den = all(den[c] is not None for c in SBS_CLASSES)
        row = {
            "year": int(year), "geo": geo, "severity": sev,
            "n_total": int(n_total), "n_0": int(n["0"]), "n_1_9": int(n["1-9"]),
            "n_10_49": int(n["10-49"]), "n_50_249": int(n["50-249"]),
            "n_ge250": int(n["250-499"] + n["GE500"]), "n_unk": int(n_unk),
            "unk_share": round(n_unk / n_total, 4),
            "known_total": int(n_known),
            "share_1_49_known": round(n_small49 / n_known, 4) if n_known > 0 else None,
            "share_1_49_lower": round(n_small49 / n_total, 4),
            "share_1_49_upper": round((n_small49 + n_unk) / n_total, 4),
            "share_0_9_known": round(n_small09 / n_known, 4) if n_known > 0 else None,
            "flag_b": "b" if any(v == "b" for v in flags.values()) else "",
            "flag_p": "p" if any(v == "p" for v in flags.values()) else "",
            "has_den": int(has_den),
            "emp_0_9": int(den["0-9"]) if den["0-9"] is not None else None,
            "emp_10_19": int(den["10-19"]) if den["10-19"] is not None else None,
            "emp_20_49": int(den["20-49"]) if den["20-49"] is not None else None,
            "emp_50_249": int(den["50-249"]) if den["50-249"] is not None else None,
            "emp_ge250": int(den["GE250"]) if den["GE250"] is not None else None,
        }
        if has_den:
            emp_tot = sum(den[c] for c in SBS_CLASSES)
            emp_small = den["0-9"] + den["10-19"] + den["20-49"]
            emp_small09 = den["0-9"]
            row.update({
                "emp_total": int(emp_tot),
                "emp_share_1_49": round(emp_small / emp_tot, 4) if emp_tot else None,
                "emp_share_0_9": round(emp_small09 / emp_tot, 4) if emp_tot else None,
                "sbs_flag": "b" if any(v == "b" for v in den_flags.values()) else "",
                "rate_1_49_per100k": round(n_small49 / (emp_small / 1e5), 1) if emp_small else None,
                "rate_ge250_per100k": round((n["250-499"] + n["GE500"]) / (den["GE250"] / 1e5), 1) if den["GE250"] else None,
            })
        else:
            row.update({"emp_total": None, "emp_share_1_49": None, "emp_share_0_9": None,
                        "sbs_flag": "", "rate_1_49_per100k": None, "rate_ge250_per100k": None})
        # 资格判定
        if not has_den:
            excl = "no_denominator"
        elif row["unk_share"] > 0.5:
            excl = "all_unk"
        else:
            excl = ""
        row["eligible_main"] = 1 if excl == "" else 0
        row["excluded_reason"] = excl
        rows.append(row)

    # 写出长表
    fields = list(rows[0].keys())
    with OUT_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    main_rows = [r for r in rows if r["eligible_main"] == 1]

    def summarize(sel, key):
        return dist([r[key] for r in sel])

    by_year = {}
    for year in YEARS:
        by_year[year] = {}
        for sev in ("FAT", "D_GE4"):
            sel = [r for r in main_rows if str(r["year"]) == year and r["severity"] == sev]
            by_year[year][sev] = {
                "n_countries": len(sel),
                "share_1_49_known": summarize(sel, "share_1_49_known"),
                "share_0_9_known": summarize(sel, "share_0_9_known"),
                "share_1_49_lower": summarize(sel, "share_1_49_lower"),
                "share_1_49_upper": summarize(sel, "share_1_49_upper"),
                "emp_share_1_49": summarize(sel, "emp_share_1_49"),
                "unk_share": summarize(sel, "unk_share"),
                "countries": sorted(r["geo"] for r in sel),
            }
    pooled = {}
    for sev in ("FAT", "D_GE4"):
        sel = [r for r in main_rows if r["severity"] == sev]
        pooled[sev] = {
            "n_country_years": len(sel),
            "share_1_49_known": summarize(sel, "share_1_49_known"),
            "share_0_9_known": summarize(sel, "share_0_9_known"),
            "share_1_49_lower": summarize(sel, "share_1_49_lower"),
            "share_1_49_upper": summarize(sel, "share_1_49_upper"),
            "emp_share_1_49": summarize(sel, "emp_share_1_49"),
        }

    # 敏感性
    def sens(sel, key):
        return dist([r[key] for r in sel if r["eligible_main"] == 1])

    sens_out = {}
    for sev in ("FAT", "D_GE4"):
        base = [r for r in rows if r["severity"] == sev]
        sens_out[sev] = {
            "main_known": sens(base, "share_1_49_known"),
            "unk_gt_10pct_excluded": {
                "n_country_years": len([r for r in base if r["eligible_main"] == 1 and r["unk_share"] <= 0.10]),
                **dist([r["share_1_49_known"] for r in base if r["eligible_main"] == 1 and r["unk_share"] <= 0.10]),
            },
            "flag_b_excluded": {
                "n_country_years": len([r for r in base if r["eligible_main"] == 1 and not r["flag_b"]]),
                **dist([r["share_1_49_known"] for r in base if r["eligible_main"] == 1 and not r["flag_b"]]),
            },
            "lower_bound_denom_includes_unk": sens(base, "share_1_49_lower"),
            "upper_bound_all_unk_to_small": sens(base, "share_1_49_upper"),
        }
        # 高 UNK 国家年清单
        sens_out[sev]["unk_gt_10pct_list"] = sorted(
            [f"{r['geo']}-{r['year']}" for r in base if r["eligible_main"] == 1 and r["unk_share"] > 0.10])
        sens_out[sev]["flag_b_list"] = sorted(
            [f"{r['geo']}-{r['year']}" for r in base if r["eligible_main"] == 1 and r["flag_b"]])

    # 致死 vs 非致死缺口（同国同年两严重度都合格）
    idx = {(r["geo"], r["year"], r["severity"]): r for r in main_rows}
    gaps = []
    for (geo, year, sev), r in idx.items():
        if sev != "FAT":
            continue
        d = idx.get((geo, year, "D_GE4"))
        if d is None:
            continue
        f = r["share_1_49_known"]
        g = d["share_1_49_known"]
        if f is None or g is None:
            continue
        gaps.append({"geo": geo, "year": year, "fat": f, "dge4": g, "diff": round(f - g, 4),
                     "ratio": round(f / g, 3) if g > 0 else None})
    by_gap_year = {}
    for year in YEARS:
        gg = [x for x in gaps if x["year"] == int(year)]
        by_gap_year[year] = {
            "n": len(gg),
            "fat_gt_dge4": sum(1 for x in gg if x["diff"] > 0),
            "diff": dist([x["diff"] for x in gg]),
            "ratio": dist([x["ratio"] for x in gg]),
            "detail": {x["geo"]: {"fat": x["fat"], "dge4": x["dge4"], "diff": x["diff"], "ratio": x["ratio"]} for x in gg},
        }
    gap_all = {
        "n_country_years": len(gaps),
        "n_countries": len({x["geo"] for x in gaps}),
        "fat_gt_dge4": sum(1 for x in gaps if x["diff"] > 0),
        "diff": dist([x["diff"] for x in gaps]),
        "ratio": dist([x["ratio"] for x in gaps]),
        "by_year": by_gap_year,
    }

    # 与阶段 1 结果交叉核对
    s1 = json.loads((HERE.parent / "阶段1-Eurostat企业规模" / "stage1_sizeclass_check.json").read_text(encoding="utf-8"))
    checks = []
    for year in ("2023", "2024"):
        for sev in ("FAT", "D_GE4"):
            s1c = {c["geo"]: c for c in s1["by_year"][year][sev]["countries"]}
            s2c = {r["geo"]: r for r in main_rows if str(r["year"]) == year and r["severity"] == sev}
            common = sorted(set(s1c) & set(s2c))
            for geo in common:
                a = round(s1c[geo]["share_small_1_49"], 3)
                b = round(s2c[geo]["share_1_49_lower"], 3)
                checks.append({"year": year, "sev": sev, "geo": geo, "s1_lower_same_as_total_denom": a, "s2_lower": b, "match": abs(a - b) <= 0.0011})
    n_match = sum(1 for c in checks if c["match"])

    out = {
        "source": "Eurostat JSON-stat 2.0 cached 2026-12-23 (hsw_n2_05, sbs_sc_ovw EMP_NR); no network",
        "definitions": {
            "small_1_49": "hsw sizeclas 0 + 1-9 + 10-49; SBS size_emp 0-9 + 10-19 + 20-49",
            "main_share": "n_small / (n_total - n_unk), equivalent to proportional allocation of UNK",
            "excluded_all_unk": "unk_share > 0.5 (FI, IS, NO)",
            "sensitivity_A": "drop country-years with unk_share > 0.10",
            "sensitivity_B": "lower = n_small/n_total; upper = (n_small+n_unk)/n_total",
            "sensitivity_C": "drop country-years with break flag b in hsw",
            "rate_note": "numerator all-NACE ESAW, denominator SBS B-S_X_O_S94 (enterprise economy), inconsistent scope, sensitivity only",
        },
        "n_rows_total": len(rows),
        "n_rows_main": len(main_rows),
        "by_year": by_year,
        "pooled_2021_2024": pooled,
        "sensitivity": sens_out,
        "fatal_nonfatal_gap": gap_all,
        "stage1_crosscheck": {"n_compared": len(checks), "n_match": n_match,
                              "note": "s2 lower bound (n_small/n_total) equals stage1 share_small_1_49"},
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    print("rows:", len(rows), "main:", len(main_rows))
    for year in YEARS:
        for sev in ("FAT", "D_GE4"):
            b = by_year[year][sev]
            print(year, sev, "n=%d" % b["n_countries"],
                  "share_known=%s" % b["share_1_49_known"],
                  "emp=%s" % b["emp_share_1_49"],
                  "unk=%s" % b["unk_share"])
    for sev in ("FAT", "D_GE4"):
        print("pooled", sev, pooled[sev])
        print("sens", sev, {k: v for k, v in sens_out[sev].items() if k not in ("unk_gt_10pct_list", "flag_b_list")})
    print("gap", {k: v for k, v in gap_all.items() if k != "by_year"})
    print("stage1 crosscheck:", n_match, "/", len(checks))


if __name__ == "__main__":
    main()


