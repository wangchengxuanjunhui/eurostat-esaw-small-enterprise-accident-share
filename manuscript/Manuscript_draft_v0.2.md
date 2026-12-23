> **DRAFT v0.2 — Industrial Health submission format (draft for internal review; author block and declarations to be finalised).** Prepared 2026-12-23 for round-005 candidate 2. This version responds to the Gate B adversarial review (P0/P1) and the v0.2 supplementary analysis: the main size definition is corrected to 0–49 employees (including the 0-employee class), a paired comparison with the SBS employment share is reported, and small-count, unknown-size cut-off and 0-employee-class sensitivities are added. Unstructured abstract, numeric citations in order of first citation, 5 tables, 4 figure legends, 3 Industrial Health self-citations. Descriptive ecological analysis of published aggregate statistics; no causal claims and no significance testing.

# Share of occupational accidents in small enterprises across 24–27 European countries, 2021–2024: a descriptive ecological analysis of Eurostat accident and employment data

**Running title:** SMALL-ENTERPRISE SHARE OF EUROPEAN OCCUPATIONAL ACCIDENTS

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Small enterprises make up a large part of European employment, but cross-country descriptions of their share of occupational accidents are scarce. We analysed Eurostat counts of fatal accidents at work and non-fatal accidents with more than three days of absence by enterprise size (hsw_n2_05), together with employment by enterprise size (sbs_sc_ovw), for 24–27 European countries in 2021–2024. The main measure was the share of accidents in enterprises with 0–49 employees among accidents with known enterprise size. Across 102 country-years, the median fatal share was 0.60 (interquartile range 0.52–0.70); the median employment share of small enterprises was 0.53 in a narrower sectoral series. Across 103 country-years, the median non-fatal share was 0.36 (0.26–0.44). In paired country-years, the fatal share exceeded the employment share in 73 of 102 (71.6%), and the non-fatal share in 18 of 103 (17.5%). Within the same country-year, the fatal share exceeded the non-fatal share in 98 of 102 pairs (96.1%). Estimates were similar under alternative unknown-size cut-offs and break-flag exclusions, and the paired comparison was sensitive to the size definition. In this descriptive ecological analysis, the recorded fatal accident share exceeded the employment share in most, but not all, country-years, whereas the non-fatal share did not.

**Key words:** Occupational injuries, Accidents at work, Small enterprises, Enterprise size, Cross-country comparison, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. In Europe, Eurostat publishes annual counts of accidents at work under the European Statistics on Accidents at Work (ESAW) framework and, separately, employment by enterprise size class from the Structural Business Statistics [2]. Together these sources describe how reported occupational accidents are distributed across enterprises of different size in European countries.

Small enterprises occupy a central place in European labour markets and in occupational safety and health policy. Reviews of safety management in small and medium enterprises have emphasised limited formal safety management systems, scarce specialist expertise and a high share of informal working arrangements [3,4]. The comparative evidence on accident risk in small enterprises is mixed. In a Danish survey study, Sørensen et al. asked whether working in small enterprises carries a special risk and reported elevated exposure to several adverse working conditions alongside a lower recorded accident rate [5]. In the United States, Oleinick et al. observed that injury rates reported by the Bureau of Labor Statistics were lower in establishments with fewer than 50 employees than in larger establishments, whereas fatality rates and injury severity were higher in small establishments in several industries, and they suggested underreporting from small establishments as an explanation [6]. Dong et al. subsequently estimated that small construction establishments captured only a fraction of severe injuries in national survey data [7]. In Japan, Ichihara et al. studied occupational accidents in agricultural enterprises, where employers are not always required to report accidents, and identified permanent employment, pesticide use and long working hours as risk factors [8]. Enterprise size has also been linked to injury patterns in a wider comparative context, including the role of firm size among the determinants of workplace accidents [9,10] and disparities in work-related fatal injuries between foreign and Korean workers [11].

Comparisons of reported accident statistics across European countries are constrained by differences in reporting and registration systems. Jacinto and Aspinwall surveyed national accident reporting and registration systems in the European Union and documented differences in coverage, thresholds and procedures [12]. Molinero-Ruiz et al. assessed the reliability and validity of the coding of ESAW variables and found room for improvement in the comparability of several variables [13]. Merisalu et al. showed that Eurostat and national agricultural accident statistics can diverge widely within the same country [14]. The ESAW summary methodology defines the reporting rules and the common variables that underpin the published tables [15].

What remains unclear is how reported accidents are distributed by enterprise size across European countries and whether that distribution differs between fatal and non-fatal events. The present study used published Eurostat aggregate data to describe the share of reported occupational accidents occurring in small enterprises (0–49 employees) in 24–27 European countries in 2021–2024, to compare that share with the employment share of small enterprises in a narrower enterprise-economy sector, to contrast the fatal and non-fatal shares within the same country and year, and to examine how sensitive these quantities are to the inclusion of the 0-employee class, unknown enterprise size, small accident counts, series-break flags and the definition of small enterprise. The analysis is descriptive and ecological. It asks about shares of reported accidents and does not estimate injury rates, risk ratios or causal effects.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data sources and indicators

