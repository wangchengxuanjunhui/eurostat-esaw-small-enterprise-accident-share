# round-005 候选 2 · 阶段 1 正式查新简报：按企业规模的事故负担（Eurostat ESAW + SBS）

> 2026-12-23｜只读查新，未改稿件、台账、锁。
> 来源：paper_search（OpenAlex / Crossref / PubMed / Europe PMC）、search_pubmed、search_google_scholar，检索日期 2026-12-23。
> 引用核验：12 条 DOI 经 reference_verify 全部 VERIFIED。

## 1. 结论

**CONDITIONAL PASS（无同题，可进阶段 2）**：未检出使用 Eurostat ESAW 分企业规模事故计数（`hsw_n2_05`）与 SBS 分规模就业（`sbs_sc_ovw`）分析欧洲跨国「1–49 人小企业占事故份额」并对照其就业份额的同行评议论文或工作论文。最邻近文献集中在三类。(1) 单一国家（美国 BLS、丹麦调查/医院登记、意大利行政区）的企业规模与伤害/漏报研究。(2) 用 Eurostat 国家汇总率/面板做异质性与决定因素回归，不按企业规模拆分事故计数。(3) ESAW 报告制度与编码质量的方法学研究。本候选的跨国分规模份额描述与既有文献不重叠。

## 2. 检索式与来源（2026-12-23）

- PubMed：`("enterprise size" OR "establishment size" OR "firm size") AND (occupational injur* OR occupational accident* OR workplace accident*)`，16 条。`("small enterprises" OR "small business*" OR "micro enterprises" OR "SMEs") AND (injuries...) AND (Europe* OR European OR cross-country)`，1 条。含 Europe 限定与 `accidents at work` 限定的组合 0 条。
- paper_search（OpenAlex / Crossref / Europe PMC）：`enterprise size occupational accidents cross-country Europe Eurostat ESAW small enterprises`、`small enterprises establishment size occupational fatal injuries rate`、`establishment size occupational injury risk small business`、`enterprise size risk of hospital treated injuries Denmark construction workers` 等。
- Google Scholar：`enterprise size occupational accidents Europe Eurostat ESAW small enterprises share`、`"accidents at work" "size of enterprise" Eurostat fatal non-fatal shares countries comparison`、`small enterprises share of fatal occupational accidents Europe cross-country comparison size class`、`"hsw_n2_05" OR "Accidents at work by size of enterprise" Eurostat study analysis`。
- 直接针对 `hsw_n2_05` 与 "Accidents at work by size of enterprise" 的检索只命中欧盟 OSH 政策指标数据库报告与 OSHwiki 条目，均为引用该数据集，未见分析论文。

## 3. 最近邻文献与差异定位

