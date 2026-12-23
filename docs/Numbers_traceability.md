# 数字溯源 · 阶段3-Eurostat企业规模 Manuscript_draft_v0.1

> 2026-12-23｜全部数字来自 `阶段2-Eurostat企业规模/results_stage2.json` 与 `sizeclass_panel_country_year.csv`；断言脚本 `check_numbers_v01.py` 运行结果 FAILS 0。

## 1. 样本与剔除（Table 1、§2.2、§3.1）

| 稿件数字 | 来源 | 断言 |
|---|---|---|
| 240 原始行（30 国 × 4 年 × 2 严重度） | CSV `len(df)=240`，`geo.nunique()=30` | check_numbers_v01 |
| 205 主样本行（FAT 102，D_GE4 103） | CSV `eligible_main==1` 计数 | check_numbers_v01 |
| 年度国家数 2021 24 / 2022 26 / 2023 27 / 2024 FAT 25、D_GE4 26 | JSON `by_year` 与 CSV 分组计数 | check_numbers_v01 |
| 剔除 25 行 unknown-size share >0.5（FI、IS、NO 全部年份 24 行 + IE 2024 FAT 1 行，`unk_share=0.6897`） | CSV `excluded_reason=="all_unk"` 分组（FAT 13，D_GE4 12） | check_numbers_v01 |
| 剔除 10 行 SBS 分母不全（CH、CY 2021，PT 2021/2022/2024） | CSV `has_den==0`（FAT 5，D_GE4 5） | check_numbers_v01 |

**与阶段 2 文档的差异说明**：`阶段2-Eurostat企业规模/结果.md` 与 `数据字典.md` 对剔除构成的文字描述较粗（写「2021 年 CH、CY、PT 缺分母，2024 年 PT 的 FAT 行缺分母」，漏列 2022 年 PT 与 IE 2024 FAT）。阶段 2 的数字（205 行、年度国家数、全部统计量）与 CSV 一致，仅文字清单不准。本稿以 CSV 重新推导的剔除构成为准（25 + 10 = 35 行，240 − 35 = 205），并已断言。

## 2. 主结果（Abstract、Table 2、§3.2）

| 稿件数字 | JSON 路径（`results_stage2.json`） | 数值 |
|---|---|---|
| FAT 合并 n=102，中位 0.6047，Q1–Q3 0.5198–0.7027，范围 0.1429–1.0000 | `pooled_2021_2024.FAT.share_1_49_known` | 一致 |
| D_GE4 合并 n=103，中位 0.3632，Q1–Q3 0.2578–0.4441，范围 0.1637–0.5685 | `pooled_2021_2024.D_GE4.share_1_49_known` | 一致 |
| 就业份额中位 0.5272（FAT 样本）/0.5256（D_GE4 样本），范围 0.3748–0.7136 | `pooled_2021_2024.*.emp_share_1_49` | 一致 |
| 0–9 人微型：FAT 0.2918（0.2154–0.4330），D_GE4 0.1117（0.0730–0.1539） | `pooled_2021_2024.*.share_0_9_known` | 一致 |
| 2021–2024 分年 FAT 中位 0.6307/0.5857/0.6071/0.6000；D_GE4 0.3471/0.3610/0.3632/0.3773 | `by_year.*.share_1_49_known.median` | 一致 |
| 2023 两端国家（NL 0.3548 n=31；LT 0.3750 n=32；CZ 0.3846 n=78；CY 1.0000 n=14；IE 0.8824 n=40；EL 0.8246 n=60；D_GE4 HR 0.1637 n=9161；LV 0.1903；LT 0.2076；CY 0.5685；FR 0.5234；IT 0.5221） | CSV 2023 分组排序与 `n_total` | 一致（check_numbers_v01 逐项断言） |

## 3. 致死与非致死缺口（Abstract、Table 3、§3.3）