The analysis used published aggregate statistics from Eurostat retrieved through the Eurostat dissemination API (JSON-stat 2.0) on December 23, 2026 [2]. Two datasets were used. The first was "Accidents at work by NACE Rev. 2 activity and size of enterprise" (hsw_n2_05, DOI 10.2908/HSW_N2_05), which provides the number of accidents by severity, enterprise size class and NACE Rev. 2 activity. Two severities were analysed: fatal accidents at work (FAT) and non-fatal accidents with more than three days of absence from work (D_GE4). Only the total economy (nace_r2 = TOTAL) was available and used. The size classes in hsw_n2_05 were 0 (no employees), 1–9, 10–49, 50–249, 250–499, 500 or more, and unknown size (UNK), plus a TOTAL column. The second dataset was "Enterprise statistics by size class and NACE Rev. 2 activity" (sbs_sc_ovw, DOI 10.2908/SBS_SC_OVW), which provides employment (indic_sbs = EMP_NR) by size class. Employment was taken for the aggregate enterprise-economy sector B-S_X_O_S94 (industry, construction and market services, excluding agriculture and public administration) and size classes 0–9, 10–19, 20–49, 50–249 and 250 or more. The study period was 2021–2024, the four years for which the SBS size-class employment series was available. Aggregate rows (for example EU27_2020) were excluded, and the 30 countries with published accident counts in 2021–2024 were included. Individual-level data were not used.

### 2.2 Sample construction

The accident and employment tables were combined into a country-year-severity panel. The main definition of small enterprises was 0–49 employees, combining the 0 (no employees), 1–9 and 10–49 classes in hsw_n2_05 and the 0–9, 10–19 and 20–49 classes in sbs_sc_ovw. An alternative definition restricted to 1–49 employees (excluding the 0-employee class) was examined in sensitivity analysis E. The published metadata do not state whether the SBS 0–9 class includes enterprises with no employees, so the correspondence between the two classes is not documented. A country-year-severity row was eligible for the main sample when all five SBS size classes were available and the unknown-size share of accidents (n_unk / n_total) was 0.5 or less. Two kinds of rows were excluded. First, Finland, Iceland and Norway reported all accidents with unknown enterprise size in every year, and Ireland's fatal row in 2024 had an unknown-size share of 0.6897, giving 25 excluded rows in total. Second, SBS size-class employment was incomplete for Switzerland and Cyprus in 2021 and for Portugal in 2021, 2022 and 2024, giving 10 excluded rows. The raw panel contained 240 rows (30 countries × 4 years × 2 severities). The main sample contained 205 rows: 102 fatal and 103 non-fatal country-years. By year, the number of countries in the main sample was 24 in 2021, 26 in 2022, 27 in 2023, and 25 for fatal and 26 for non-fatal accidents in 2024. The complete country-year panel, including excluded rows and the component counts, is given in Supplementary Table S1.

Eurostat attaches status flags to published cells. A break-in-series flag (b) indicates a break in comparability, and a provisional flag (p) indicates a provisional value. A country-year was marked with a break flag when any size class carried a b flag. Flags were retained in the main analysis and examined in a sensitivity analysis.

### 2.3 Measures

The primary measure was the share of accidents in small enterprises with known enterprise size:

share = (n_0 + n_1–9 + n_10–49) / (n_total − n_unk)

This expression is equal to allocating unknown-size accidents proportionally to the known size distribution. The same measure was computed separately for fatal and for non-fatal accidents. The alternative definition (sensitivity E) used (n_1–9 + n_10–49) / (n_total − n_unk). A secondary measure used micro enterprises only (0–9 employees): (n_0 + n_1–9) / (n_total − n_unk).

The employment share of small enterprises was computed from sbs_sc_ovw as the sum of employment in the 0–9, 10–19 and 20–49 classes divided by total employment across the five size classes for sector B-S_X_O_S94. The SBS series covers only the enterprise economy (industry, construction and market services, excluding agriculture and public administration), whereas the accident counts cover all NACE activities (TOTAL). The employment share is therefore on a narrower sectoral scope and is used only as a descriptive reference, not as an equivalent denominator; a rate per employed person was not computed.

The paired comparison of accident shares with the employment share was evaluated within the same country and year as the difference (accident share minus employment share), the ratio (accident share divided by employment share, defined when the employment share was greater than zero), and the number of country-years in which the accident share exceeded the employment share.

The fatal–non-fatal gap was defined within the same country and year by the difference between the fatal share and the non-fatal share and by their ratio (fatal share divided by non-fatal share, defined when both shares were greater than zero).

### 2.4 Statistical analysis

Country-year-severity observations were summarised by the median, first and third quartiles and the minimum and maximum, together with the number of contributing countries or country-years. Summaries are presented for each year and pooled across 2021–2024. Pooled summaries treat country-years as observations without adjustment for repeated observations of the same country. As a check on the pooled summaries, a country-level summary was also computed by taking the median across years within each country and then the median and quartiles across the 27 countries. No significance tests, regression models or causal inferences were conducted, consistent with the descriptive aim of the study.