| 文献 | 数据与范围 | 与本候选的差异 |
|---|---|---|
| Sørensen, Hasle & Bach 2007, *Safety Science*, DOI [10.1016/j.ssci.2006.09.005](https://doi.org/10.1016/j.ssci.2006.09.005) | 丹麦企业调查，比较不同规模企业的工作环境与事故风险 | 单一国家问卷调查。提出小企业风险更高的假说，是本稿引言必引的起点文献，但不做 ESAW 跨国份额 |
| Oleinick, Gluck & Guire 1995, *Am J Ind Med*, DOI [10.1002/ajim.4700280102](https://doi.org/10.1002/ajim.4700280102) | 美国 BLS 分 establishment 规模的伤害率 | 美国单一国家监管数据，讨论小机构报告率偏低 |
| Dong et al. 2011, *Am J Ind Med*, DOI [10.1002/ajim.20928](https://doi.org/10.1002/ajim.20928) | 美国建筑业小 establishment 的伤害漏报 | 单一国家，主题是漏报，不是跨国分规模份额 |
| Pedersen et al. 2011, *J Occup Med Toxicol*, DOI [10.1186/1745-6673-6-11](https://doi.org/10.1186/1745-6673-6-11) | 丹麦建筑业企业规模与医院治疗伤害（研究方案） | 单一国家医院登记，只检索到研究方案 |
| Castaldo et al. 2024（在线 2023）, *Applied Economics*, DOI [10.1080/00036846.2023.2203458](https://doi.org/10.1080/00036846.2023.2203458) | Eurostat 27 国面板，解释跨国事故率异质性，含「大企业份额越高事故越低」 | 国家汇总率的决定因素回归，不拆分企业规模的事故计数份额。阶段 2 引言点名并说明差异 |
| Hollá et al. 2023, *Frontiers in Public Health*, DOI [10.3389/fpubh.2023.1118330](https://doi.org/10.3389/fpubh.2023.1118330) | 欧盟、斯洛伐克与捷克事故原因与情境 | 不做企业规模份额的跨国比较 |
| Antonelli et al. 2024, *Int J Manpower*, DOI [10.1108/ijm-01-2024-0026](https://doi.org/10.1108/ijm-01-2024-0026) | 意大利 20 个区 2010–2019 面板，经济决定因素与漏报 | 单一国家区域面板 |
| Marrocco, Antonelli & Castaldo 2025, *Economia Politica*, DOI [10.1007/s40888-025-00382-1](https://doi.org/10.1007/s40888-025-00382-1) | 按严重度建模估计非致死事故漏报偏差 | 主题是漏报校正，不是分规模跨国份额 |
| Jacinto & Aspinwall 2004, *Safety Science*, DOI [10.1016/j.ssci.2004.07.002](https://doi.org/10.1016/j.ssci.2004.07.002) | 欧盟各国事故报告与登记制度调查 | 报告制度比较，不分析分规模事故数据 |
| Molinero-Ruiz et al. 2015, *Safety Science*, DOI [10.1016/j.ssci.2015.05.005](https://doi.org/10.1016/j.ssci.2015.05.005) | ESAW 变量编码的可靠性与效度 | 编码质量研究，不涉及企业规模份额 |
| Legg et al. 2015（在线 2014）, *Safety Science*, DOI [10.1016/j.ssci.2014.11.007](https://doi.org/10.1016/j.ssci.2014.11.007) | 中小企业安全管理综述 | 综述与管理，非数据研究 |
| Wyganowska & Bańka 2026, *Applied Sciences*, DOI [10.3390/app162311571](https://doi.org/10.3390/app162311571) | EU 国家 ESAW 事故率自组织映射聚类 | 国家总体事故率聚类，未按企业规模拆分 |
| ILO De Rosa 2020、EU-OSHA MSME 报告 | 中小企业 OSH 倡议与措施概述 | 灰色文献，无 ESAW 分规模跨国份额分析 |

## 4. 定位与引用策略

- 研究定位：用 ESAW 统一法定口径下的分企业规模事故计数（致死 FAT、4 天以上缺勤非致死 D_GE4）与 SBS 分规模就业，探索性描述 2021–2024 年欧洲 24–27 国 1–49 人小企业占事故的份额，并与就业份额对照。只做描述性份额，不做行业分层、不做长时序趋势、不做因果解释。
- 引言必引 Sørensen 2007（小企业风险假说）、Castaldo 2024（Eurostat 跨国异质性）、Dong 2011 或 Oleinick 1995（小机构报告口径）、Jacinto & Aspinwall 2004 或 Molinero-Ruiz 2015（ESAW 报告与编码可比性），并逐条说明本稿与它们的差别。
- 措辞纪律：写「检索未见同题跨国分规模份额研究」，不写「首次」「填补空白」。
- 目标期刊：首选 Industrial Health（SCIE，JCR Q3/Q4（2025，二手），中科院医学 4 区（X-MOL，2025），非 Top，IF 1.6（2025，X-MOL），全 OA 不收版面费，来源：期刊登记表 2026-12-21 核）。备选 Safety Science（SCIE，中科院分区待核，新锐 2026 工程技术 2 区，非 Top，IF 6.2，订阅制，来源：期刊登记表 2026-12-10 核）。投稿前按全局规则 20 补 2–3 条 Industrial Health 本刊自引并核实。

## 5. 判定与下一步

判定：**CONDITIONAL PASS**，可进阶段 2。

- 阶段 2 首步：新建 `阶段2-Eurostat企业规模/`，落数据字典与分析计划。主指标锁定为份额型：各年 1–49 人小企业占 FAT 与占 D_GE4 的份额，与 SBS `B-S_X_O_S94` 分规模就业份额对照。样本沿用前置核查：剔除 FI/IS/NO 全 UNK，可分析国 2021 年 24、2022 年 26、2023 年 27、2024 年 FAT 25 / D_GE4 26。
- 阶段 2 必做：UNK 两种敏感性（按比例分摊、剔除高 UNK 国家），2022–2023 年 `b` 旗标说明，致死与非致死份额缺口的国家计数与中位比值，发生率只用反推就业作敏感性附注并明示分母口径窄于分子。
- 不做：行业分层（`hsw_n2_05` 无 NACE 细分）、长时序趋势（分母仅 2021–2024）、因果或显著性检验包装。
- 本轮未改任何稿件、表、图、台账、投稿锁，未推飞书（阶段中间成果按手册不推）。