| 稿件数字 | JSON 路径 | 数值 |
|---|---|---|
| 配对 102 国家年、27 国，FAT>D_GE4 98/102（96.1%） | `fatal_nonfatal_gap.n_country_years/n_countries/fat_gt_dge4` | 一致 |
| 差值中位 0.2672（0.1883–0.3463，范围 −0.2673 至 0.5550） | `fatal_nonfatal_gap.diff` | 一致 |
| 比值中位 1.7685（1.4683–2.2313，范围 0.348–4.172） | `fatal_nonfatal_gap.ratio` | 一致 |
| 分年 23/24、25/26、26/27、24/25；差值中位 0.2665/0.2700/0.2602/0.2650；比值中位 1.8655/1.8740/1.7510/1.7750 | `fatal_nonfatal_gap.by_year` | 一致 |
| 4 个反向国家年：LU-2021、NL-2022、NL-2023、LU-2024 | `by_year.*.detail` 中 diff<0 | 一致 |
| 2023 分年差值 Q1–Q3 0.1762–0.3614，比值 1.4900–2.1195；2024 0.1966–0.3242，1.4680–2.2080 | `fatal_nonfatal_gap.by_year` | 一致 |

## 4. 敏感性（Abstract、Table 4、§3.4）

| 分析 | JSON 路径 | 稿件值 |
|---|---|---|
| 主口径 FAT 102 / 0.6047；D_GE4 103 / 0.3632 | `sensitivity.*.main_known` | 一致 |
| A 剔除 UNK>10%：FAT 79 / 0.6042；D_GE4 95 / 0.3601 | `unk_gt_10pct_excluded` | 一致 |
| B 下界 0.5918 / 0.3333；上界 0.6276 / 0.4030 | `lower_bound_denom_includes_unk` / `upper_bound_all_unk_to_small` | 一致 |
| C 剔除断点旗标：FAT 100 / 0.6041；D_GE4 102 / 0.3617 | `flag_b_excluded` | 一致 |
| D 0–9 人微型：FAT 0.2918；D_GE4 0.1117 | `share_0_9_known` | 一致 |
| 高 UNK 名单（FAT 23 个、D_GE4 8 个）与断点旗标（FAT EL-2023、FR-2022；D_GE4 FR-2022） | `unk_gt_10pct_list` / `flag_b_list` | 一致 |
| 阶段 1 交叉核对 105/105 | `stage1_crosscheck` | 一致 |

## 5. 未写入主结果的数字

- `rate_1_49_per100k` / `rate_ge250_per100k` 仅存 CSV 列，因分子覆盖全部 NACE、分母仅企业经济，口径不一致，稿件 §2.4 明确说明不报告。
- 断点旗标以外的 `p` 旗标：阶段 2 记录主样本未出现，稿件未列举。

## 6. 文本与格式

- 摘要 187 词（≤200），关键词 6 个。
- 引文标记 35 处，首现顺序 1–16 连续，16 条文献全部被引。
- `check_numbers_v01.py`：FAILS 0。

---

## 7. v0.2 追加（2026-12-23，回应 Gate B P0/P1）

> 全部 v0.2 新增/改写的数字来自 `results_v02_supplement.json`（由 `reanalysis_v02.py` 离线生成）与 `Table_S1_country_year_full.md/.csv`；断言脚本 `check_numbers_v02.py` 运行结果 FAILS 0（摘要 199 词、关键词 6、引文 35 处首现 1–16）。

### 7.1 双口径（Table 2、摘要、§3.2）

| 稿件数字 | JSON 路径（`results_v02_supplement.json`） | 数值 |
|---|---|---|
| FAT 0–49 中位 0.6047（0.5198–0.7027，0.1429–1.0000），1–49 中位 0.5534（0.4563–0.6090，0.1429–1.0000） | `A_dual_definition.FAT.share_0_49_incl0` / `share_1_49_excl0` | 一致 |
| D_GE4 0–49 中位 0.3632（0.2578–0.4441，0.1637–0.5685），1–49 中位 0.3414（0.2520–0.4259，0.1626–0.5685） | `A_dual_definition.D_GE4.*` | 一致 |
| 0 人档占 0–49 份额：FAT 中位 0.0000、Q3 0.1384、最大 0.6842（IE-2022），19/102 国家年 >20%；D_GE4 中位 0.0059、Q3 0.0324、最大 0.1965（DK-2023），0 个国家年 >20% | `A_dual_definition.*.n_0_share_of_small49`、`n0_gt_20pct_of_small49`、`max_country_year_n0_share` | 一致 |
| 国家级中位（先国内跨年中位再跨 27 国）：FAT 0–49 0.6107（0.5346–0.7046）、1–49 0.5496（0.4693–0.6005）；D_GE4 0–49 0.3946（0.2657–0.4648）、1–49 0.3649（0.2604–0.4128） | `country_level_medians_0_49` / `country_level_medians_1_49_excl0` | 一致 |
| 年度 1–49 中位：FAT 0.5160/0.5286/0.5818/0.5617；D_GE4 0.3338/0.3339/0.3440/0.3497 | `by_year_1_49_excl0` | 一致 |

