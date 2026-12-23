# -*- coding: utf-8 -*-
"""round-005 候选 2 · 阶段 1 前置可行性核查：按企业规模的事故负担（Eurostat）。

只读本目录 _cache/ 下两份 Eurostat JSON-stat 原始响应（2026-12-23 抓取，不联网）：
  - hsw_n2_05_total.json  : Accidents at work by NACE Rev. 2 activity and size of enterprise
  - sbs_sc_ovw_emp_nr.json: Enterprise statistics by size class and NACE Rev. 2 activity, EMP_NR

核查四件事：
  1) hsw_n2_05 实际维度（是否含 NACE 细分、年份覆盖、sizeclas、severity、geo、flag）。
  2) 分母是否存在：sbs_sc_ovw EMP_NR 的年份/NACE 口径/规模档/国家覆盖。
  3) 分子分母能否对接：规模档映射、UNK 规模占比、分母覆盖国家。
  4) 可算指标现状：小企业(0-9/10-49 与 1-49 口径)事故份额、就业份额、率与 flag。
"""
import json
import statistics as st
import collections
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "stage1_sizeclass_check.json"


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


def main():
    h = json.loads((CACHE / "hsw_n2_05_total.json").read_text(encoding="utf-8"))
    sb = json.loads((CACHE / "sbs_sc_ovw_emp_nr.json").read_text(encoding="utf-8"))

    rh, rs = unpack(h), unpack(sb)
    hi = []
    for rec, v, stt in rh:
        if rec["severity"] in ("FAT", "D_GE4") and len(rec["geo"]) == 2 and rec["geo"].isalpha():
            hi.append((rec, float(v), stt))
    si = []
    for rec, v, stt in rs:
        if rec["nace_r2"] == "B-S_X_O_S94":
            si.append((rec, float(v), stt))

    H = collections.defaultdict(dict)
    for rec, v, stt in hi:
        H[(rec["geo"], rec["time"], rec["severity"])][rec["sizeclas"]] = (v, stt)
    S = {(rec["geo"], rec["time"], rec["size_emp"]): (v, stt) for rec, v, stt in si}

    hsw_info = {
        "label": h["label"],
        "doi": "10.2908/HSW_N2_05",
        "updated": h.get("updated"),
        "nace_r2_categories": sorted(h["dimension"]["nace_r2"]["category"]["index"].keys())
        if isinstance(h["dimension"]["nace_r2"]["category"].get("index"), dict) else list(h["dimension"]["nace_r2"]["category"]["index"]),
        "sizeclas": h["dimension"]["sizeclas"]["category"]["label"],
        "severity": h["dimension"]["severity"]["category"]["label"],
        "years": sorted({rec["time"] for rec, _, _ in rh}),
        "geos": sorted({rec["geo"] for rec, _, _ in rh}),
    }
    sbs_info = {
        "label": sb["label"],
        "doi": "10.2908/SBS_SC_OVW",
        "updated": sb.get("updated"),
        "years": sorted({rec["time"] for rec, _, _ in rs}),
        "size_emp": sb["dimension"]["size_emp"]["category"]["label"],
        "nace_categories_n": len({rec["nace_r2"] for rec, _, _ in rs}),
        "has_nace_total": any(rec["nace_r2"] == "TOTAL" for rec, _, _ in rs),
        "agg_nace_used": "B-S_X_O_S94",
        "geos": sorted({rec["geo"] for rec, _, _ in rs}),
    }

    def blocks(year, sev):
        rows = []
        for g in sorted({k[0] for k in H}):
            dd = H.get((g, year, sev))
            if not dd:
                continue
            num = {sc: dd.get(sc, (None, ""))[0] for sc in ("0", "1-9", "10-49", "50-249", "250-499", "GE500", "UNK", "TOTAL")}
            den = {sc: S.get((g, year, sc), (None, ""))[0] for sc in ("0-9", "10-19", "20-49", "50-249", "GE250")}
            has_den = all(den[k] is not None for k in ("0-9", "10-19", "20-49", "50-249", "GE250"))
            if not (has_den and num["TOTAL"]):
                continue
            d_small = den["0-9"]
            d_mid = den["10-19"] + den["20-49"]
            d_50 = den["50-249"]
            d_big = den["GE250"]
            d_tot = d_small + d_mid + d_50 + d_big
            n_small09 = (num["0"] or 0) + (num["1-9"] or 0)
            n_small49 = n_small09 + (num["10-49"] or 0)
            rec = {
                "geo": g,
                "n_total": num["TOTAL"],
                "n_0": num["0"], "n_1_9": num["1-9"], "n_10_49": num["10-49"],
                "n_50_249": num["50-249"], "n_ge250": (num["250-499"] or 0) + (num["GE500"] or 0),
                "n_unk": num["UNK"],
                "unk_share": round((num["UNK"] or 0) / num["TOTAL"], 3),
                "share_small_0_9": round(n_small09 / num["TOTAL"], 3),
                "share_small_1_49": round(n_small49 / num["TOTAL"], 3),
                "emp_share_0_9": round(d_small / d_tot, 3),
                "emp_share_1_49": round((d_small + d_mid) / d_tot, 3),
                "rate_0_9_per100k": round(n_small09 / d_small * 1e5, 1) if d_small else None,
                "rate_1_49_per100k": round(n_small49 / (d_small + d_mid) * 1e5, 1),
                "rate_ge250_per100k": round(((num["250-499"] or 0) + (num["GE500"] or 0)) / d_big * 1e5, 1) if d_big else None,
            }
            rows.append(rec)
        return rows

    def summary(rows):
        if not rows:
            return {}
        def med(key):
            v = [r[key] for r in rows if r[key] is not None]
            return {"median": round(st.median(v), 3), "min": round(min(v), 3), "max": round(max(v), 3)} if v else {}
        return {
            "n_countries": len(rows),
            "share_small_0_9": med("share_small_0_9"),
            "share_small_1_49": med("share_small_1_49"),
            "emp_share_0_9": med("emp_share_0_9"),
            "emp_share_1_49": med("emp_share_1_49"),
            "unk_share": med("unk_share"),
            "rate_1_49_per100k": med("rate_1_49_per100k"),
            "rate_ge250_per100k": med("rate_ge250_per100k"),
            "countries_unk_gt_50pct": sorted(r["geo"] for r in rows if r["unk_share"] > 0.5),
        }

    out = {
        "fetched": "2026-12-23",
        "source": "Eurostat dissemination API JSON-stat 2.0 (cached responses; no network in this script)",
        "hsw_n2_05": hsw_info,
        "sbs_sc_ovw": sbs_info,
        "sizeclass_mapping": {
            "hsw": ["0", "1-9", "10-49", "50-249", "250-499", "GE500", "UNK"],
            "sbs": ["0-9", "10-19", "20-49", "50-249", "GE250"],
            "note": "sbs 0-9↔hsw 0+1-9；sbs 10-19+20-49↔hsw 10-49；sbs GE250↔hsw 250-499+GE500。"
        },
        "by_year": {},
    }

    flags_by_year = {}
    for year in ("2021", "2022", "2023", "2024"):
        out["by_year"][year] = {}
        for sev in ("FAT", "D_GE4"):
            rows = blocks(year, sev)
            out["by_year"][year][sev] = {"summary": summary(rows), "countries": rows}
            fl = collections.Counter()
            for (g, t, s), dd in H.items():
                if t == year and s == sev:
                    for sc, (v, stt) in dd.items():
                        fl[stt or "ok"] += 1
            flags_by_year[f"{year}_{sev}"] = dict(fl)
    out["hsw_flags"] = flags_by_year

    # 2023 主展示年：致死 vs 非致死 小企业份额对照
    cmp_ = {}
    f23 = {r["geo"]: r for r in out["by_year"]["2023"]["FAT"]["countries"]}
    d23 = {r["geo"]: r for r in out["by_year"]["2023"]["D_GE4"]["countries"]}
    both = sorted(set(f23) & set(d23))
    cmp_["n"] = len(both)
    if both:
        ratios = [f23[g]["share_small_1_49"] / d23[g]["share_small_1_49"] for g in both if d23[g]["share_small_1_49"] > 0]
        cmp_["fatal_small_share_median"] = round(st.median([f23[g]["share_small_1_49"] for g in both]), 3)
        cmp_["dge4_small_share_median"] = round(st.median([d23[g]["share_small_1_49"] for g in both]), 3)
        cmp_["fatal_over_dge4_share_ratio_median"] = round(st.median(ratios), 2) if ratios else None
        cmp_["fatal_gt_dge4_countries"] = sum(1 for g in both if f23[g]["share_small_1_49"] > d23[g]["share_small_1_49"])
        cmp_["detail"] = {g: {"fat_small": f23[g]["share_small_1_49"], "dge4_small": d23[g]["share_small_1_49"],
                              "emp_small": f23[g]["emp_share_1_49"], "fat_unk": f23[g]["unk_share"]} for g in both}
    out["comparison_2023"] = cmp_

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", OUT)
    print("hsw nace:", hsw_info["nace_r2_categories"], "| years:", len(hsw_info["years"]), "| geos:", len(hsw_info["geos"]))
    print("sbs years:", sbs_info["years"], "| nace n:", sbs_info["nace_categories_n"], "| has TOTAL:", sbs_info["has_nace_total"], "| geos:", len(sbs_info["geos"]))
    for year in ("2022", "2023", "2024"):
        for sev in ("FAT", "D_GE4"):
            sm = out["by_year"][year][sev]["summary"]
            print(year, sev, "n=%s" % sm.get("n_countries"), "small(1-49)=%s" % sm.get("share_small_1_49"),
                  "emp(1-49)=%s" % sm.get("emp_share_1_49"), "unk=%s" % sm.get("unk_share"),
                  "unk>50%%: %s" % sm.get("countries_unk_gt_50pct"))
    print("cmp 2023:", {k: v for k, v in cmp_.items() if k != "detail"})
    print("flags:", json.dumps(flags_by_year, ensure_ascii=False))


if __name__ == "__main__":
    main()