Seven sensitivity analyses were specified in advance. Analysis A excluded country-years with more than 10% of accidents of unknown enterprise size. Analysis B bounded the main share using lower and upper denominators: the lower bound divided small-enterprise accidents by all accidents including those of unknown size, and the upper bound assigned all unknown-size accidents to small enterprises. Analysis C excluded country-years carrying a break-in-series flag (b). Analysis D repeated the analysis using the narrower 0–9 employee definition. Analysis E repeated the analysis using the 1–49 employee definition that excludes the 0-employee class. Analysis F excluded country-years with fewer than 10, 20, 30 or 50 fatal accidents of known enterprise size; the corresponding thresholds did not exclude any non-fatal country-year and were not applied there. Analysis G repeated the main analysis excluding country-years whose unknown-size share exceeded 5%, 20% or 30%. The frequency of provisional flags (p) was also tabulated. A rate per 100,000 employed persons could not be constructed on a consistent numerator and denominator basis because the accident numerator covers all NACE activities while the SBS denominator covers the enterprise economy only, so rates are not reported. Analyses were performed in Python 3.14.7 with NumPy and pandas. The derived panel was cross-checked against the preceding feasibility data compilation for the 105 comparable country-years in 2023 and 2024, and all 105 values matched.

### 2.5 Study size, bias and missing data

All eligible country-years were included. No a priori sample size or power calculation was performed because the study is descriptive. Potential sources of bias include differences between national reporting systems in case definitions, coverage thresholds and reporting completeness, differences in the classification of enterprise size across countries, a high proportion of accidents with unknown enterprise size in some countries, series breaks, small fatal accident counts in some countries, and ecological confounding by economic structure and industry composition. Missing values were not imputed. Reporting follows the STROBE statement for observational studies [16].

---

## 3. RESULTS

### 3.1 Sample

Of the 240 country-year-severity rows in the raw panel, 205 entered the main analysis (Table 1). The main sample comprised 102 fatal and 103 non-fatal country-years. The number of countries with fatal data was 24 in 2021, 26 in 2022, 27 in 2023 and 25 in 2024. The corresponding numbers for non-fatal data were 24, 26, 27 and 26. Twenty-five rows were excluded because the unknown-size share of accidents exceeded 0.5: all rows for Finland, Iceland and Norway, plus the fatal row for Ireland in 2024 (unknown-size share 0.6897). Ten rows were excluded because the SBS size-class employment series was incomplete: Switzerland and Cyprus in 2021 and Portugal in 2021, 2022 and 2024.

### 3.2 Share of accidents in small enterprises

Table 2 shows the distribution of the share of accidents in enterprises with 0–49 employees. Pooled over 2021–2024, the median fatal share was 0.6047 (interquartile range 0.5198–0.7027, range 0.1429–1.0000) across 102 country-years. The median non-fatal share was 0.3632 (interquartile range 0.2578–0.4441, range 0.1637–0.5685) across 103 country-years. The median employment share of small enterprises was 0.5272 in the fatal sample and 0.5256 in the non-fatal sample, with a range of 0.3748–0.7136.

The 0-employee class contributed little to the 0–49 share in most country-years but dominated it in some. For fatal accidents, the median share of the 0-employee class within the 0–49 share was 0.0000 (third quartile 0.1384, maximum 0.6842 in Ireland in 2022), and the 0-employee class accounted for more than 20% of the 0–49 share in 19 of 102 country-years, concentrated in Ireland, Austria, Malta, Denmark, Sweden, Italy and Spain. For non-fatal accidents, the corresponding median was 0.0059 (third quartile 0.0324, maximum 0.1965 in Denmark in 2023) and no country-year exceeded 20%. Under the 1–49 definition that excludes the 0-employee class, the pooled median fatal share was 0.5534 (interquartile range 0.4563–0.6090, range 0.1429–1.0000) and the pooled median non-fatal share was 0.3414 (0.2520–0.4259, range 0.1626–0.5685).

The country-level medians, computed by taking each country's median across years and then the median across the 27 countries, were close to the pooled values: 0.6107 (interquartile range 0.5346–0.7046) for the fatal 0–49 share, 0.5496 (0.4693–0.6005) for the fatal 1–49 share, 0.3946 (0.2657–0.4648) for the non-fatal 0–49 share, and 0.3649 (0.2604–0.4128) for the non-fatal 1–49 share.

The annual medians were stable over the four years. For fatal accidents, the median 0–49 share was 0.6307 in 2021, 0.5857 in 2022, 0.6071 in 2023 and 0.6000 in 2024; the corresponding 1–49 medians were 0.5160, 0.5286, 0.5818 and 0.5617. For non-fatal accidents, the median 0–49 share was 0.3471, 0.3610, 0.3632 and 0.3773 in the same years, and the median 1–49 share was 0.3338, 0.3339, 0.3440 and 0.3497. Under the narrower 0–9 employee definition, the pooled median fatal share was 0.2918 (0.2154–0.4330) and the pooled median non-fatal share was 0.1117 (0.0730–0.1539). In 2023, the countries with the highest and lowest 0–49 fatal share were Cyprus at 1.0000 (14 accidents of known size) and the Netherlands at 0.3548 (31 accidents). Lithuania (0.3750, 32 accidents) and Czechia (0.3846, 78 accidents) were also below 0.40, while Ireland (0.8824, 40 accidents) and Greece (0.8246, 60 accidents) were above 0.80. For non-fatal accidents in 2023, the lowest 0–49 shares were in Croatia (0.1637, 9,161 accidents), Latvia (0.1903) and Lithuania (0.2076), and the highest were in Cyprus (0.5685), France (0.5234) and Italy (0.5221).

