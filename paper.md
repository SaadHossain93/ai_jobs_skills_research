---
title: "Who Loses, Who Gains, and What Employers Ask For: AI, Jobs and Skills in the United States, India and Bangladesh"
author:
  - "Saad Bin Hossain"
  - "Independent researcher"
  - "MS in Business Analytics, Southern New Hampshire University"
date: "December 2026 (working paper, version 1.1)"
---

# Abstract

This paper asks four questions about artificial intelligence (AI) and work: where American jobs are being lost and gained, how people are trained for work and whether they had training before, which skills employers ask for compared with the skills workers bring, and how the picture changes outside the West, in India and Bangladesh. It combines eight open or public sources: US Bureau of Labor Statistics (BLS) employment projections with AI exposure categories for 831 occupations; a 30,240-ad random sample of US federal job ads (USAJOBS, 2020 to 2025); the Indeed Hiring Lab AI Tracker for nine countries; the O\*NET 31.1 occupational database; published findings from the Stanford "Canaries in the Coal Mine" study; 13,679 Indian job ads from Naukri (late 2024); 5,109 unique Bangladeshi job ads from Bdjobs (2025 to 2026); and the Bangladesh Labour Force Survey (LFS) 2022 and 2024.

Four findings stand out. First, BLS projects that the most AI-exposed occupations, which hold 31.3% of US jobs, will grow by only 2.0% from 2025 to 2035, the slowest of the four exposure groups, with losses concentrated in clerical and customer service work and gains in software, data and analytical work. Second, US federal job ads did not ask for more AI after ChatGPT: ads naming an AI term or AI tool rose from 0.65% (2020) to 1.03% (2022) and then stayed near 1%. The large 2025 shift away from highly exposed occupations in federal ads coincides with the 2025 federal hiring freeze, not with the launch of ChatGPT. Third, AI-exposed jobs are degree jobs that rely most on language skills: writing, reading comprehension and speaking show the largest importance gaps between the most and least exposed occupations. Fourth, the three countries sit at very different points. Indian data and tech ads mention AI or machine learning in a third of cases; Bangladeshi ads mention AI in under 1% of cases and ask mostly for sales; and in Bangladesh the share of people aged 15 and over who received vocational training in the last 12 months fell from 1.46% to 0.48% between the 2022 and 2024 surveys, while women's labour force participation fell from 42.8% to 38.4%. Employment fell from 70.47 million to 69.09 million, with women down 1.99 million and men up 0.61 million, and the share of jobs held by managers, professionals and technicians fell from 9.9% to 8.4%. University graduates have the highest unemployment rate of any education group, and it rose from 12.0% to 13.54% (from 18.88% to 20.39% for women graduates); graduates now make up a third of all unemployed people.

The paper documents each data step so that every number can be traced to a file and a source. All results are descriptive. None of them shows that AI caused a change.

# 1. Introduction

Public debate about AI and jobs moves faster than the evidence. Forecasts of mass job loss sit next to reports that AI creates new kinds of work, and most of both comes from the United States and Western Europe. Two things are often missing: a careful look at what job data actually show so far, and a view from countries whose labour markets look very different from the American one.

This study takes a practical approach. Rather than build one new measure, it brings together several existing open sources, each answering part of the question, and is explicit about what each can and cannot show. It looks at three countries. The United States is the case most studies cover and the one with the richest data. India is a middle case: a neighbour of Bangladesh with a large IT and outsourcing sector that is directly exposed to AI tools. Bangladesh is a lower-middle-income economy where most work is informal and agricultural, and where public data on skills demand are thin.

A second aim is method. Each section says how the data were found, cleaned and analysed, including the steps that failed and the choices made. The full step-by-step log is in `docs/methods-log.md`, and the code and processed tables are in this repository.

# 2. Research questions

- **RQ1. Losses and gains.** Where are Americans losing and gaining jobs, and how does this line up with how exposed each occupation is to AI?
- **RQ2. Training.** How are people trained for work, and how much training or experience do jobs expect them to bring?
- **RQ3. Skills demand and supply.** Which skills do employers ask for, and how does this compare with what workers have?
- **RQ4. A non-Western comparison.** How do the answers differ between the United States, India and Bangladesh?

# 3. Data and methods

The study used eight sources. Table 1 lists them; Sections 3.1 to 3.9 describe each step. A full list of the 31 sources that were checked, including those not used, is in `references.md`.

**Table 1. Data used in this study**

| # | Source | Country | Unit and size | Period | Licence | Used for |
|---|---|---|---|---|---|---|
| 1 | Career Bridge, Bdjobs job ads (Mendeley Data) | Bangladesh | 5,109 unique ads (from 231,112 rows) | Jun 2025 to Jun 2026 | CC BY 4.0 | RQ3, RQ4 |
| 2 | BLS AI exposure categories and 2025-35 projections | US | 831 occupations | 2025 to 2035 | US government, public domain | RQ1, RQ2 |
| 3 | Canaries in the Coal Mine (Brynjolfsson, Chandar and Chen) | US | Published findings (ADP payroll data, private) | Nov 2022 to Jun 2026 | Cited only | RQ1 |
| 4 | USAJOBS coded (Loyola), random sample | US | 30,240 federal ads | 2020 to 2025 | MIT | RQ1, RQ3 |
| 5 | Indeed Hiring Lab AI Tracker | US and 8 others | Daily share of postings | 2019 to Nov 2026 | CC BY 4.0 | RQ1, RQ4 |
| 6 | Naukri jobs dataset (Hugging Face) | India | 13,679 unique ads | mostly Nov to Dec 2024 | CC BY-NC 4.0 | RQ3, RQ4 |
| 7 | O\*NET 31.1 | US | 923 occupations | 2026 release | CC BY 4.0 | RQ2, RQ3 |
| 8 | Bangladesh Labour Force Survey 2022 and 2024 (BBS) | Bangladesh | National survey, 123,264 households a year | 2022, 2024 | Government report | RQ2, RQ4 |

## 3.1 How the sources were found

The search began with Bangladesh, because that is where data are hardest to find. The first dataset found was the Career Bridge collection of Bdjobs ads on Mendeley Data. When its descriptions proved too short to show skills (Section 3.2), the search moved to US job-ad datasets from 2023 or later with full text. Kaggle, Hugging Face, the USAJOBS developer site and academic data pages were searched, and each candidate page was opened and recorded with its rows, dates, fields, licence, size and whether an account was needed. The USAJOBS coded dataset was chosen first because it is free, needs no account, spans the launch of ChatGPT in November 2022, and already carries skill codes and AI scores for each ad. India was then added as a middle case, and Hugging Face, Kaggle, Mendeley Data, Indeed Hiring Lab and India's microdata portal were searched the same way.

