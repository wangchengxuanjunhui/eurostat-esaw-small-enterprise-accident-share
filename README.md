# eurostat-esaw-small-enterprise-accident-share

Analysis code and derived results for a descriptive ecological analysis of the share of reported occupational accidents in small enterprises (0–49 employees) across 24–27 European countries, 2021–2024, using public Eurostat ESAW and Structural Business Statistics data.

## Study summary

- Data: Eurostat "Accidents at work by NACE Rev. 2 activity and size of enterprise" (`hsw_n2_05`; fatal `FAT` and non-fatal with more than three days of absence `D_GE4`; `nace_r2 = TOTAL`) and "Enterprise statistics by size class and NACE Rev. 2 activity" (`sbs_sc_ovw`; `indic_sbs = EMP_NR`; sector `B-S_X_O_S94`), retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026.
- Period and sample: 2021–2024, the four years with SBS size-class employment. Raw panel 30 countries × 4 years × 2 severities = 240 country-year-severity rows; main sample 205 rows (102 fatal and 103 non-fatal country-years; 24–27 countries per year). Excluded: Finland, Iceland and Norway (all accidents unknown size in every year) and Ireland's fatal row in 2024 (unknown-size share 0.6897) — 25 rows; and country-years with incomplete SBS size-class employment (Switzerland and Cyprus 2021; Portugal 2021, 2022 and 2024) — 10 rows.
- Primary measure: share of accidents in enterprises with 0–49 employees among accidents with known enterprise size, `(n_0 + n_1–9 + n_10–49) / (n_total − n_unk)`, computed separately for fatal and non-fatal accidents.
- Main result: across 102 country-years the median fatal share was 0.6047 (interquartile range 0.5198–0.7027) and across 103 country-years the median non-fatal share was 0.3632 (0.2578–0.4441); the median employment share of small enterprises in the narrower SBS enterprise economy was 0.5272 (fatal sample) / 0.5256 (non-fatal sample).
- Paired country-years: the fatal share exceeded the employment share in 73 of 102 observations (71.6%; median difference 0.0890, quartile 1 −0.0040, median ratio 1.1855), whereas the non-fatal share exceeded it in 18 of 103 (17.5%). Within the same country-year, the fatal share exceeded the non-fatal share in 98 of 102 pairs (96.1%).
- Sensitivity: excluding the 0-employee class (1–49 employees) lowered the median fatal share to 0.5534 and the proportion above the employment share to 56/102 (54.9%); the non-fatal median was 0.3414 and 12/103 (11.7%) above employment. Results were similar under alternative unknown-size cut-offs (≤5% to ≤30%: median 0.6020–0.6111), different small-count thresholds (<10 to <50: 0.6042–0.6286), and exclusion of break-flag country-years (fatal 0.6041; non-fatal 0.3617). No provisional flags were present in the main sample; break flags occurred in two fatal (EL 2023, FR 2022) and one non-fatal (FR 2022) country-years.
- The analysis is descriptive and ecological; no causal claims and no significance testing. The employment denominator covers only the enterprise economy (industry, construction and market services) and is narrower than the all-activity accident counts, so the paired comparison is a descriptive reference rather than an equivalent rate denominator.

## Repository contents

- `code/stage1_sizeclass_check.py` — stage-1 Eurostat API download and coverage/feasibility checks.
- `code/build_sizeclass_panel.py` — panel construction, main measures, paired comparisons and Stage 2 results; writes `results/`.
- `code/reanalysis_v02.py` — v0.2 supplementary analyses (dual definition, paired comparison with SBS employment share, small-count and unknown-size cut-off sensitivities, break flags, Table S1).
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figure_sources.json`.
- `code/check_numbers_v02.py` — assertions confirming manuscript numbers against the results files.
- `results/` — stage-1 feasibility JSON, Stage 2 panel CSV and results JSON, v0.2 supplementary results JSON and the full country-year Table S1 CSV.
- `figures/` — Figures 1–4 (600 dpi PNG) and `figure_sources.json`.
- `docs/` — data dictionary, analysis plan, results summaries, v0.2 supplementary analysis, adversarial self-review, revision notes, STROBE checklist, numbers traceability, verified references and stage-1 briefs.
- `data_cache/` — raw Eurostat JSON-stat responses used by stage 1 (`hsw_n2_05` total table and `sbs_sc_ovw` employment table).
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft (Industrial Health format).

## Reproducing

1. Run `python code/stage1_sizeclass_check.py` to retrieve the two Eurostat tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_sizeclass_panel.py` to rebuild the country-year panel and `results_stage2.json`.
3. Run `python code/reanalysis_v02.py`, `python code/make_figures.py` and `python code/check_numbers_v02.py`.

The scripts use the original project directory layout for cache paths (`阶段1-Eurostat企业规模/_cache` etc.); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat tables `hsw_n2_05` and `sbs_sc_ovw` are publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API. This repository contains derived aggregate data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