### 3.3 Comparison with the employment share of small enterprises

Table 5 compares the accident share with the SBS employment share within the same country-year. Under the 0–49 definition for fatal accidents, the accident share exceeded the employment share in 73 of 102 paired country-years (71.6%). The median difference (accident share minus employment share) was 0.0890 (interquartile range −0.0040–0.1960, range −0.2484–0.4082), and the median ratio was 1.1855 (interquartile range 0.9920–1.4123, range 0.365–1.861). By year, the fatal share exceeded the employment share in 18 of 24 pairs in 2021, 17 of 26 in 2022, 19 of 27 in 2023 and 19 of 25 in 2024; the median differences were 0.0857, 0.1014, 0.1257 and 0.0858, and the median ratios were 1.1715, 1.2050, 1.2180 and 1.1690. The fatal share exceeded the employment share in all four years in Austria, Belgium, Germany, Denmark, Spain, France, Croatia, Hungary, Italy, Romania and Sweden; in none of the four years in Bulgaria, Estonia and the Netherlands; and in one of four years in Czechia, Poland and Slovakia. Under the 1–49 definition excluding the 0-employee class, the fatal share exceeded the employment share in 56 of 102 pairs (54.9%), with a median difference of 0.0370 (interquartile range −0.0503–0.1006) and a median ratio of 1.0635 (0.9088–1.2032).

For non-fatal accidents under the 0–49 definition, the accident share exceeded the employment share in 18 of 103 paired country-years (17.5%). The median difference was −0.1871 (interquartile range −0.2897 to −0.0273, range −0.3893–0.1090), and the median ratio was 0.6900 (0.4845–0.9380). By year, the non-fatal share exceeded the employment share in 4 of 24 pairs in 2021, 4 of 26 in 2022, 5 of 27 in 2023 and 5 of 26 in 2024. Country-years exceeding the employment share were concentrated in Denmark and France (four of four years each), Luxembourg (four of four), Switzerland (three of three), Spain (two of four) and Sweden (one of four). Under the 1–49 definition, the non-fatal share exceeded the employment share in 12 of 103 pairs (11.7%), with a median difference of −0.1871 (interquartile range −0.2911 to −0.0570) and a median ratio of 0.686 (0.4655–0.8965).

### 3.4 Fatal versus non-fatal share within the same country-year

Paired fatal and non-fatal shares were available for 102 country-years in 27 countries (Table 3). The fatal share exceeded the non-fatal share in 98 of 102 pairs (96.1%). The median difference (fatal share minus non-fatal share) was 0.2672 (interquartile range 0.1883–0.3463, range −0.2673 to 0.5550), and the median ratio was 1.7685 (interquartile range 1.4683–2.2313, range 0.348–4.172). By year, the fatal share exceeded the non-fatal share in 23 of 24 pairs in 2021, 25 of 26 in 2022, 26 of 27 in 2023 and 24 of 25 in 2024. The median difference was 0.2665, 0.2700, 0.2602 and 0.2650 in the four years, and the median ratio was 1.8655, 1.8740, 1.7510 and 1.7750. The four country-years in which the fatal share was lower than the non-fatal share were Luxembourg in 2021 and 2024 and the Netherlands in 2022 and 2023.

### 3.5 Sensitivity analyses

Table 4 shows the sensitivity analyses. After excluding country-years with more than 10% unknown enterprise size (analysis A), the median fatal share was 0.6042 across 79 country-years and the median non-fatal share was 0.3601 across 95 country-years. There were 23 fatal and 8 non-fatal country-years with a high unknown-size share, involving Austria, Czechia, Germany and Denmark in all four years, Ireland in 2022 and 2023, Italy in 2021 and 2022, Malta in 2021, and Slovakia in 2022 and 2024 for fatal accidents, and Greece and Ireland in all four years for non-fatal accidents. The unknown-size share had a median of 0.0012 for fatal accidents (interquartile range 0.0000–0.0534, maximum 0.3438) and 0.0032 for non-fatal accidents (0.0000–0.0525, maximum 0.3409). It exceeded 20% in 11 fatal and 4 non-fatal country-years and 30% in 2 fatal and 2 non-fatal country-years. Excluding country-years above 5%, 20% or 30% unknown size (analysis G) gave median fatal shares of 0.6020 (76 country-years), 0.6111 (91) and 0.6047 (100), and median non-fatal shares of 0.3552 (77), 0.3668 (99) and 0.3668 (101).

Under the bounding analysis (analysis B), the median fatal share ranged from 0.5918 (lower bound) to 0.6276 (upper bound), and the median non-fatal share ranged from 0.3333 to 0.4030. After excluding country-years carrying a break-in-series flag (analysis C), the median fatal share was 0.6041 across 100 country-years and the median non-fatal share was 0.3617 across 102 country-years. Break flags were recorded for Greece in 2023 and France in 2022 for fatal accidents and for France in 2022 for non-fatal accidents. No provisional flags were recorded in the main sample. Under the 0–9 employee definition (analysis D), the median shares were 0.2918 for fatal and 0.1117 for non-fatal accidents. Under the 1–49 definition excluding the 0-employee class (analysis E), the median shares were 0.5534 for fatal and 0.3414 for non-fatal accidents.