Two candidate datasets were rejected after inspection. An "India Tech Career Intelligence" dataset (on Mendeley Data and Hugging Face) repeated one template sentence per job title and contained records that contradicted themselves, so it was treated as likely generated rather than collected. A TheirStack sample had no description field. Europe was left out on purpose, as it would add another Western view rather than a contrasting one.

## 3.2 Bangladesh job ads (Bdjobs)

1. The downloaded zip held a RAR5 archive with one CSV of 231,112 rows and 38 columns, covering ads published from 15 June 2025 to 15 June 2026.
2. A duplicate check found only about 5,100 unique pairs of job title and company. The same ads were repeated across 45 job category labels, about 5,220 rows each, so the category labels were judged unreliable and dropped.
3. The ads were deduplicated on job title, company and description, leaving 5,109 unique ads (`data/bdjobs/bdjobs_unique_ads.csv`).
4. 74% of ads have a description, but the median description is only 108 characters long and mostly lists the degree required. This made skill extraction from the text unreliable, which is why the search moved to US data.
5. Keyword groups were searched with case-insensitive regular expressions over the job title, description and experience text (`code/bdjobs_summary.py`). AI terms were counted two ways: a strict list (artificial intelligence, machine learning, ChatGPT, generative AI, LLM) and a broad list that also counts the bare word "AI". The broad list also catches some ads where "AI" means Adobe Illustrator, so the strict figure is the safer one.
6. Education, experience and location were summarised from their own fields.
7. In version 1.1, each ad's location field (674 distinct values) was mapped to one of the eight divisions (`code/bdjobs_divisions.py`), using district names and a hand-made list of Dhaka city areas and upazila towns. Ads naming places in more than one division, "anywhere in Bangladesh", places abroad or no place were kept as separate groups; 3 ads could not be mapped. A few place names exist in more than one division, so the mapping is approximate. The result is in `data/bdjobs/bdjobs_ads_by_division.csv`.

The exploratory first pass recorded in the methods log used slightly different patterns and reported 51% of ads asking for a bachelor's degree or higher and AI terms in 0.4% of ads. The script in this repository, which is the version that can be re-run, gives 57.8% and 0.63% (strict). The difference comes from how degree names and AI terms were matched; the paper reports the re-runnable figures.

## 3.3 BLS AI exposure categories and projections

BLS publishes, for 831 detailed occupations, employment in 2025 and projected employment in 2035 (in thousands), the median wage, the education typically needed at entry, and a relative AI exposure category: Low, Moderate, High or Very high. BLS builds these categories from five measures and calls AI "Super Intelligence (SI)" in the table. Employment was summed within each category, and growth was computed as total 2035 employment divided by total 2025 employment, minus one. The median wage per group is a median of occupation medians, not a figure weighted by workers. The table is saved as `data/bls/bls_ai_exposure.csv`.

## 3.4 The Stanford "Canaries" study

The Canaries paper uses private ADP payroll records, so it cannot be re-analysed here. Its findings are cited as published, in the revision of 12 August 2026 (data through June 2026), and are used to set the BLS projections against what has already happened to actual employment.

## 3.5 US federal job ads (USAJOBS)

The full USAJOBS coded dataset has about 3.09 million federal ads from January 2017 to March 2026, with one file per month and features coded by the Loyola JAAT tools. It could not be downloaded into the analysis workspace (the network proxy blocked huggingface.co), so the sample was drawn in Google Colab.

1. **Sampling.** 420 random ads were drawn from each monthly file from January 2020 to December 2025 with pandas (`random_state=1`), giving 30,240 ads, 5,040 per year. Every month has the same weight, so only shares and means are compared between years. Counts in the sample say nothing about hiring volume. For volume, the dataset card reports about 423,000 ads in 2022 against about 167,000 in 2025, and a fall in monthly ads from about 19,000 in February 2025 to about 9,000 in March 2025.
2. **Periods.** Each year from 2020 to 2025 is reported, with 2020-22 as "before ChatGPT" and 2023-25 as "after".
3. **AI measures.** The share of ads with any AI match code; the shares with a positive strict or lenient AI score; mean AI scores; and the share of ads carrying an AI concept, in particular an "AI tech term" or "AI Specific tool". 95% intervals use the normal approximation, and before/after differences are tested with a two-proportion z-test (`data/usajobs/pre_post_tests.csv`).
4. **A coding break.** From January 2024, every ad in the data carries AI match codes (up from about 30% in 2020-23), two skill codes appear in 100% of ads (up from about 37%), and ads carry about 21 skill codes instead of about 17. Because the change happens in a single month, it reflects a change in how the data were coded, not in the ads themselves. AI match fields and the affected skill codes are therefore not compared across January 2024. Tables flag items whose 2023-24 jump is at least 5 points and more than twice their largest yearly swing in 2020-23, and same-coding comparisons are given: 2022 against 2023, and 2024 against 2025.
5. **Skills, concepts and technologies.** The share of ads with each ESCO skill code, each concept item and each O\*NET technology name was computed, counting each item once per ad. The data give no labels for the skill codes; the group names used here are the author's reading of the ESCO hierarchy and are unverified.
6. **Occupations.** The 2-digit SOC code gives the major occupation group. The first seven characters of the title code were joined to the BLS table, which matched 96.4% of ads.
7. **Wages and job conditions.** Annual wages between $10,000 and $500,000 were kept, and the midpoint of the minimum and maximum was used. Wages are nominal. Shares of ads mentioning a professional licence, a union, a driver's licence and other conditions were computed. Two fields (remote work and government contract) are true for almost every ad, so they carry no information.

The script is `code/usajobs_analyse.py`; its outputs are in `data/usajobs/`.

## 3.6 Indeed AI Tracker

The Indeed Hiring Lab repository was downloaded as a snapshot dated 16 December 2026. Its main file gives, for nine countries (Australia, Canada, Germany, France, the UK, Ireland, Italy, the Netherlands and the US), the daily share of Indeed postings that mention AI keywords such as "machine learning", "data science" or "artificial intelligence", as a 7-day trailing average, from January 2019 to November 2026. The 26,019 rows were averaged by country and year and by country and month. India and Bangladesh are not in the file. Version 1.1 highlights Australia in Figure 6; the data and method are unchanged.

