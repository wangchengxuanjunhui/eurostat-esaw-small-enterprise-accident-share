# round-005 候选 2 · 阶段 2 数据字典：按企业规模事故份额面板（Eurostat ESAW + SBS）

> 2026-12-23｜只读阶段 1 缓存，无联网。来源 Eurostat dissemination API JSON-stat 2.0（2026-12-23 抓取）
> 构建脚本 `build_sizeclass_panel.py` → `sizeclass_panel_country_year.csv`（240 行）与 `results_stage2.json`

## 1. 数据集

| 数据集 | 代码 | 内容 | 本次使用维度 | 缓存文件 |
|---|---|---|---|---|
| Accidents at work by NACE Rev. 2 activity and size of enterprise | `hsw_n2_05`（DOI 10.2908/HSW_N2_05） | 按严重度与企业规模的事故计数（unit NR） | `severity` FAT / D_GE4，`sizeclas` 7 档 + TOTAL，`nace_r2`=TOTAL，`time` 2021–2024 | `阶段1-Eurostat企业规模/_cache/hsw_n2_05_total.json` |
| Enterprise statistics by size class and NACE Rev. 2 activity（`indic_sbs`=EMP_NR） | `sbs_sc_ovw`（DOI 10.2908/SBS_SC_OVW） | 按规模档就业人数（EMP_NR） | `size_emp` 5 档，`nace_r2`=B-S_X_O_S94，`time` 2021–2024 | `阶段1-Eurostat企业规模/_cache/sbs_sc_ovw_emp_nr.json` |

- `hsw_n2_05` 的 `nace_r2` 只有 TOTAL 一个类目，不能做行业分层。
- `sbs_sc_ovw` 的 `nace_r2` 有 343 个类目且没有 TOTAL，最大可用口径为 B-S_X_O_S94（企业经济，不含农业与公共行政等）。
- 观察单位：国家年严重度（country-year-severity）。国家为两位字母代码，EU/EEA 汇总行已剔除。

## 2. 规模档映射

| 分析分组 | hsw_n2_05 `sizeclas` | sbs_sc_ovw `size_emp` |
|---|---|---|
| 1–49 人小企业（主暴露组） | 0 + 1-9 + 10-49 | 0-9 + 10-19 + 20-49 |
| 0–9 人微型（次要口径） | 0 + 1-9 | 0-9 |
| 50–249 人 | 50-249 | 50-249 |
| 250 人以上 | 250-499 + GE500 | GE250 |
| 未知规模 | UNK | 无对应 |

说明：`hsw` 的 `0` 指无雇员（自雇/业主），并入 0-9 后与 SBS 对齐。

## 3. 面板变量（`sizeclass_panel_country_year.csv`）

| 列名 | 定义 |
|---|---|
| `year` `geo` `severity` | 年（2021–2024）、国家代码、严重度（FAT 致死，D_GE4 4 天以上缺勤非致死） |
| `n_total` `n_0` `n_1_9` `n_10_49` `n_50_249` `n_ge250` `n_unk` | hsw 各规模档事故计数，`n_ge250`=250-499 + GE500 |
| `unk_share` | `n_unk / n_total` |
| `known_total` | `n_total − n_unk`，已知规模事故数 |
| `share_1_49_known` | **主指标**：1–49 人小企业事故数 / `known_total`（与按比例分摊 UNK 等价） |
| `share_1_49_lower` | 下界：小企业事故数 / `n_total`（分母含 UNK，阶段 1 口径） |
| `share_1_49_upper` | 上界：(小企业事故数 + `n_unk`) / `n_total`（UNK 全部归小企业） |
| `share_0_9_known` | 次要口径：0–9 人微型企业占已知规模事故份额 |
| `flag_b` `flag_p` | hsw 该国家年任一分档记录带断点旗标 b 或暂定旗标 p |
| `has_den` `emp_*` `emp_total` | SBS 分母：0-9、10-19、20-49、50-249、GE250 及合计 |
| `emp_share_1_49` `emp_share_0_9` | SBS 分规模就业份额，对照用 |
| `sbs_flag` | SBS 分母任一分档带 b 旗标 |
| `rate_1_49_per100k` `rate_ge250_per100k` | 每 10 万就业的事故数，仅作敏感性附注（分子全行业，分母企业经济，口径窄于分子） |
| `eligible_main` | 1 表示进入主样本 |
| `excluded_reason` | `no_denominator`（缺 SBS 五档任一）或 `all_unk`（`unk_share > 0.5`） |

## 4. 样本与剔除

- 原始国家年严重度行 240 行（30 国 × 4 年 × 2 严重度）。
- 主样本 205 行：FAT 102 行（2021 年 24、2022 年 26、2023 年 27、2024 年 25），D_GE4 103 行（2021 年 24、2022 年 26、2023 年 27、2024 年 26）。
- 全 UNK 剔除国家：FI、IS、NO（三国 100% 事故计为 UNK）。
- 无分母剔除：2021 年 CH、CY、PT 缺 SBS 分规模就业。2024 年 PT 缺 50-249 与 GE250，故 2024 年 FAT 少 1 国。
- 高 UNK 国家年（`unk_share > 0.10`）：FAT 共 23 个国家年（AT、CZ、DE、DK 全部四年，IE 2022/2023，IT 2021/2022，MT 2021，SK 2022/2024），D_GE4 共 8 个（EL、IE 全部四年）。
- 断点旗标 b：FAT 为 EL-2023、FR-2022，D_GE4 为 FR-2022。p 旗标本次主样本未出现。
- SBS 分母覆盖：2021–2024 主样本国家年五档齐全。2024 年 PT 缺档已在主样本资格判定中排除。

## 5. 已知数据限制

1. 分母只有 2021–2024，不能做长时序趋势或趋同检验。
2. `hsw_n2_05` 无 NACE 细分，不能做行业分层，行业结构只能作为背景描述。
3. 分子为 ESAW 全行业法定报告事故，分母为 SBS 企业经济就业，口径不一致，率的跨国比较仅作附注。
4. 各国报告率与严重度认定不同，份额跨国差异同时包含真实构成与报告口径差异，本数据无法区分。
5. 原始数据为聚合公开数据，无个人层面信息。