Fatal accident counts of known size were small in some country-years: the median was 47 (interquartile range 25–93, range 4–824), 19 country-years had fewer than 20 known-size fatal accidents and 57 had fewer than 50. After excluding country-years below 10, 20, 30 or 50 known-size fatal accidents (analysis F), the median fatal share was 0.6042 (95 country-years), 0.6111 (83), 0.6286 (69) and 0.6238 (45), respectively. Non-fatal counts of known size were much larger (median 23,439, minimum 1,314), so no non-fatal country-year was excluded by these thresholds and the non-fatal median remained 0.3632. Across all sensitivity analyses the fatal–non-fatal difference was unchanged in direction.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat data for 24–27 European countries found that enterprises with 0–49 employees accounted for a median share of about 60% of fatal accidents with known enterprise size in 2021–2024 and about 36% of non-fatal accidents with more than three days of absence. Small enterprises accounted for a median 53% of employment in the SBS enterprise economy, a series with a narrower sectoral scope than the accident counts. In paired country-years, the fatal accident share exceeded the employment share in 73 of 102 observations (71.6%), with a median difference of 0.09 and a median ratio of 1.19, although the first quartile of the difference was slightly below zero; the non-fatal share was below the employment share in 82.5% of paired country-years. Within the same country-year, the fatal share exceeded the non-fatal share in 98 of 102 pairs (96.1%). The main estimates changed little under alternative unknown-size cut-offs or after excluding break-flagged country-years, and the fatal median share fell to 0.55 when the 0-employee class was excluded, which also moved the paired excess over the employment share close to an even split.

The comparison of fatal and non-fatal shares is the central descriptive finding. A higher share of fatal than non-fatal accidents in small enterprises is consistent with two broad and non-exclusive explanations. The first is differential reporting: several studies have suggested that occupational injuries in small establishments are under-recorded relative to larger establishments [6,7], and national analyses have found evidence of under-notification of less severe accidents [10]. If non-fatal accidents in small enterprises are less completely captured than fatal accidents, the non-fatal share will be biased downward relative to the fatal share, and the gap will be larger where reporting is weaker. The second is a difference in the severity composition or in the mix of exposures across enterprise sizes, for example a higher concentration of fatal risks such as machinery, work at height, vehicles or lone working in small firms [5,8]. Published aggregate counts cannot separate these mechanisms. The gap is therefore a descriptive feature of the recorded data rather than an estimate of excess risk.

The absolute level of the fatal share also needs careful interpretation. Shares of accidents do not describe risk per worker or per hour worked. Without a size-class-specific denominator that matches the accident numerator in activity and coverage, a share can be high either because small enterprises experience more fatal accidents or because they employ more people. The SBS employment series used here covers the enterprise economy (B-S_X_O_S94), whereas the accident series covers all NACE activities including agriculture and public administration, so a rate per employed person could not be computed on a consistent basis and was not reported. The correspondence between the SBS 0–9 class and the hsw 0-employee class is also not documented. Even a consistent denominator would need to account for the self-employed and for hours worked. The descriptive shares reported here are therefore a first step in documenting the distribution of recorded accidents, not an estimate of relative risk.

The findings sit alongside a mixed comparative literature. Sørensen et al. questioned whether small enterprises carry a special risk and showed that survey-based measures of working conditions and officially recorded accident rates can point in different directions [5]. Oleinick et al. showed that lower reported injury rates in small United States establishments were inconsistent with higher reported fatality rates and greater injury severity, and argued that underreporting was plausible [6]. Dong et al. found that small construction establishments were most likely to underreport severe injuries [7]. The present cross-country data place the recorded fatal share above the employment share in most paired country-years while the non-fatal share is mostly below it; this contrast was sensitive to the inclusion of the 0-employee class. The pattern is compatible with the underreporting hypothesis but, as with the earlier studies, does not establish it.

Several further points connect the results to European policy and measurement. Castaldo et al. used Eurostat data for 27 countries in 2010–2018 and found that productive-system characteristics, including firm size, together with business-cycle and territorial variables explained cross-country heterogeneity in workplace accidents [9]. Antonelli et al. analysed Italian regional data for 2010–2019 and found evidence of under-notification of moderate accidents and an inverse association between firm size and accident rates [10]. The present analysis differs from both in its unit of description: rather than modelling national or regional rates, it describes the distribution of recorded accidents across enterprise size classes and contrasts fatal with non-fatal events. The ESAW framework was designed to improve comparability across countries, and studies of its reporting and coding practices continue to identify differences in coverage and classification [12,13,14,15]. Enterprise size is itself a variable whose completeness varies across countries. In the present data, several countries reported a substantial proportion of accidents with unknown enterprise size, and a small number of series-break flags were present. Results were similar after excluding these observations, but reporting completeness constrains any cross-country comparison. For prevention policy, small enterprises are a recognised target of occupational safety and health support [3,4], and the descriptive pattern reported here, if confirmed with denominator data of matching scope, would support attention to fatal risks in small enterprises as well as to the recording of non-fatal injuries.

