# 参考文献核验 · 阶段3-Eurostat企业规模 Manuscript_draft_v0.1

> 核验日期：2026-12-23 ｜ 工具：`reference_verify`（15 条带 DOI 文献全部 VERIFIED）＋ `paper_cite`（Crossref 卷期页）＋ `paper_get`（题名、作者）＋ Eurostat 官方数据库（1 条）
> 结果：16 条参考文献中 15 条经 `reference_verify` 核验 VERIFIED（含 3 条 Industrial Health 本刊自引），1 条 Eurostat 官方数据库为数据源页面。

| # | 文献 | DOI / 链接 | 核验 |
|---|---|---|---|
| 1 | Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health 50, 73–82. | 10.5271/sjweh.4132 | VERIFIED |
| 2 | Eurostat. Accidents at work by NACE Rev. 2 activity and size of enterprise (hsw_n2_05) and Enterprise statistics by size class and NACE Rev. 2 activity (sbs_sc_ovw, EMP_NR) [online database]. Accessed December 23, 2026. | https://ec.europa.eu/eurostat/databrowser/ | 官方数据源（JSON-stat API 缓存，2026-12-23 抓取） |
| 3 | Vinberg S (2020) Occupational safety and health challenges in small-scale enterprises. Ind Health 58, 303–305. | 10.2486/indhealth.58_400 | VERIFIED · **Industrial Health 自引 1** |
| 4 | Legg SJ, Olsen KB, Laird IS, Hasle P (2015) Managing safety in small and medium enterprises. Safety Science 71, 189–196. | 10.1016/j.ssci.2014.11.007 | VERIFIED |
| 5 | Sørensen OH, Hasle P, Bach E (2007) Working in small enterprises – Is there a special risk? Safety Science 45, 1044–1059. | 10.1016/j.ssci.2006.09.005 | VERIFIED |
| 6 | Oleinick A, Gluck JV, Guire KE (1995) Establishment size and risk of occupational injury. Am J Ind Med 28, 1–21. | 10.1002/ajim.4700280102 | VERIFIED |
| 7 | Dong XS, Fujimoto A, Ringen K, Stafford E, Platner JW, Gittleman JL, Wang X (2011) Injury underreporting among small establishments in the construction industry. Am J Ind Med 54, 339–349. | 10.1002/ajim.20928 | VERIFIED |
| 8 | Ichihara G, Matsukawa T, Kitamura F, Yokoyama K (2019) Risk factors for occupational accidents in agricultural enterprises in Japan. Ind Health 57, 627–636. | 10.2486/indhealth.2017-0218 | VERIFIED · **Industrial Health 自引 2** |
| 9 | Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics 56, 2931–2946. | 10.1080/00036846.2023.2203458 | VERIFIED（Crossref 年份 2023，第 56 卷） |
| 10 | Antonelli MA, Castaldo A, Forti M, Marrocco A, Salustri A (2024) Workplace accidents, economic determinants and underreporting: an empirical analysis in Italy. Int J Manpower 45, 1555–1572. | 10.1108/ijm-01-2024-0026 | VERIFIED |
| 11 | Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. | 10.2486/indhealth.2026-0087 | VERIFIED · **Industrial Health 自引 3** |
| 12 | Jacinto C, Aspinwall EM (2004) A survey on occupational accidents' reporting and registration systems in the European Union. Safety Science 42, 933–960. | 10.1016/j.ssci.2004.07.002 | VERIFIED |
| 13 | Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science 79, 72–79. | 10.1016/j.ssci.2015.05.005 | VERIFIED |
| 14 | Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. | 10.15159/ar.19.190 | VERIFIED（DataCite 记录无卷页，按无卷页格式引用） |
| 15 | European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. | 10.2785/40882 | VERIFIED（record 首作者 European Commission. Eurostat.） |
| 16 | von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370, 1453–1457. | 10.1016/S0140-6736(07)61602-X | VERIFIED |

## 本刊自引检查（全局第 20 条）

- 拟投 Industrial Health，自引 3 条（编号 3、8、11），均为 Industrial Health 2019–2026 年真实文章，经 `paper_get` + `reference_verify` + `paper_cite` 核实：≥2 且 ≤3，满足。
- 三条均与主题直接相关：小规模企业的职业安全健康挑战（#3）、日本农业企业职业事故及报告制度（#8）、外籍与韩国工人致死性职业伤害差异（#11）。
- 正文引用与文献编号一一对应：首次出现顺序 1–16 与编号一致（`check_numbers_v01.py` 断言通过，35 处引用标记）。

## 核验中更正的卷期页

- `reference_verify` 只核对题名/首作者/年份；卷期页以 `paper_cite` 返回的 Crossref 记录为准：#3 原拟 199–201，实为 303–305；#12 原拟 1167–1186，实为 933–960；#13 原拟 101–108，实为 72–79；#4 原拟 1–2，实为 189–196；#10 补全 45(8), 1555–1572。