## 3.7 Indian job ads (Naukri)

The Naukri dataset's standard loader failed because its files have different columns, so the first raw file was downloaded in Colab, logo columns were dropped, and a random sample was saved (`random_state=1`): 13,691 rows, of which 13,679 have a unique job ID. Most ads were created in November and December 2024. Skill tags were split on commas and counted; title, skills and description were searched for keyword groups; the minimum of the experience range was taken; and the first city in the location field was kept.

The sample is dominated by data and tech roles. The most common titles are business analyst (1,425), data engineer (939), data scientist (564) and data analyst (467), which suggests the set was scraped from searches for data jobs. It is therefore read as "what Indian employers ask of data and tech workers", not as a picture of all Indian hiring.

## 3.8 O\*NET 31.1

O\*NET is the US occupational database built from surveys of workers and experts. Five files were used: Education, Training and Experience; Skills; Software Skills; Occupation Data; and the category files. O\*NET-SOC codes were cut to the 6-digit SOC and joined to the BLS exposure groups. Detailed O\*NET occupations under one SOC code were averaged, and group figures are weighted by 2025 employment.

- **Education:** the share of workers in each occupation who say the job needs a bachelor's degree or higher.
- **Training:** the average category of related work experience (1 = none to 11 = over 10 years) and on-the-job training (1 = none to 9 = over 10 years).
- **Skills:** importance ratings on a 1 to 5 scale.
- **Software:** a keyword search for AI tools (ChatGPT, TensorFlow, PyTorch, Hugging Face, "artificial intelligence software") in the software lists. The raw match also caught false hits such as "Watson Wyatt" and "CoPilot Truck", so the counts are approximate.

## 3.9 Bangladesh Labour Force Survey 2022 and 2024

The Bangladesh Bureau of Statistics (BBS) runs the LFS on a two-stage stratified rotating panel of 1,284 primary sampling units and 30,816 households a quarter (123,264 a year), using the 19th ICLS labour force framework, with working age 15 and over and youth aged 15 to 29. The definitions and classifications were checked and found to be the same in both years.

The 2022 report was available as extracted text and its tables were located by page marker. The 2024 report was available only as image PDFs without a text layer, so each page was rendered as an image and the English text and tables were read by eye, with figures copied exactly as printed. The uploaded 2024 pages cover the executive summary, the introduction and methods, and chapters 3 to 5 up to page 44. Chapters 6 onward (employment, informal employment, unemployment, youth, hours and earnings, underutilisation) were not in the files, so for those topics the only 2024 figures are the ones in the executive summary. After the first draft, screenshots of five chapter 6 tables from the 2024 report were supplied: Table 6.1.1 (employed by age, sex and area), 6.2.1 (occupation), 6.3.1 (broad sector), 6.3.2 (industry) and 6.4.1 (literacy of the employed). Each national value was typed next to the same table in the 2022 report, and every typed value was checked against the screenshot and the 2022 text. These tables print total employment in 2024 as 69.096 million, which confirms the figure first derived from the executive summary (71.71 million in the labour force minus 2.62 million unemployed, 69.09 million). Later, the report's Figures 6.6 and 6.7 (employment trend 2010 to 2024) and chapter 8 Tables 8.1.1 (unemployed by age), 8.2.1 (unemployed by education), 8.3.1 (unemployment rate by age), 8.4.1 (rate by education), 8.4.2 (rate by literacy), 8.5.1 (how unemployed people look for work) and 8.7.1 (unemployed by division) were supplied and checked the same way against the screenshots and the 2022 text. Table 8.3.1 prints the 2024 national unemployment rate as 3.66%, which replaces the 3.65% first derived from the executive summary. Chapter 7, chapters 9 onward, and Tables 6.4.2 (education level of the employed), 6.5.1 and 6.6.1 were still not available. The 128-row comparison table is `data/bd_lfs/lfs_2022_vs_2024.csv`, with the table and page of every figure; the chapter 6 comparisons are in `lfs_occupation_2022_vs_2024.csv`, `lfs_sector_2022_vs_2024.csv`, `lfs_industry_2022_vs_2024.csv`, `lfs_employment_age_literacy_2022_vs_2024.csv`, `lfs_employment_trend_2010_2024.csv`, and the chapter 8 comparisons in `lfs_unemployment_age_2022_vs_2024.csv`, `lfs_unemployment_by_education_2022_vs_2024.csv`, `lfs_unemployment_rate_age_2022_vs_2024.csv`, `lfs_job_search_mode_2024.csv` and `lfs_unemployment_division_2024.csv`, all in the same folder.

## 3.10 Tools and reproducibility

The analysis was done in Python 3 with pandas, and the figures with matplotlib, with help from an AI coding assistant; the two large samples were drawn in Google Colab. `code/make_figures.py` rebuilds every figure from the processed tables in `data/`, and `code/bdjobs_summary.py` rebuilds the Bdjobs tables. From version 1.1, `code/confidence_intervals.py` adds 95% Wilson score intervals to the Bdjobs and Naukri keyword shares (`data/bdjobs/bdjobs_keyword_shares_ci.csv`, `data/naukri/naukri_keyword_shares_ci.csv`, `data/naukri/naukri_top_skills_ci.csv`). The Wilson interval is used because several Bdjobs shares are below 1%, where the normal approximation used for USAJOBS can fall below zero. These intervals cover sampling error only: they treat the Bdjobs ads as a sample of that site's ads and the Naukri rows as a random sample of one raw file, and they say nothing about how well either site represents its country's hiring. Section 3.5 and the README explain how to rebuild the USAJOBS tables from the raw sample.

# 4. Results

## 4.1 RQ1: Where are Americans losing and gaining jobs?

**The most exposed jobs are the largest group and the slowest growing.** Under BLS's categories, 31.3% of US jobs in 2025 (53.2 million) are in Very high exposure occupations and 24.8% (42.1 million) in High exposure occupations (Figure 1). BLS projects that Very high exposure employment will grow by 2.0% from 2025 to 2035, against 2.5% for Low, 6.2% for Moderate and 3.1% for High exposure occupations. Exposed jobs are also better paid: the median of occupation median wages is $78,105 for Very high and $73,985 for High exposure, against $49,120 for Low exposure.