### Limitations

This is an ecological analysis of published national aggregates and cannot estimate individual-level risk, identify causal effects or distinguish underreporting from differences in hazard exposure and severity composition. The analysis was restricted to 2021–2024, the period for which the SBS size-class employment series was available, and to 24–27 of 30 countries. The accident data have no industry breakdown, and industry structure may differ across enterprise sizes within and between countries. Enterprise size is recorded with a category for unknown size, and the handling of these accidents was examined through sensitivity analyses because the underlying reason for missing classification cannot be determined from the published tables. The main definition includes the 0-employee class, which is the counterpart of the SBS 0–9 class for enterprises without employees; this class accounted for more than 20% of the small-enterprise fatal share in 19 country-years, and excluding it reduced the median fatal share from 0.60 to 0.55 and the proportion of paired country-years above the employment share from 71.6% to 54.9%. Whether the SBS 0–9 class includes units with no employees cannot be confirmed from the published metadata. The employment denominator covers only the enterprise economy and has a narrower sectoral scope than the accident counts. Break-in-series and provisional flags were sparse in this period (two fatal and one non-fatal break flag; no provisional flags) but indicate that some country-years are not fully comparable. Fatal counts of known size were small in several country-years (median 47; 19 country-years below 20), although threshold sensitivity analyses gave similar medians. Country-years were pooled without weighting or adjustment for repeated observations of the same country, and the medians and quartiles across 102–103 observations do not have the interpretation of a probability sample; country-level medians were close to the pooled values. No statistical tests were performed because the aim was description, so comparisons of medians across years or countries are not accompanied by formal inference. The analysis was not pre-registered, and reporting followed STROBE where applicable [16].

### Conclusions

Across 24–27 European countries in 2021–2024, enterprises with 0–49 employees accounted for a median share of about 60% of fatal accidents with known enterprise size and about 36% of non-fatal accidents. In paired country-years, the fatal share exceeded the employment share of the narrower SBS enterprise economy in 71.6% of observations, but the excess depended on the inclusion of the 0-employee class and on the size definition, and the non-fatal share was mostly below the employment share. The fatal share exceeded the non-fatal share in 96% of paired country-years. The pattern is compatible with differential reporting of non-fatal accidents in small enterprises as well as with differences in hazard exposure, and it cannot be read as an estimate of risk. Routine publication of accident counts by enterprise size alongside employment denominators of matching scope would allow the distribution of occupational injuries across enterprise sizes to be monitored more directly across Europe.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics, no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW and SBS data are available from https://ec.europa.eu/eurostat/databrowser/ (indicators hsw_n2_05 and sbs_sc_ovw). Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [16]. A STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Sample construction and number of countries in the main sample, by year and severity

| Step | Fatal | Non-fatal | Both |
|---|---|---|---|
| Raw country-year-severity rows (30 countries × 4 years × 2 severities) | 120 | 120 | 240 |
| Excluded: unknown-size share >0.5 (FI, IS, NO all years; IE 2024 fatal) | 13 | 12 | 25 |
| Excluded: SBS size-class employment incomplete (CH, CY 2021; PT 2021, 2022, 2024) | 5 | 5 | 10 |
| Main sample rows | 102 | 103 | 205 |
| Countries in 2021 | 24 | 24 | 24 |
| Countries in 2022 | 26 | 26 | 26 |
| Countries in 2023 | 27 | 27 | 27 |
| Countries in 2024 | 25 | 26 | — |

The main sample required all five SBS size classes (0–9, 10–19, 20–49, 50–249, 250+) and an unknown-size share of accidents of 0.5 or less. FI, Finland. IS, Iceland. NO, Norway. IE, Ireland. CH, Switzerland. CY, Cyprus. PT, Portugal. SBS, Structural Business Statistics.

### Table 2. Share of accidents in enterprises with 0–49 employees among accidents with known enterprise size, by year and severity, 2021–2024

**Panel A. Fatal accidents (FAT)**

| Year | Countries, n | Median | Q1–Q3 | Range | Employment share, median |
|---|---|---|---|---|---|
| 2021 | 24 | 0.6307 | 0.4964–0.7149 | 0.1429–0.8438 | 0.5356 |
| 2022 | 26 | 0.5857 | 0.5070–0.6657 | 0.3600–0.8889 | 0.5263 |
| 2023 | 27 | 0.6071 | 0.5212–0.7165 | 0.3548–1.0000 | 0.5256 |
| 2024 | 25 | 0.6000 | 0.5370–0.7308 | 0.2500–0.8000 | 0.5235 |
| Pooled 2021–2024 | 102 | 0.6047 | 0.5198–0.7027 | 0.1429–1.0000 | 0.5272 |

**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**