### 7.2 同国年配对（Table 5、§3.3）

| 稿件数字 | JSON 路径（`B_paired_employment`） | 数值 |
|---|---|---|
| FAT 0–49：102 对，超出 73（71.6%），差值中位 0.0890（−0.0040–0.1960），比值 1.1855（0.9920–1.4123） | `FAT.caliber_0_49` | 一致 |
| FAT 1–49：102 对，56（54.9%），差值 0.0370（−0.0503–0.1006），比值 1.0635（0.9088–1.2032） | `FAT.caliber_1_49_excl0` | 一致 |
| D_GE4 0–49：103 对，18（17.5%），差值 −0.1871（−0.2897–−0.0273），比值 0.6900（0.4845–0.9380） | `D_GE4.caliber_0_49` | 一致 |
| D_GE4 1–49：103 对，12（11.7%），差值 −0.1871（−0.2911–−0.0570），比值 0.6860（0.4655–0.8965） | `D_GE4.caliber_1_49_excl0` | 一致 |
| FAT 0–49 分年超出 18/24、17/26、19/27、19/25；差值中位 0.0857/0.1014/0.1257/0.0858；比值 1.1715/1.2050/1.2180/1.1690 | `FAT.caliber_0_49.by_year` | 一致 |
| D_GE4 0–49 分年超出 4/24、4/26、5/27、5/26 | `D_GE4.caliber_0_49.by_year` | 一致 |

### 7.3 新增敏感性（Table 4、§3.5）

| 分析 | JSON 路径 | 稿件值 |
|---|---|---|
| E 1–49 剔除 0 人档：FAT 102 / 0.5534；D_GE4 103 / 0.3414 | `A_dual_definition` | 一致 |
| F 小计数阈值 <10/<20/<30/<50：FAT n=95/83/69/45，中位 0.6042/0.6111/0.6286/0.6238；D_GE4 全 103 / 0.3632 | `C_small_count_sensitivity` | 一致 |
| F 已知规模 FAT 计数中位 47（25–93，4–824），<20 共 19，<50 共 57；D_GE4 中位 23,439，最小 1,314 | `C_small_count_sensitivity.*.known_total` | 一致 |
| G 未知切点 ≤5%/≤20%/≤30%：FAT 76/91/100 与 0.6020/0.6111/0.6047；D_GE4 77/99/101 与 0.3552/0.3668/0.3668 | `D_unknown_size_cutpoints.*.sensitivity` | 一致 |
| 未知份额 FAT 中位 0.0012（Q1–Q3 0.0000–0.0534，最大 0.3438）、>20% 11 个、>30% 2 个；D_GE4 0.0032（0.0000–0.0525，最大 0.3409）、>20% 4 个、>30% 2 个 | `D_unknown_size_cutpoints.*.unk_share` / `n_unk_gt` | 一致 |
| p 旗标 0 个；b 旗标 FAT EL-2023、FR-2022（剔除后 100 / 0.6041），D_GE4 FR-2022（剔除后 102 / 0.3617） | `E_flags_p_b`；`sensitivity` | 一致 |
| 全量 240 国家年表 | `Table_S1_country_year_full.md/.csv` | 随稿附表 |

### 7.4 图表与文本

- Figure 2 轴标签改为 0–49 employees；Figure 4 增加 E 行（1–49 剔除 0 人档），figures 重新生成并逐张复核。
- Figure 1 图注按 F 节更正：FI/IS/NO 全 UNK；IE 2024 FAT；CH/CY 2021 与 PT 2021/2022/2024 无分母。
- 摘要 199 词（≤200）、关键词 6、引文首现 1–16、引用 35 处。
- `check_numbers_v02.py`：FAILS 0。