![Figure 1. Share of US jobs and projected growth by BLS AI exposure group](figures/fig01_bls_exposure_share_growth.png)

**Inside the exposed group, the split is between routine office work and analytical work.** The largest projected losses within the Very high group are general office clerks (-156,000), customer service representatives (-142,000), secretaries and administrative assistants (-114,000) and bookkeeping, accounting and auditing clerks (-86,000). Data entry keyers lose the largest share, -25.5%. The largest gains are software developers (+175,000), management analysts (+109,000), computer and information systems managers (+108,000) and data scientists (+95,000, or +34.6%) (Figure 2). Exposure to AI is therefore not one thing: the same category holds jobs that BLS expects AI to replace and jobs it expects AI to make more valuable.

![Figure 2. Largest projected losses and gains in the Very high exposure group](figures/fig02_bls_very_high_losses_gains.png)

**What has happened so far: young workers in exposed jobs.** The Canaries study finds no evidence of economy-wide job loss from AI through June 2026. It does find that employment of workers aged 22 to 25 in AI-exposed occupations is 19% below where it would be had it kept pace with less exposed peers. In levels, their employment fell 11% from November 2022 to June 2026 in the two most exposed fifths of occupations, while it rose 10% in the three least exposed fifths. The decline works through less hiring of young workers rather than more people leaving jobs, is concentrated where AI substitutes for tasks rather than complements workers, and shows up in employment rather than in base pay. The authors describe these as descriptive, not causal, findings.

**Federal job ads did not ask for more AI after ChatGPT.** In the USAJOBS sample, the share of ads naming an AI term or AI tool was 0.65% in 2020, 0.81% in 2021, 1.03% in 2022, 0.97% in 2023, 1.15% in 2024 and 1.05% in 2025 (Figure 3). The rise came before ChatGPT and then stopped. The same-coding check gives the same answer: a positive strict AI score appears in 0.40% of ads in 2022 and 0.32% in 2023. The apparent jump in "any AI match" from about 31% of ads to 100% in 2024 is the coding break described in Section 3.5; among ads that carry AI codes, the mean AI score (v2) is flat at 0.23 to 0.24 in every year. "AI Specific tool" rose from 0.06% of ads in 2024 to 0.32% in 2025, but this is only 16 ads.

![Figure 3. Share of sampled federal ads naming an AI term or AI tool, 2020 to 2025](figures/fig03_usajobs_ai_terms.png)

**The big change in federal ads came in 2025, in the mix of jobs.** Ads for Very high exposure occupations held steady at 44% to 48% of the sample from 2020 to 2024, then fell to 29% in 2025 (Figure 4). Business and financial operations fell from 19.2% to 9.8% of ads, office and administrative support from 8.6% to 5.8%, and computer and mathematical occupations from 6.3% to 4.2%; healthcare practitioners rose from 7.4% to 17.7% and healthcare support from 2.7% to 5.8% (Figure 5). This shift lines up in time with the 2025 federal hiring freeze, which also cut total ad volume, and not with the launch of ChatGPT. The sample cannot say why the mix changed.

![Figure 4. Share of sampled federal ads by BLS AI exposure group of the occupation](figures/fig04_usajobs_exposure_mix.png)

![Figure 5. Occupation groups with the largest change in federal ads, 2024 to 2025](figures/fig05_usajobs_occupation_shift.png)

The 2025 ads also changed in wording. Under the same coding as 2024, mentions of diversity fell from 42% to 16% of ads, inclusion from 32% to 7% and equity from 13% to 3%, while mentions of a 401(k) rose from 10% to 27% and of a pension from 6% to 18%. The median annual pay midpoint, in nominal dollars, was $74,950 in 2022, $80,769 in 2023, $82,764 in 2024 and $79,451 in 2025.

**Private postings tell a different story.** The Indeed AI Tracker, which covers private-sector postings, shows the US share of postings mentioning AI averaging 2.84% in 2022, dipping to 1.86% in 2023 during the tech hiring slowdown, then rising to 2.25% in 2024, 3.31% in 2025 and 6.16% in January to November 2026 (Figure 6). On 30 November 2026 the US share was 8.08%. Every one of the nine countries shows the same dip in 2023 and climb after, and most are at two to three times their 2022 level in 2026; Canada reached 20.1% on 30 November 2026. Australia, highlighted in Figure 6 because it is the setting of planned follow-up work, followed the same path: its share averaged 3.11% in 2022, fell to 2.36% in 2023, then rose to 2.50% in 2024, 4.31% in 2025 and 6.81% in January to November 2026, about 2.2 times its 2022 level. Its yearly average was above the US average in every year from 2019 to 2026, although the US monthly average passed it from September 2026 (7.93% against 7.23% in November). Because the measure is a share, it can rise when other kinds of posting fall, so part of the climb may reflect weak hiring outside AI rather than more AI hiring.

![Figure 6. Share of Indeed postings mentioning AI: the US and Australia against seven other countries](figures/fig06_indeed_ai_share.png)

**Answer to RQ1.** The projections and the early evidence point the same way. Losses fall on routine office, clerical and customer service work and, so far, on young workers entering exposed occupations; gains go to software, data and analytical work. In the public sector, there is no sign yet that employers changed their ads to ask for AI, and the large 2025 change in federal hiring followed policy, not technology.

## 4.2 RQ2: How are people trained, and do jobs expect prior training?

**In the US, AI-exposed jobs are degree jobs that expect experience.** In O\*NET, 46.0% of workers in Very high exposure occupations and 49.6% in High exposure occupations say their job needs a bachelor's degree or higher, against 7.0% in Low and 8.2% in Moderate exposure occupations (Figure 7). BLS's entry requirements point the same way: 41% of Very high and 47% of High exposure jobs need a bachelor's at entry, against about 0% of Low exposure jobs, 56% of which need no formal credential. Exposed jobs also expect more prior experience. The average category for related work experience is 6.02 in Very high exposure occupations (category 6 is 1 to 2 years) against 4.05 in Low exposure occupations. On-the-job training is similar across groups, 3.77 against 3.19 (category 3 is 1 to 3 months). In other words, exposed jobs expect people to arrive trained, through degrees and earlier work, rather than training them on the job.