| Year | Countries, n | Median | Q1–Q3 | Range | Employment share, median |
|---|---|---|---|---|---|
| 2021 | 24 | 0.3471 | 0.2592–0.4193 | 0.1765–0.5301 | 0.5356 |
| 2022 | 26 | 0.3610 | 0.2602–0.4404 | 0.1797–0.5618 | 0.5263 |
| 2023 | 27 | 0.3632 | 0.2562–0.4778 | 0.1637–0.5685 | 0.5256 |
| 2024 | 26 | 0.3773 | 0.2600–0.4409 | 0.1702–0.5606 | 0.5179 |
| Pooled 2021–2024 | 103 | 0.3632 | 0.2578–0.4441 | 0.1637–0.5685 | 0.5256 |

**Panel C. Micro enterprises (0–9 employees), pooled 2021–2024**

| Severity | Country-years, n | Median | Q1–Q3 | Range |
|---|---|---|---|---|
| Fatal | 102 | 0.2918 | 0.2154–0.4330 | 0.0000–0.8000 |
| Non-fatal | 103 | 0.1117 | 0.0730–0.1539 | 0.0341–0.3021 |

**Panel D. Alternative definition excluding the 0-employee class (1–49 employees), pooled 2021–2024**

| Severity | Country-years, n | Median | Q1–Q3 | Range |
|---|---|---|---|---|
| Fatal | 102 | 0.5534 | 0.4563–0.6090 | 0.1429–1.0000 |
| Non-fatal | 103 | 0.3414 | 0.2520–0.4259 | 0.1626–0.5685 |

The main share (Panels A and B) is the number of accidents in small enterprises (hsw_n2_05 size classes 0, 1–9 and 10–49) divided by the number of accidents with known enterprise size (total minus unknown). Its equivalence to proportional allocation of unknown-size accidents holds by construction. Panel C uses the 0–9 employee classes (0 plus 1–9) and Panel D uses the 1–49 classes (1–9 plus 10–49, excluding the 0-employee class). The employment share is SBS employment in size classes 0–9, 10–19 and 20–49 divided by employment in all five size classes for sector B-S_X_O_S94; the SBS series covers a narrower sectoral scope than the accident counts. Pooled rows treat country-years as observations. Annual medians for the 1–49 definition were 0.5160, 0.5286, 0.5818 and 0.5617 for fatal accidents and 0.3338, 0.3339, 0.3440 and 0.3497 for non-fatal accidents in 2021–2024.

### Table 3. Fatal versus non-fatal share of accidents in small enterprises (0–49 employees) within the same country-year

| Period | Paired country-years, n | FAT > D_GE4, n (%) | Difference, median (Q1–Q3) | Ratio, median (Q1–Q3) |
|---|---|---|---|---|
| 2021 | 24 | 23 (95.8) | 0.2665 (0.2300–0.3645) | 1.8655 (1.4467–2.3865) |
| 2022 | 26 | 25 (96.2) | 0.2700 (0.1883–0.3297) | 1.8740 (1.4852–2.2043) |
| 2023 | 27 | 26 (96.3) | 0.2602 (0.1762–0.3614) | 1.7510 (1.4900–2.1195) |
| 2024 | 25 | 24 (96.0) | 0.2650 (0.1966–0.3242) | 1.7750 (1.4680–2.2080) |
| Pooled 2021–2024 | 102 | 98 (96.1) | 0.2672 (0.1883–0.3463) | 1.7685 (1.4683–2.2313) |

The difference is the fatal share minus the non-fatal share. The ratio is the fatal share divided by the non-fatal share. The pooled analysis covers 27 countries. The four country-years with a negative difference were Luxembourg in 2021 and 2024 and the Netherlands in 2022 and 2023.

### Table 4. Sensitivity analyses of the share of accidents in small enterprises, pooled 2021–2024

| Analysis | Fatal country-years, n | Fatal median | Non-fatal country-years, n | Non-fatal median |
|---|---|---|---|---|
| Main analysis (0–49 employees, known-size share) | 102 | 0.6047 | 103 | 0.3632 |
| A. Excluding unknown-size share >10% | 79 | 0.6042 | 95 | 0.3601 |
| B. Lower bound (unknown included in denominator) | 102 | 0.5918 | 103 | 0.3333 |
| B. Upper bound (all unknown assigned to small enterprises) | 102 | 0.6276 | 103 | 0.4030 |
| C. Excluding series-break flag (b) | 100 | 0.6041 | 102 | 0.3617 |
| D. Micro enterprises (0–9 employees) | 102 | 0.2918 | 103 | 0.1117 |
| E. Excluding the 0-employee class (1–49 employees) | 102 | 0.5534 | 103 | 0.3414 |
| F1. Excluding <10 known-size fatal accidents | 95 | 0.6042 | 103 | 0.3632 |
| F2. Excluding <20 known-size fatal accidents | 83 | 0.6111 | 103 | 0.3632 |
| F3. Excluding <30 known-size fatal accidents | 69 | 0.6286 | 103 | 0.3632 |
| F4. Excluding <50 known-size fatal accidents | 45 | 0.6238 | 103 | 0.3632 |
| G1. Unknown-size share ≤5% | 76 | 0.6020 | 77 | 0.3552 |
| G2. Unknown-size share ≤20% | 91 | 0.6111 | 99 | 0.3668 |
| G3. Unknown-size share ≤30% | 100 | 0.6047 | 101 | 0.3668 |