![Figure 7. Share of workers saying a bachelor's degree or higher is required, by exposure group](figures/fig07_onet_education.png)

**In India and Bangladesh, ads ask for experience too.** The Naukri data and tech ads have a median minimum experience of 3 years, and only 3.6% are open to freshers with no experience. Bdjobs ads have a median minimum of 2 years, and 22.8% ask for none.

**In Bangladesh, fewer people are getting vocational training.** The LFS asks whether people aged 15 and over received vocational training in the last 12 months. The share fell from 1.46% in 2022 to 0.48% in 2024 (0.58 million people in 2024), for men (1.87% to 0.67%) and women (1.06% to 0.29%) and in both rural and urban areas (Figure 8, right). What training people did receive shifted toward computers: computer training rose from 32.78% to 41.68% of courses (among women, from 26.48% to 43.59%), while ready-made garment training fell from 15.71% to 7.82%. Government institutes overtook private ones as the main provider (32.44% to 47.92%, against 44.56% to 39.6%), and very short courses of less than a week rose from 13% to 17.39% of training. The population is slightly better educated than before: adult literacy rose from 77.7% to 78.98%, and the share who completed tertiary education from 7.79% to 8.24%.

![Figure 8. Bangladesh Labour Force Survey 2022 and 2024: participation and training](figures/fig08_bd_lfs_2022_2024.png)

**Answer to RQ2.** In all three countries, employers expect workers to bring training and experience with them. In the US the most AI-exposed jobs are the ones most likely to require a degree and prior experience. In Bangladesh, the formal channel for building job skills outside school, vocational training, reached about a third as many people in 2024 as in 2022, though what training remains has moved toward computer skills.

## 4.3 RQ3: Which skills do employers want, and what do workers have?

**In the US, exposed jobs rely most on language and thinking skills.** Comparing O\*NET skill importance ratings between the Very high and Low exposure groups, the largest gaps are in writing (+1.15 on the 1 to 5 scale), reading comprehension (+1.02), speaking (+0.81), active learning (+0.79) and active listening (+0.78) (Figure 9). This fits with how language-based AI tools work: the skills that matter most in these jobs are the ones such tools can partly perform.

![Figure 9. Skill importance in Low and Very high exposure occupations](figures/fig09_onet_skill_gap.png)

**AI tools are still rare in occupational software lists.** A keyword search of O\*NET's software lists found real AI tools for only about 10 to 15 of 923 occupations (11 of 250 Very high exposure occupations, or 4.4%). The most common "hot technologies" are still Microsoft Excel (859 occupations), Office (817) and Word (784). The occupational record lags the tools.

**Indian data and tech employers ask for Python, machine learning and SQL.** In the Naukri sample, the most common skill tags are Python (18.8% of ads), machine learning (18.7%), SQL (16.7%), data analysis (15.3%), analytical skills (12.1%) and agile (9.1%) (Figure 10). Searching the full text, 33.3% of ads mention AI or machine learning terms (95% interval 32.6% to 34.1%), 4.8% mention generative AI or LLMs (4.5% to 5.2%), 35.5% mention Python, 33.1% SQL and 16.2% communication. Hiring is concentrated in a few cities: Bengaluru alone accounts for 3,554 ads (26%), followed by Chennai, Hyderabad, Pune and Mumbai. Only 9.3% of ads disclose a salary.

![Figure 10. Most common skill tags in Naukri ads](figures/fig10_naukri_skills.png)

**Bangladeshi employers ask mainly for sales.** In the Bdjobs ads, the most common keyword group is sales or targets (12.9% of ads, 95% interval 12.0% to 13.8%); every other group is under 2%: digital marketing, SEO or social media 1.98%, English 1.43%, communication 1.08%, AI terms 0.63% (strict, 95% interval 0.44% to 0.88%) or 0.98% (broad, 0.74% to 1.29%), and Excel, Python, data analysis and SQL each well under 1% (Figure 11). Even the upper ends of these intervals leave AI terms below 1.3% of Bangladeshi ads, against at least 32.6% of the Indian data and tech ads. The short descriptions mean these are lower bounds, but even so, the contrast with India is large. The ads ask for formal credentials more than skills: 57.8% ask for a bachelor's degree or higher, 8.9% for SSC or HSC (secondary school certificates) and 26.0% do not specify.

![Figure 11. Share of Bdjobs ads mentioning each keyword group](figures/fig11_bdjobs_keywords.png)

**What workers have: the supply side is the weakest part of the evidence.** This study measures skills demand much better than skills supply. For Bangladesh, the LFS shows the education and training of the population (Section 4.2) and that participation of tertiary graduates in the labour force fell from 64.5% to 61.08%, and that the unemployment rate of tertiary graduates rose from 12.0% to 13.54% (18.88% to 20.39% for women), against 3.66% overall in 2024 (Section 4.4). For the US, sources on worker skills and AI use were identified but not analysed: the OECD Survey of Adult Skills (PIAAC) 2023 and the Pew Research Center finding that 21% of US workers did some of their work with AI in September 2025. A direct comparison of what employers ask for against what candidates have is left for the survey planned as part two (Section 7).

**Answer to RQ3.** Employers in AI-exposed US jobs need strong reading, writing and speaking skills, the same skills AI tools are good at. Indian tech employers ask for programming and machine learning. Bangladeshi employers, on the evidence of job ads, mostly ask for sales ability and degrees, and almost never for AI or data skills. In Bangladesh, the fact that graduates have the highest unemployment rate suggests that degrees and the jobs on offer do not match well. Graduate unemployment rose between 2022 and 2024 while the share of jobs in skilled occupations shrank (Section 4.4), but the data here cannot show which skills are missing.

## 4.4 RQ4: The three-country comparison

Table 2 sets the main measures side by side. The sources differ in coverage and method, so the comparison is between orders of magnitude and patterns, not exact values.

**Table 2. United States, India and Bangladesh compared**

| Measure | United States | India | Bangladesh |
|---|---|---|---|
| Main data | BLS projections; USAJOBS federal ads 2020-25; Indeed tracker; O\*NET | Naukri ads, late 2024 (mostly data and tech roles) | Bdjobs ads 2025-26; LFS 2022 and 2024 |
| Ads mentioning AI | 1.05% of federal ads (AI term or tool, 2025); 6.16% of Indeed postings (2026 average) | 33.3% AI or ML terms (95% interval 32.6-34.1%); 4.8% generative AI (data and tech ads) | 0.63% strict (0.44-0.88%), 0.98% broad (0.74-1.29%) |
| Top skills asked for | Writing, reading, speaking (largest gaps in exposed jobs) | Python 18.8%, machine learning 18.7%, SQL 16.7% | Sales or targets 12.9%; all others under 2% |
| Degree expected | 46-50% of workers in High and Very high exposure jobs say a bachelor's or more is needed | Not measured | 57.8% of ads ask for a bachelor's or higher |
| Experience asked for | Related experience about 1 to 2 years in Very high exposure jobs | Median 3 years; 3.6% open to freshers | Median 2 years; 22.8% none |
| Training | Not measured here | Not measured here | Vocational training in the last 12 months fell from 1.46% to 0.48% of people 15+ |
| Graduate unemployment | Not measured here | Not measured here | 12.0% (2022) to 13.54% (2024); women graduates 18.88% to 20.39%; national rate 3.53% to 3.66% |
| How job seekers search | Not measured here | Not measured here | 35.8% rely on relatives and friends; 2.0% use online CVs or networking sites (2024) |
| Where hiring is | Not measured here | Bengaluru 26% of ads | Dhaka 22.2% of ads; "anywhere in Bangladesh" 14.9%; Dhaka division 80.3% of ads naming one division, against 26.2% of the unemployed |
| Labour market change | Exposed group projected +2.0% to 2035; young exposed workers' employment -11% since Nov 2022 | Not measured here | Labour force 73.05m to 71.71m; employment 70.47m to 69.09m; women's participation 42.8% to 38.4% |
| Skilled jobs (managers, professionals, technicians) | Not measured here | Not measured here | 9.9% (2022) to 8.4% (2024) of employment; information and communication 0.36% to 0.37% |

Three patterns stand out.

**First, AI demand follows the structure of each economy.** The US is where AI is changing occupations and where data exist to measure it. India's tech sector, which serves global clients, asks for AI and machine learning skills at rates far above the US average, although the Naukri sample's tilt toward data roles inflates the figure; Indeed's own reporting put India's share of postings mentioning AI at 11.7% in September 2025. Bangladesh's formal job market, as seen through Bdjobs, barely mentions AI. Its exposure to AI is more likely to come indirectly, through outsourcing, freelancing and export industries, than through local job ads.

**Second, the threatened jobs differ.** In the US, the most exposed jobs are clerical, customer service and office support roles that employ millions. In Bangladesh, clerical support workers were only 1.2% of employment in 2022 and 0.99% in 2024; 45.4% of workers were in agriculture in 2022 (44.68% in 2024) and 84.9% were in informal employment in 2022. The kinds of work that BLS expects AI to cut make up a small part of Bangladeshi employment, though they may matter more for educated urban job seekers, who already face the highest unemployment.

**Third, Bangladesh's labour market moved for reasons that have nothing to do with AI.** Between 2022 and 2024 the labour force shrank by 1.34 million, entirely among women (25.78 million to 23.69 million; men rose from 47.27 million to 48.02 million), and the 2024 report's own chart places the drop between 2023 and 2024. Women's participation fell from 42.8% to 38.4%, and among rural women from 51.0% to 45.34% (Figure 8). The share of youth not in employment, education or training fell from 22% to 20.3%. Underemployment shifted: fewer people worked under 40 hours (2.83 million to 1.97 million) and more were in the potential labour force (1.35 million to 1.70 million). Average monthly wage income for paid employees rose from Tk 13,669 to Tk 15,554 in nominal terms (+13.8%), which may be a fall in real terms given high inflation over the period. The 2024 fieldwork included the July to August 2024 uprising and change of government and later floods. None of these changes can be linked to AI.

**Fewer people in work, and fewer in skilled jobs.** Employment fell from 70.47 million in 2022 to 69.09 million in 2024, a drop of 1.38 million. Women account for all of it and more: employed women fell by 1.99 million (24.86 million to 22.87 million), mostly in agriculture (-1.18 million) and services (-0.68 million), while employed men rose by 0.61 million (45.61 million to 46.22 million). Industry held steady at about 12.0 million workers. Young workers lost ground too: employed people aged 15 to 29 fell from 24.68 million to 22.83 million.

The mix of occupations moved away from skilled work (Figure 12). Managers, professionals and technicians together fell from 9.9% of employment to 8.39%. Most of the fall was among technicians and associate professionals, from 3.8% to 2.61%, which at 2024 employment levels is roughly 0.9 million fewer jobs (an approximate figure, because the 2022 share is printed to one decimal). Professionals fell from 4.8% to 4.47%, and clerical support workers from 1.2% to 0.99%. The shares that grew were service and sales workers (13.7% to 14.66%), plant and machine operators (7.6% to 8.71%) and craft trades (14.2% to 14.72%). By industry, information and communication stayed tiny at 0.36% of employment in 2022 and 0.37% in 2024, and professional, scientific and technical activities fell from 0.64% to 0.42%; transport and storage rose from 8.15% to 9.49% and manufacturing from 11.26% to 11.75%. The share of employed people who are literate rose slightly, from 80.0% to 81.14%.

So the digital and professional work that AI is most likely to reshape is a very small and, if anything, shrinking part of Bangladeshi employment, while growth came in transport, machine operation and sales. For educated young Bangladeshis, the risk in the latest data is less that AI takes their jobs and more that the skilled jobs they trained for are not growing.

![Figure 12. Bangladesh employment share by occupation, 2022 and 2024](figures/fig12_bd_lfs_occupations.png)

**The longer trend.** The 2024 report's trend charts (its Figures 6.6 and 6.7) show employment rising from 54.1 million in 2010 to 60.8 million in 2016-17, then to 70.47 million in 2022, peaking at 70.98 million in 2023 and falling to 69.10 million in 2024 (Figure 13). Women's employment rose from 16.2 million in 2010 to 24.86 million in 2022, then fell to 24.51 million in 2023 and 22.87 million in 2024; men's employment was 46.23 million in 2024, close to its 2023 level of 46.47 million. So the fall in employment is recent, falls between 2023 and 2024, and is driven by women. The jump of almost 10 million between 2016-17 and 2022 is likely, in large part, a break in the survey rather than real growth: LFS 2022 was the first round drawn from the 2022 Population and Housing Census frame and uses census-based population figures, and its working-age population is 119.37 million against 109.1 million in 2016-17. Levels before 2022 should not be compared directly with levels from 2022 on, and this paper's 2022 to 2024 comparisons stay within the new design.

![Figure 13. Bangladesh employment, 2010 to 2024, total, by sex and by sector](figures/fig13_bd_lfs_employment_trend.png)

**Unemployment by age.** The 2024 report's Table 8.1.1 puts the number of unemployed people at 2.624 million in 2024, against 2.582 million in 2022. Unemployed women fell from 0.926 million to 0.824 million, and unemployed men rose from 1.656 million to 1.800 million. The 2022 table uses 10-year age bands and the 2024 table 5-year bands, so only the total and the 15 to 24 group can be compared. Unemployed people aged 15 to 24 fell from 1.689 million to 1.314 million (men 1.117 million to 0.975 million, women 0.572 million to 0.339 million). In 2024, people aged 15 to 29 made up 2.003 million, or 76%, of all unemployed people. A fall in youth unemployment would usually be good news, but here it comes alongside falling youth participation (61.2% to 58.74%) and fewer employed young people (24.68 million to 22.83 million). Our interpretation, which these tables cannot test, is that many young people, especially young women, left the labour force altogether rather than finding work: someone who stops looking for a job is no longer counted as unemployed.

**Graduate unemployment is the sharpest finding for Bangladesh.** The more education a Bangladeshi has, the more likely they are to be unemployed, and the gap widened between 2022 and 2024 (Figure 14). The unemployment rate of people with tertiary education rose from 12.0% to 13.54%, the highest of any education level; for those with no education it was 1.25% in 2024, and for those with primary education 1.96%. Among women graduates it rose from 18.88% to 20.39%, so about one in five women graduates in the labour force was unemployed, and among men graduates from 9.49% to 11.31%. The number of unemployed graduates rose from 0.799 million to 0.885 million, and their share of all unemployed people from 30.9% to 33.7%. Higher secondary leavers are the one group whose rate fell, from 8.78% to 7.13% (women 9.02% to 5.37%). The same pattern holds for literacy: in 2024, 4.17% of literate people in the labour force were unemployed, against 1.39% of those who cannot read.

The age data point the same way. The unemployment rate of people aged 15 to 24 fell from 10.97% to 9.65%, but the rate for those aged 25 to 34, the age at which most graduates enter work, rose from 2.88% to 4.76% (men 3.26% to 5.13%, women 2.47% to 4.28%).

**How job seekers look for work.** In 2024, 35.8% of unemployed people looked for work mainly through relatives, friends and others (40.3% of women), and 25.8% by placing or answering job advertisements. Only 2.0% posted or updated a CV on a professional or social networking site, and 0.6% registered with a state employment centre. Online job boards such as Bdjobs, the source of this study's Bangladeshi ads, therefore reach only part of the people looking for work, which is a further reason not to read those ads as the whole Bangladeshi labour market. Unemployment is also spread across the country rather than concentrated in the capital: Table 8.7.1 puts 687,000 of the 2.624 million unemployed in Dhaka division and 584,000 in Chattogram, with the rest across the other six divisions (Rajshahi 357,000, Khulna 331,000, Sylhet 216,000, Rangpur 206,000, Barishal 139,000 and Mymensingh 104,000). In Rajshahi, unemployed women (181,000) outnumber unemployed men (176,000), the only division where they do.

**Where the ads are, against where job seekers are.** Mapping each Bdjobs ad's location to a division (Section 3.2) shows how far the online job market sits from the people looking for work (Figure 15). Of the 4,114 ads that name places in only one division, 80.3% are in Dhaka division, which holds 26.2% of unemployed people. Chattogram division has 10.8% of these ads and 22.3% of the unemployed. The other six divisions together hold 51.6% of unemployed people but only 8.9% of the ads: Rajshahi has 13.6% of the unemployed and 2.5% of the ads, and Khulna 12.6% and 1.6%. A further 730 ads (14.3% of all ads) say "anywhere in Bangladesh". The two sources cover different periods (2024 for the survey, mid-2025 to mid-2026 for the ads), and an ad's location may be a head office rather than the workplace, so the gap is approximate. Its size fits the finding above that online job boards reach a small, mostly urban part of the labour market.

![Figure 15. Bangladesh: share of Bdjobs ads and share of unemployed people, by division](figures/fig15_bd_ads_vs_unemployed_by_division.png)

Taken together, these figures fit the picture of a labour market that produces more graduates than it creates skilled jobs: graduates' unemployment rose while the share of managers, professionals and technicians in employment fell from 9.9% to 8.4%. That is our reading of two separate sets of tables, not a tested link, and nothing here connects it to AI.

![Figure 14. Bangladesh unemployment rate by education, 2022 and 2024](figures/fig14_bd_lfs_unemployment_education.png)

**Answer to RQ4.** The Western debate about AI replacing office workers fits the US and partly fits India's tech sector. It fits Bangladesh poorly. There, the more urgent labour market problems in the latest data are women leaving the labour force and employment, falling access to vocational training, a shrinking share of skilled jobs and high and rising unemployment among graduates. About one in five women graduates in the labour force is unemployed. AI matters for Bangladesh mainly through what it does to the export and digital work its educated young people compete for, which local job ads do not capture.

# 5. Discussion

The study supports three broader points.

**Exposure is not the same as loss.** BLS's Very high category contains both the jobs projected to shrink fastest and some of the jobs projected to grow fastest. What seems to decide the outcome is whether AI substitutes for the core task (entering data, answering routine queries) or complements it (writing software, analysing data). The Canaries finding that declines are concentrated where AI substitutes for tasks points the same way.

**Entry is the pressure point.** Exposed jobs require degrees and prior experience, Indian tech ads are rarely open to freshers, and in the US the early job losses fall on workers aged 22 to 25. If firms use AI to do the work that junior staff used to learn on, the route from education into skilled work narrows. This makes the question of training (RQ2) more important than the question of total job numbers.

**Job ads are a weak lens in low-income settings.** In the US, job ads and occupational data are rich enough to track AI demand year by year. In Bangladesh, online ads cover a small, mostly urban and formal part of the labour market, descriptions are too short to read skills from, and the national survey is published as image PDFs. Studying AI and work outside the West needs different instruments, such as worker surveys, rather than tools carried over from US research.

# 6. Limitations

- **All results are descriptive.** No analysis here identifies a causal effect of AI on any outcome.
- **BLS exposure categories are relative ranks set by BLS, and the employment figures are projections, not outcomes.** The group wage is a median of occupation medians.
- **USAJOBS covers federal jobs only.** The sample has 420 ads a month, so a 1% share has an interval of about plus or minus 0.3 points per year. Months are weighted equally although real volumes differ. The automatic coding changed in January 2024. Skill labels are unverified, and the AI concept words themselves are not in the sample, only their type. Wages are nominal. The sample was drawn in Colab, outside the analysis workspace.
- **Indeed's measure is keyword-based and a share of postings**, so it can rise when non-AI postings fall. It counts postings, not hires.
- **The Naukri sample is a single two-to-three-week snapshot dominated by data and tech roles**, from one raw file of a larger dataset, under a non-commercial licence.
- **The Bdjobs data come from one job site**, with short descriptions, duplicated rows in the published file and no Bangla text matching. Keyword matching misses synonyms and can catch false hits.
- **O\*NET ratings come from surveys at different dates**, importance is not the same as demand, and the software lists lag new tools.
- **The Bangladesh LFS comparison is incomplete.** Employment by age, occupation, sector, industry and literacy could be compared from five chapter 6 tables supplied as screenshots, and unemployment by age and education from chapter 8 tables also supplied as screenshots, but employment by education level, informal employment and earnings by occupation could not, because those 2024 tables were not available. The 2024 figures were read by eye from page images and screenshots, so a transcription error is possible; all chapter 6 values were checked a second time against the screenshots. The 2022 occupation shares are printed to one decimal and the 2024 shares to two, so changes of a few tenths of a point are within rounding. Some industry changes are too large to be real: arts, entertainment and recreation fell from 2.28% to 0.09% of employment while other service activities rose from 1.21% to 4.72%, which suggests a change in how activities were coded between these two sections, so small industries should be compared with care. In the 2022 age table, employed women aged 30 to 34 number 4.71 million, about twice the 2.27 million aged 35 to 39, while in 2024 the two groups are about equal (2.51 and 2.55 million). One of the two tables may contain an error, so the paper does not use the age detail for women. The 2010 to 2024 trend comes from the 2024 report's charts, read from a screenshot; the sector chart's legend was cut off, so the series were identified by matching the 2022 and 2024 values to Table 6.3.1. The series has a break in 2022, when the survey moved to the 2022 census frame. The 2024 report has small internal inconsistencies (for example, male participation printed as 79.97 in one table and 79.96 in another, and the female unemployment rate as 3.48 in Tables 8.3.1 and 8.4.1 but 3.47 in Table 8.4.2). A larger mismatch affects unemployment by division: the report's Figure 8.6 gives a different number for every division from Table 8.7.1 on the same page (for example, Barishal 157,000 against 139,000 and Sylhet 114,000 against 216,000), and its values add up to 2.461 million rather than the 2.624 million total. The paper uses the table, whose rows add up to its totals, but the mismatch is a reminder that the published report has not been fully checked for consistency; both values are kept in the data file. Both reports give the training reference period as the previous calendar year, which may be carried-over wording.
- **Skills supply is under-measured**, especially for the US and India.
- **Comparisons across countries use different sources and methods** and should be read as patterns, not precise differences.

# 7. Conclusion and future work

AI is reshaping the US labour market unevenly. Projections and early evidence agree that routine office and customer service work is losing ground and that young workers entering exposed occupations are the first affected, while software, data and analytical work grows. Public-sector employers have not yet changed what they ask for, and the biggest recent change in federal hiring came from policy. The skills that matter most in exposed jobs are language and reasoning skills, and those jobs expect workers to arrive with degrees and experience. India's tech sector already asks for AI and machine learning skills at high rates. Bangladesh's job ads almost never mention AI, and its latest labour survey shows women leaving the labour force and vocational training reaching far fewer people.

Four extensions are planned or possible:

1. **A survey of workers and job seekers in Bangladesh (part two).** A survey distributed through Facebook is planned to measure the supply side directly: what skills and training people have, whether they use AI tools, and what they believe employers want. This would allow the demand-against-supply comparison that RQ3 could only partly answer.
2. **Completing the Bangladesh LFS comparison** once the remaining 2024 chapters (7 and 9 onward) are available, and adding the quarterly reports to check the fall in women's participation and training.
3. **Completing the chapter 6 comparison** with Table 6.4.2 (education level of the employed), so that graduate employment can be tracked.
4. **Adding private-sector US job ads with full text** (such as the LinkedIn datasets identified in Section 3.1) and Indian national survey data (PLFS microdata) to test whether the federal and Naukri patterns hold more widely.

# References

Full details and links for every source checked are in `references.md`. Sources cited in this paper:

1. Bangladesh Bureau of Statistics. *Labour Force Survey 2022*. Dhaka: BBS, October 2023.
2. Bangladesh Bureau of Statistics. *Labour Force Survey 2024*. Dhaka: BBS.
3. Brynjolfsson, E., Chandar, B. and Chen, R. "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence." Stanford Digital Economy Lab working paper, revised 12 August 2026. https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf
4. Career Bridge. Bdjobs job postings dataset. Mendeley Data, CC BY 4.0. https://data.mendeley.com/datasets/2ff8wp7jm6/1
5. Indeed Hiring Lab. AI Tracker. GitHub, CC BY 4.0, snapshot of 16 December 2026. https://github.com/hiring-lab/ai-tracker
6. Indeed Hiring Lab. "September 2025 India labour market update: continued growth in AI." October 2025.
7. loyoladatamining (Loyola University Chicago). USAJOBS coded dataset, features coded with the JAAT tools. Hugging Face, MIT licence. https://huggingface.co/datasets/loyoladatamining/usajobs_coded
8. muhammetakkurt. Naukri jobs dataset. Hugging Face, CC BY-NC 4.0. https://huggingface.co/datasets/muhammetakkurt/naukri-jobs-dataset
9. National Center for O\*NET Development. O\*NET 31.1 Database. CC BY 4.0. https://onetcenter.org/database.html
10. OECD. Survey of Adult Skills (PIAAC) 2023. https://www.oecd.org/en/about/programmes/piaac/piaac-data.html
11. Pew Research Center. "About 1 in 5 US workers now use AI in their job, up since last year." 6 October 2025.
12. US Bureau of Labor Statistics. AI exposure categories and Employment Projections 2025-35. https://www.bls.gov/emp/publications/ai-exposure-categories.htm