The main analysis allocates unknown-size accidents proportionally to the known size distribution. Analysis A excluded country-years with more than 10% of accidents of unknown enterprise size (the cut-off ≤10% corresponds to analysis G row n=79/n=95, with the same estimates as A). Analysis B reports lower and upper bounds. Analysis C excluded country-years in which any size class carried a break-in-series flag. Analysis D uses the 0–9 employee definition; analysis E uses the 1–49 employee definition that excludes the 0-employee class. Analyses F1–F4 excluded country-years with fewer than 10, 20, 30 or 50 fatal accidents of known enterprise size; non-fatal counts never fell below these thresholds. Analyses G1–G3 excluded country-years whose unknown-size share exceeded 5%, 20% or 30%. No provisional flag was recorded in the main sample.

### Table 5. Paired comparison of the accident share with the SBS employment share within the same country-year, 2021–2024

| Severity and size definition | Paired country-years, n | Accident share > employment share, n (%) | Difference, median (Q1–Q3) | Ratio, median (Q1–Q3) |
|---|---|---|---|---|
| Fatal, 0–49 employees | 102 | 73 (71.6) | 0.0890 (−0.0040–0.1960) | 1.1855 (0.9920–1.4123) |
| Fatal, 1–49 employees (excluding 0-employee class) | 102 | 56 (54.9) | 0.0370 (−0.0503–0.1006) | 1.0635 (0.9088–1.2032) |
| Non-fatal, 0–49 employees | 103 | 18 (17.5) | −0.1871 (−0.2897–−0.0273) | 0.6900 (0.4845–0.9380) |
| Non-fatal, 1–49 employees (excluding 0-employee class) | 103 | 12 (11.7) | −0.1871 (−0.2911–−0.0570) | 0.6860 (0.4655–0.8965) |

The difference is the accident share minus the SBS employment share, and the ratio is the accident share divided by the employment share. The employment share is based on SBS size classes 0–9, 10–19 and 20–49 in sector B-S_X_O_S94 (industry, construction and market services, excluding agriculture and public administration) and has a narrower sectoral scope than the accident counts, which cover all NACE activities. The comparison is therefore descriptive and not a rate ratio. By year for the fatal 0–49 comparison, the accident share exceeded the employment share in 18 of 24 pairs in 2021, 17 of 26 in 2022, 19 of 27 in 2023 and 19 of 25 in 2024; the annual median differences were 0.0857, 0.1014, 0.1257 and 0.0858.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: 30 European countries × 4 years × 2 severities (240 country-year-severity rows), exclusions for all or almost all accidents with unknown enterprise size (Finland, Iceland and Norway in all years; the 2024 fatal row for Ireland) and for incomplete SBS size-class employment (Switzerland and Cyprus in 2021; Portugal in 2021, 2022 and 2024, both severities), and the main sample of 205 rows (102 fatal, 103 non-fatal).
- **Figure 2.** Country-level share of fatal and non-fatal accidents in enterprises with 0–49 employees and employment share of small enterprises in 2023 (27 countries), with countries ordered by the fatal share.
- **Figure 3.** Distribution of the within-country-year difference between the fatal share and the non-fatal share of accidents in small enterprises (102 paired country-years, 2021–2024), showing the four country-years with a negative difference.
- **Figure 4.** Sensitivity of the median share of accidents in small enterprises to alternative handling of unknown enterprise size, series-break flags and the definition of small enterprise (analyses A–E) for fatal and non-fatal accidents, pooled 2021–2024.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82.
2. Eurostat. Accidents at work by NACE Rev. 2 activity and size of enterprise (hsw_n2_05) and Enterprise statistics by size class and NACE Rev. 2 activity (sbs_sc_ovw, EMP_NR) [online database]. https://ec.europa.eu/eurostat/databrowser/ (accessed December 23, 2026).
3. Vinberg S (2020) Occupational safety and health challenges in small-scale enterprises. Ind Health **58**, 303–305.
4. Legg SJ, Olsen KB, Laird IS, Hasle P (2015) Managing safety in small and medium enterprises. Safety Science **71**, 189–196.
5. Sørensen OH, Hasle P, Bach E (2007) Working in small enterprises – Is there a special risk? Safety Science **45**, 1044–1059.
6. Oleinick A, Gluck JV, Guire KE (1995) Establishment size and risk of occupational injury. Am J Ind Med **28**, 1–21.
7. Dong XS, Fujimoto A, Ringen K, Stafford E, Platner JW, Gittleman JL, Wang X (2011) Injury underreporting among small establishments in the construction industry. Am J Ind Med **54**, 339–349.
8. Ichihara G, Matsukawa T, Kitamura F, Yokoyama K (2019) Risk factors for occupational accidents in agricultural enterprises in Japan. Ind Health **57**, 627–636.
9. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946.
10. Antonelli MA, Castaldo A, Forti M, Marrocco A, Salustri A (2024) Workplace accidents, economic determinants and underreporting: an empirical analysis in Italy. Int J Manpower **45**, 1555–1572.
11. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. DOI: 10.2486/indhealth.2026-0087 (Epub ahead of print).
12. Jacinto C, Aspinwall EM (2004) A survey on occupational accidents' reporting and registration systems in the European Union. Safety Science **42**, 933–960.
13. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79.
14. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
15. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
16. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457.
