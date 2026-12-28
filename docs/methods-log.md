# Methods log: AI, jobs and the skills gap

> Working log, written as the study was done. Paths such as `data/raw/...` refer to raw files that are not included in this repository (see the main README for how to get them).

## Dataset 1: Career Bridge (Bdjobs job ads), Mendeley Data, CC BY 4.0
Source page: https://data.mendeley.com/datasets/2ff8wp7jm6/1 (downloaded by Saad, 2026-12-28)

1. Unpacked: zip -> Cleaned_BDJobs.rar (RAR5) -> Cleaned_BDJobs.csv (235 MB, 231,112 rows, 38 columns). Ads published 15 Jun 2025 to 15 Jun 2026.
2. Checked for duplicates: only 5,101 unique title+company pairs. The same ads are repeated across 45 job_category labels (~5,220 rows each), so the category labels were judged unreliable and dropped.
3. Deduplicated on job title + company + description -> 5,109 unique ads (data/bdjobs_unique_ads.csv).
4. 3,781 ads (74%) have a description. Description length is short (median ~108 characters) and mostly lists required degrees, so skill extraction from text was not reliable.
5. Keyword search (regular expressions, case-insensitive) over title + description + experience text for 19 skill groups. Highest hit: sales/targets 13%; all others under 2%; AI/ChatGPT/machine learning 0.4%.
6. Education field: ~51% ask for a bachelor's degree or higher, ~9% ask for SSC/HSC, 26% not specified.
7. Experience: median minimum 2 years; 23% ask for none.
8. Location: Dhaka 22%, "Anywhere in Bangladesh" 14%, Chattogram 4% (location field not standardised; Dhaka areas like Banani and Gulshan listed separately).

Limits: one job site; short truncated descriptions; duplicated rows in the published file; keyword matching misses synonyms and Bangla text.
Tools: Python 3, pandas.

## Search 2: US job ads with full descriptions (2026-12-28)
The Bdjobs ads were too short to show skills, so the search moved to free US job-ad datasets from 2023 or later with full text.
1. Searched Kaggle, Hugging Face, the USAJOBS developer site and academic data pages.
2. Opened each dataset page and recorded rows, dates, fields, licence, size, account needed. Figures are as stated on the dataset cards; files not downloaded (the analysis environment cannot reach Hugging Face or Kaggle).
3. Shortlist:
   - USAJOBS coded (Loyola): ~3.09M federal ads, Jan 2017-Mar 2026, O*NET codes, ESCO skills, AI scores, wages; MIT; ~809 MB; no account. https://huggingface.co/datasets/loyoladatamining/usajobs_coded
   - USAJOBS full text (Loyola): 3.05M ads, same dates, full text; MIT; 32.2 GB; no account. https://huggingface.co/datasets/loyoladatamining/usajobs
   - LinkedIn Job Postings 2023-2024 (Koneru and Zou, Kaggle): 124,000+ ads with descriptions and salary; licence not confirmed; free Kaggle account. https://www.kaggle.com/datasets/arshkon/linkedin-job-postings
   - LinkedIn job postings (Hugging Face, xanderios): 33,246 ads, about Jun-Nov 2023, description and skills; MIT; 135 MB; source not named. https://huggingface.co/datasets/xanderios/linkedin-job-postings
   - NLx Research Hub: 155M+ ads 2015-2025, by request only. https://www.naswa.org/national-labor-exchange/nlx-research-hub
4. Dropped: TheirStack sample (no description field); Indeed 2026 sample on Hugging Face (~1,000 ads, unclear licence).
5. Chosen first: USAJOBS coded, because it is free, needs no account, spans the ChatGPT launch, and already has skills and AI scores per ad.
Limits: federal jobs only; LinkedIn sets are scraped with unknown coverage.

## Search 3: Indian job ads (2026-12-28)
India added as a middle case between the US and Bangladesh (neighbour; IT and outsourcing jobs exposed to AI). Europe left out as another Western view.
1. Searched Hugging Face, Kaggle, Mendeley Data, Indeed Hiring Lab and India's microdata portal (microdata.gov.in).
2. Opened each page and recorded rows, dates, fields, licence, access. Figures as stated on the pages; files not downloaded.
3. Shortlist:
   - Naukri jobs dataset (Hugging Face, muhammetakkurt): 100K-1M Naukri ads, about 9-23 Dec 2024, full description + skills tags + AmbitionBox company scores; CC BY-NC 4.0; no account; files differ slightly in columns. https://huggingface.co/datasets/muhammetakkurt/naukri-jobs-dataset
   - Indeed AI tracker: India share of postings mentioning AI, daily; 11.7% in Sep 2025. https://github.com/hiring-lab/ai-tracker
   - PLFS monthly microdata, Apr-Dec 2025 (MoSPI): employment and unemployment; portal login. https://microdata.gov.in/nada/index.php/catalog/291/study-description
4. Dropped: India Tech Career Intelligence (Mendeley h2rmbfr68t and a Hugging Face copy): descriptions repeat one template sentence per title and records contradict themselves, so treated as likely generated. Naukri sample on Hugging Face: 20 rows.
5. Reports for context: Naukri JobSpeak June 2026; NITI Aayog Roadmap for Job Creation in the AI Economy (Oct 2025); Nasscom AI-native index (Jul 2026, via Business Standard); Indeed India update (Oct 2025).
6. Chosen first: Naukri dataset (full text and skills tags), with the Indeed tracker for the trend.
Limits: two-week snapshot from one site; non-commercial licence; Indeed's India data leans toward tech.

## Dataset 2: BLS AI ("SI") exposure categories and 2025-35 projections
Source page: https://www.bls.gov/emp/publications/ai-exposure-categories.htm (file ai-exposure-categories.xlsx, uploaded by Saad as text, 2026-12-28). BLS calls AI "Super Intelligence (SI)" in this table.

1. Read the "SI Exposure Categories" sheet: 831 detailed occupations, each with 2025 and 2035 employment (thousands), median wage, entry education and a relative exposure category (Low / Moderate / High / Very high). Saved as data/bls_ai_exposure.csv.
2. Summed employment and took the median wage within each category; growth = 2035 total / 2025 total - 1.

| Exposure | Occupations | Jobs 2025 (m) | Share of jobs | Growth 2025-35 | Median wage |
|---|---|---|---|---|---|
| Low | 213 | 30.3 | 17.8% | 2.5% | $49,120 |
| Moderate | 206 | 44.7 | 26.2% | 6.2% | $52,760 |
| High | 206 | 42.1 | 24.8% | 3.1% | $73,985 |
| Very high | 206 | 53.2 | 31.3% | 2.0% | $78,105 |

3. Within "Very high": biggest projected losses are office clerks (-156k), customer service reps (-142k), secretaries and admin assistants (-114k), bookkeeping clerks (-86k), data entry keyers (-25.5%). Biggest gains: software developers (+175k), management analysts (+109k), computer and IS managers (+108k), data scientists (+95k, +34.6%).
4. Education: 47% of High and 41% of Very high exposure jobs need a bachelor's at entry, vs about 0% of Low exposure jobs (56% of which need no formal credential).

Limits: median wage is a median of occupation medians, not worker-weighted; categories are relative ranks set by BLS, not measured job losses; projections, not outcomes.

## Source 3: Canaries in the Coal Mine (Brynjolfsson, Chandar, Chen, Stanford, August 2026)
Paper PDF uploaded by Saad 2026-12-28 (text version). Cited findings, not our analysis; underlying ADP payroll data is private.
- No evidence of economy-wide job displacement (data through June 2026).
- Workers aged 22-25 in AI-exposed occupations: employment 19% below where it would be had it kept pace with less-exposed peers; in levels, -11% (Nov 2022 to Jun 2026) in the two most exposed quintiles vs +10% in the three least exposed.
- Works through reduced hiring of young workers, not more separations.
- Declines concentrated where AI substitutes for tasks; flat or rising where it complements workers.
- Adjustment through employment, not base pay. Authors call these descriptive, not causal.

## Dataset 4: USAJOBS coded (2020-2025 sample)
Source: https://huggingface.co/datasets/loyoladatamining/usajobs_coded (Loyola, MIT licence; features coded by the JAAT tools; card read 2026-12-28). Full set ~3.09M US federal ads, Jan 2017-Mar 2026, one Parquet file per month. The analysis environment could not download it (proxy 403 on huggingface.co; the Hugging Face connector reads text files only), so Saad sampled it in Google Colab.

1. Sampling (Colab, by Saad): 420 random ads per monthly split, 2020_01 to 2025_12, pandas sample with random_state=1 -> 30,240 ads (5,040 per year), 32 columns (30 dataset columns + year, month). Saved as data/raw/usajobs_2020_2025_sample.csv (40 MB). Every month has the same weight, so only shares and means are compared; counts say nothing about volume.
2. Volume (from the dataset card, not the sample): about 423k ads in 2022 against about 167k in 2025; monthly ads fall from ~19k in Feb 2025 to ~9k in Mar 2025.
3. Periods: each year 2020-2025; pre-ChatGPT = 2020-22, post = 2023-25.
4. AI measures: share of ads with any AIMatch code (ai_matches > 0; missing = none); shares with ai_strict_score > 0 and ai_lenient_score > 0; mean of ai_score, ai_score_v2, ai_strict_score, ai_lenient_score over all ads (missing = 0) and over ads with AI codes; share of ads with an "AI::" concept, and with "AI tech term" or "AI Specific tool". 95% intervals = normal approximation. Pre/post differences tested with a two-proportion z-test (data/usajobs/pre_post_tests.csv).
5. Coding break found: from January 2024 every ad has AI codes (about 30% in 2020-23 to 100%), skills T3.4 and T6.3 appear in 100% of ads (about 37% before), S8.5 falls from about 80% to about 35%, and ads carry ~21 skill codes instead of ~17. The change happens in one month, so it is a change in how the data was coded, not in the ads. AIMatch fields and these skill codes cannot be compared across Jan 2024. Tables mark items whose 2023-2024 jump is 5+ points and more than twice their largest 2020-23 yearly swing (coding_break_flag), and give same-coding comparisons: 2022 vs 2023 and 2024 vs 2025.
6. Skills: share of ads with each ESCO skill code (codes like S4.8, T4.4, counted once per ad). The data gives no labels; the top-level group names in the tables (S1 communication, collaboration and creativity ... T6 life skills) are my reading of ESCO's hierarchy, unverified. Second-level labels left out. Rising/falling lists use codes with 2%+ share in 2022 or 2025 (data/usajobs/rising_falling_summary.csv).
7. Concepts: each "category::subcategory::value" item counted once per ad; table keeps items with 1%+ share in either period. Technologies = the "technology" category (O*NET technology names). AI-related list = the four AI concept types plus ten software types (data mining, expert systems, voice recognition, BI, analytical/scientific, object-oriented and development environments, DBMS, cloud data, search). The AI concept values (the actual words) are not in the sample, only their type; no Python/ML/ChatGPT words appear in the concepts at all.
8. Occupations: 2-digit SOC from title_code, with 2018 SOC major group names. BLS join: first 7 characters of title_code to code in data/bls_ai_exposure.csv; 96.4% matched (biggest non-matches 13-1023, 29-2012, 13-1021, 25-9042, military 55-xxxx), shown as "No BLS match".
9. Wages: wage_freq = annually only, commas removed, kept 10k-500k; midpoint of min and max (min if max missing). Nominal dollars, not adjusted for inflation; 67-80% of sampled ads per year have an annual wage.
10. Job conditions: shares of wfh, proflicenses, yesunion, driverslicense, CitizenshipReq, WorkAuthReq, GovContract. wfh (~100%) and GovContract (100%) are true for almost every ad, so they carry no information.
Outputs (data/usajobs/): ai_scores_by_year, ai_monthly, pre_post_tests, ai_by_soc_group, ai_by_bls_exposure, skills_share_by_year, concepts_share_by_year, technology_share_by_year, ai_related_concepts_by_year, rising_falling_summary, soc_major_group_mix, bls_exposure_mix, wages_by_year, job_conditions_by_year. Script: usajobs_analyse.py.

Findings:
- No sign that federal ads asked for more AI after ChatGPT. Ads mentioning an AI tech term or AI tool: 0.65% (2020), 1.03% (2022), 0.97% (2023), 1.15% (2024), 1.05% (2025), so the rise came before ChatGPT and then stopped. Same-coding check 2022 vs 2023: strict AI score > 0 in 0.40% vs 0.32% of ads. "AI Specific tool" rose from 0.06% (2024) to 0.32% (2025), but that is 16 ads.
- The apparent jump in "any AI match" (31% to 100%) and mean AI scores in 2024 is the coding break, not a real change. Among ads that do have AI codes, mean ai_score_v2 is flat at 0.23-0.24 every year.
- The big change is in 2025 and in the job mix: ads for Very high BLS-exposure occupations fall from 48% (2024) to 29% (2025), after staying at 44-48% in 2020-24. Business and financial operations drop from 19% to 10% of ads, office/admin from 8.6% to 5.8%, computer and mathematical from 6.3% to 4.2%; healthcare practitioners rise from 7.4% to 17.7% and protective service from 5.0% to 6.6%. This lines up in time with the 2025 federal hiring freeze, not with ChatGPT; the sample cannot say why.
- 2025 (same coding as 2024): DEI words fall sharply (diversity 42% to 16% of ads, inclusion 32% to 7%, equity 13% to 3%); mentions of 401K, pension, PTO and sick leave rise two- to threefold (401K 10% to 27%).
- Median annual pay midpoint (nominal): $74,950 (2022), $80,769 (2023), $82,764 (2024), $79,451 (2025). Professional licence asked for: 77% (2022) to 83% (2025); union mention 23% to 26%; driver's licence jumps from ~20% to ~47% from March 2025 (cause unknown, possibly coding or new ad templates).

Limits: federal jobs only (no private sector); 420 ads a month, so a 1% share has an interval of about +/-0.3 points per year; equal weight per month although real volumes differ; JAAT codes are automatic and changed in Jan 2024; skill labels unverified; AI concept words not available; nominal wages; the sample was drawn outside the analysis environment (Colab), so the draw itself could not be re-run here.

## Dataset 5: Indeed AI Tracker (Hiring Lab)

- **Source:** github.com/hiring-lab/ai-tracker, downloaded as a ZIP by Saad on 2026-12-28 (repo snapshot 2026-12-16). Licence CC BY 4.0; cite Indeed Hiring Lab.
- **What it measures:** daily share (%) of Indeed job postings in a country that mention AI keywords such as "machine learning", "data science" or "artificial intelligence", as a 7-day trailing average. Covers 2019-01-01 to 2026-11-30.
- **Countries:** AU, CA, DE, FR, GB, IE, IT, NL, US. India and Bangladesh are not in this file. The README also names GenAI_posting.csv, but it was not in the ZIP.
- **Steps:** unpacked the ZIP; read AI_posting.csv (26,019 rows); averaged by country and calendar year, and by country and month. Saved data/indeed/indeed_ai_share_by_country_year.csv and data/indeed/indeed_ai_share_monthly.csv.
- **US result:** yearly average share 1.74% (2019), 1.74% (2020), 2.37% (2021), 2.84% (2022), 1.86% (2023), 2.25% (2024), 3.31% (2025), 6.16% (2026 to November). November 2022, when ChatGPT launched: 2.27%. 30 November 2026: 8.08%.
- **Pattern:** in every country the share dipped in 2023 (the tech hiring slowdown), then climbed. In 2026, US and most others are 2 to 3 times their 2022 level; Canada reached 20.1% on 30 Nov 2026.
- **Limits:** keyword based, so an ad that mentions AI once counts; the share depends on how many non-AI ads are posted (a hiring slump in other jobs raises it); Indeed postings only, not hires.

## Dataset 6: Naukri jobs (India)

- **Source:** huggingface.co/datasets/muhammetakkurt/naukri-jobs-dataset (CC BY-NC 4.0). The `datasets` loader failed because the files have different columns, so Saad downloaded the first raw data file in Colab with `hf_hub_download`, dropped the logo columns and saved a random sample (random_state=1), then uploaded it on 2026-12-28.
- **Sample:** 13,691 rows, 13,679 unique jobIds, 33 columns. Ads were created mostly in Nov to Dec 2024 (8,083 of them), with a tail back to May 2024.
- **Big caveat:** the ads are mostly data and tech roles (top titles: business analyst 1,425, data engineer 939, data scientist 564, data analyst 467). The set looks scraped from searches for data jobs, so it is NOT a picture of all Indian hiring. Use it for "what Indian employers ask of data and tech workers", not for AI's share of all jobs.
- **Steps:** removed duplicate jobIds; split `tagsAndSkills` on commas and counted the share of ads per skill; searched title + skills + description (lower case) for keyword groups; took the minimum of the `experience` range; took the first city in `location`. Tables saved in data/naukri/.
- **Results:** top skill tags were Python 18.8%, machine learning 18.7%, SQL 16.7%, data analysis 15.3%, analytical 12.1%, agile 9.1%. Text search: AI or ML terms 33.3% of ads, generative AI or LLM terms 4.8%, Python 35.5%, SQL 33.1%, communication 16.2%. Median minimum experience 3 years; only 3.6% open to 0 years (freshers). Salary disclosed in 9.3%. Top cities: Bengaluru 3,554, Chennai 1,690, Hyderabad 1,330, Pune 1,323, Mumbai 826.
- **Limits:** one snapshot (no before/after); data-role heavy; keyword search counts any mention; one raw file only, so it may not cover the whole dataset.

## Dataset 7: O*NET 31.1 (education, training, skills, software)

- **Source:** onetcenter.org/database.html, O*NET 31.1 Excel files (CC BY 4.0), uploaded by Saad as one zip on 2026-12-28: Education, Training and Experience, Essential Skills, Software Skills, Occupation Data and the two Categories files. (Sent one by one first, the app cut each to 1,000 rows, so the zip was used.)
- **Join:** O*NET-SOC codes cut to 6-digit SOC (first 7 characters) and joined to the BLS AI exposure groups (data/bls_ai_exposure.csv). Detailed O*NET codes under one SOC were averaged. Group figures are weighted by 2025 employment (BLS e25).
- **Education:** share of workers in each job who say the job needs a bachelor's or higher (Required Level, categories 6 to 12), summed per job.
- **Training:** average category of Related Work Experience (RW, 1 = none to 11 = over 10 years) and On-the-Job Training (OJ, 1 = none to 9 = over 10 years).
- **Results, by exposure group (Low / Moderate / High / Very high):** share saying a bachelor's or higher is needed 7.0% / 8.2% / 49.6% / 46.0%; related experience average category 4.05 / 3.95 / 5.42 / 6.02 (category 6 = 1 to 2 years); on-the-job training 3.19 / 3.12 / 3.78 / 3.77 (category 3 = 1 to 3 months).
- **Skills (importance 1 to 5, Essential Skills file):** the biggest gaps between Very high and Low exposure jobs are writing (+1.15), reading comprehension (+1.02), speaking (+0.81), active learning (+0.79) and active listening (+0.78). AI-exposed jobs lean on language and thinking skills.
- **Software:** a keyword search for AI tools (ChatGPT, TensorFlow, PyTorch, Hugging Face, "artificial intelligence software") found real AI tools listed for only about 10 to 15 of 923 jobs; the raw match also caught false hits such as "Watson Wyatt" and "CoPilot Truck", so the count is approximate. The most common hot technologies are Excel (859 jobs), Office (817) and Word (784).
- **Limits:** O*NET ratings come from surveys at different dates (often 2023 to 2025); importance is not the same as demand in ads; the software list lags new tools.
- **Tables:** data/onet/.

## Dataset 8: Bangladesh Labour Force Survey 2022 and 2024

- **Source:** Bangladesh Bureau of Statistics (bbs.gov.bd), uploaded by Saad on 2026-12-28. LFS 2022 report (published Oct 2023) as extracted text (data/raw/bd_lfs/lfs2022_fulltext.txt, 9,435 lines; Bangla in a legacy font, so only the English text and tables were used). LFS 2024 report as four image PDFs with no text layer (data/raw/bd_lfs/lfs2024_*.pdf). The two PDFs Saad attached in the chat ("page 4", "page 5") are byte-identical to lfs2024_part4.pdf and lfs2024_part5.pdf.
- **What the 2024 files hold (checked from the printed page numbers):** part4 = exec summary p. I, acronyms p. II, photo p. III, then pp. 1-13 (ch. 1 introduction, ch. 2 methods); part2 = pp. 17-36 (ch. 3 population, ch. 4 education and training); part5 = pp. 25-44 (ch. 4 and ch. 5 up to p. 44); lfs2024_p25-59 = pp. 39-43 (repeat of part5). **Missing:** the exec summary pages before p. I, pp. 14-16, and everything from p. 45 on (end of ch. 5, ch. 6 employment, ch. 7 informal employment, ch. 8 unemployment, ch. 9 youth, ch. 10 hours and earnings, ch. 12 underutilization).
- **Steps:** rendered each 2024 page to PNG at 40 dpi with pdftoppm and read the English column and the tables by eye (no OCR available); located the 2022 tables in the text file by their "LABOUR FORCE SURVEY 2022 [page]" markers; copied figures exactly as printed (no rounding). For chapters missing from 2024, the only 2024 figures are those in the exec summary p. I (hours, wage income, underutilization, NEET); the CSV also keeps 2022-only rows for the missing chapters, marked "not in uploaded 2024 pages", so they can be filled in later. Two 2024 values are derived, not printed: unemployment rate 3.65% (2.62m unemployed / 71.71m labour force) and employed 69.09m (71.71 - 2.62).
- **Tables used, 2022 (page):** key indicators (xxx-xxxi), 4.1.1 (27), 4.2.1 (29), 4.2.2 (30), 4.3.1 (30), 4.3.2 (31), 4.3.3 (32), 4.3.4 (33), 5.1.1 (38), 5.2.1 (38), 5.2.2 (39), 5.3.1 (40), 5.3.2 (41), 6.2.1 (49), 6.3.1 (50), 6.3.2 (51), 6.4.2 (53), 7.1.1 (61), 7.4 (65), 8.3.1 and 8.4.1 (75), 9.4.1 (84), 9.6.1 (88), 10.1.1 (91), 10.4.1 (94), 12.1.4 (114). **2024:** exec summary (I), 4.1.1 (28), 4.2.1 (30), 4.2.2 (31), 4.3.1 (32), 4.3.2 (33), 4.3.3 (34), 4.3.4 (35), 5.1.1 (40), 5.2.1 and 5.2.2 (41), 5.3.1 (42), 5.3.2 (43), Figures 5.3-5.4 (44).
- **Definitions, same in both years:** working age 15+; youth 15-29 (some 2022 tables also give 15-24); 19th ICLS labour force framework (employment = at least 1 hour in the reference week); informal sector per the 15th ICLS; BSCO 2020 for occupations and BSIC 2020 for industries; sample frame from the 2022 Population and Housing Census, 1,284 PSUs and 30,816 households a quarter (123,264 a year), two-stage stratified rotating panel. 2024 also lists a 6-item Washington Group disability module. No change in age bands or classifications was found in the pages read.
- **Output:** data/bd_lfs/lfs_2022_vs_2024.csv (128 rows: indicator, breakdown, value_2022, value_2024, unit, source_2022, source_2024, note).
- **Results (2022 to 2024):**
  - Labour force fell from 73.05m to 71.71m, all of it among women (25.78m to 23.69m; men 47.27m to 48.02m). The 2024 report's own trend chart puts 2023 at 73.45m, so the drop is between 2023 and 2024.
  - Participation fell from 61.2% to 58.90%; female from 42.8% to 38.40%, rural female from 51.0% to 45.34%; male flat (80.0% to 79.96%). Youth (15-29) participation 61.2% to 58.74%.
  - Participation of tertiary graduates fell from 64.5% to 61.08% (women 45.7% to 40.33%).
  - Vocational training in the last 12 months fell from 1.46% to 0.48% of people 15+ (0.58m people in 2024). Among the trained, computer training rose from 32.78% to 41.68% of courses, and government institutes overtook private ones (32.44% to 47.92%).
  - NEET youth 15-29: 22% to 20.3% (women 27.1% to 25.6%). Unemployed 2.58m to 2.62m (rate 3.53% to about 3.65%, derived). Underutilized 6.763m to 6.30m, with fewer working under 40 hours (2.83m to 1.97m) and more in the potential labour force (1.35m to 1.70m).
  - Average monthly wage/salary income Tk 13,669 to Tk 15,554 (nominal, +13.8%); managers Tk 36,139 to Tk 37,965; elementary occupations Tk 9,618 to Tk 10,661. Average weekly hours 47 to 48.
  - Literacy 15+ 77.7% to 78.98%; tertiary completed 7.79% to 8.24% of people 15+.
- **Limits:**
  - Half of the indicators asked for (employment by sector, occupation and education; unemployment by education, including graduate unemployment; youth unemployment; informal share; earnings by every occupation) cannot be compared yet because the 2024 chapters are not in the files.
  - 2024 fieldwork ran through 2024, which includes the July-August mass uprising and change of government, and the August 2024 floods in the east; 2022 followed the COVID years. The data can show what changed, not why, and nothing here links any change to AI. The fall in female participation and in training is large enough to check against the 2024 quarterly reports before using it.
  - Both reports give the training reference period as the previous calendar year ("January-December 2021" in 2022, "January-December 2023" in 2024), which may be a carried-over wording; read as stated.
  - Inconsistencies inside the 2024 report: male LFPR 79.97 (Table 5.2.1) vs 79.96 (Tables 5.2.2, 5.3.1); working-age population 121.75 / 121.76 / 121.77 million in different tables; the ch. 4 training text calls the million figures percentages. Both printed values are kept in the CSV note column.
  - "None" in the ch. 5 education breakdown (13.9m in the 2024 labour force) is not the same group as "None" in Table 4.2.2 (0.87% of people 15+), so education groups should not be mixed across chapters.
  - Wage income covers paid employees only (not the self-employed, who are most workers) and is nominal; inflation between 2022 and 2024 was high, so real pay may have fallen.
  - Figures were read by eye from page images at 40 dpi; all were legible, but a typo in transcription is possible. No figure was marked unclear.

### Dataset 8 addendum: employment by age and occupation, LFS 2024 (added 2026-12-28)
- Saad sent screenshots of LFS 2024 Table 6.1.1 (employed by age, sex, area) and Table 6.2.1 (employment share by occupation, BSCO 2020 1-digit), saved in data/raw/bd_lfs/ as PNG.
- Typed the national values next to LFS 2022 Table 6.2.1 (p. 49) into data/bd_lfs/lfs_occupation_2022_vs_2024.csv.
- 2024 total employed: 69.096 million (male 46.225m, female 22.871m); 15-29 employed 22.826m.
- Skilled occupations (managers + professionals + technicians) fell from 9.9% (2022) to 8.39% (2024); technicians 3.8% -> 2.61%. Service and sales 13.7% -> 14.66%; plant/machine operators 7.6% -> 8.71%; agriculture 43.4% -> 42.18%.
- 2022 figures are printed to one decimal, 2024 to two. Same BSCO 2020 classification in both years. Still missing for 2024: sector, informality, graduate/youth unemployment, earnings by occupation.
- Sector (Table 6.3.1, both years; 2024 from screenshot): employed fell 70.47m -> 69.09m (-1.38m). Women -1.99m (agriculture -1.18m, services -0.68m, industry -0.13m); men +0.61m. Industry flat at ~12.0m. Saved to data/bd_lfs/lfs_sector_2022_vs_2024.csv.
- Check (second check, 2026-12-28): every value in the occupation and sector files was compared against the 2024 screenshots of Tables 6.2.1 and 6.3.1 and the 2022 text; all match. Added data/bd_lfs/lfs_industry_2022_vs_2024.csv (Table 6.3.2, national, 2022 p. 51 vs 2024 screenshot) and lfs_employment_age_literacy_2022_vs_2024.csv (Tables 6.1.1 and 6.4.1). Industry: information and communication 0.36% -> 0.37%; professional, scientific and technical 0.64% -> 0.42%; transport 8.15% -> 9.49%; manufacturing 11.26% -> 11.75%. Arts/entertainment 2.28% -> 0.09% with other services 1.21% -> 4.72% looks like a coding change. Literate share of employed 80.0% -> 81.14%. Employed 15-29: 24.675m -> 22.826m.
- Trend 2010-2024 from LFS 2024 Figures 6.6 and 6.7 (chart labels read from screenshot): saved to data/bd_lfs/lfs_employment_trend_2010_2024.csv. Employment peaked at 70.98m in 2023. Note: series breaks (survey design changed in 2022), so pre-2022 levels aren't strictly comparable. Fig 6.7 colours read as blue=agriculture, orange=industry, grey=service.
- Unemployment by age (Table 8.1.1, 2024 from screenshot lfs2024_table8.1.1.png): total 2.624m in 2024 vs 2.582m in 2022. 2024 aged 15-29: 2.003m (76% of unemployed). Aged 15-24: 1.314m (2024) vs 1.689m (2022). 2022 table uses 10-year bands (15-24, 25-34...), 2024 uses 5-year bands, so only 15-24 and the total compare directly. Falling youth unemployment alongside falling participation suggests exit from the labour force, not more jobs (interpretation, not tested).
- Check (second check, 2026-12-28): all 49 values in lfs_employment_trend_2010_2024.csv match the screenshot of Figures 6.6 and 6.7. The 2022 jump also coincides with LFS 2022 being the first round on the 2022 census frame (working-age population 109.1m in 2016-17 vs 119.37m in 2022, LFS 2022 key indicators).
- Check (second check, 2026-12-28): Table 8.1.1 values match the 2024 screenshot and the 2022 text (p. 72 table: 15-24 1,689k; total 2,582k; male 1,656k, female 926k). 2024 15-24 = 492 + 822 = 1,314k; by sex 975k men, 339k women (2022: 1,117k and 572k). Unemployed women fell 926k -> 824k, men rose 1,656k -> 1,800k. Saved as data/bd_lfs/lfs_unemployment_age_2022_vs_2024.csv.
- Unemployment by education (LFS Tables 8.2.1, 8.3.1, 8.4.1, 8.4.2; 2024 from screenshots in data/raw/bd_lfs/): unemployed graduates went from 799k to 885k, their share of the unemployed from 30.9% to 33.7%. Graduate unemployment rate rose from 12.0% to 13.54%, the highest of any education level (women 18.88% -> 20.39%, men 9.49% -> 11.31%). National rate 3.53% -> 3.66%; ages 15-24 10.97% -> 9.65%. Literate 4.17% vs not literate 1.39% (2024). Saved to data/bd_lfs/lfs_unemployment_by_education_2022_vs_2024.csv.
- Job search mode (LFS 2024 Table 8.5.1, screenshot): help from relatives/friends 35.8%, place or answer job ads 25.8%, check at factories or work sites 11.7%, apply to employers 9.7%, post or update a CV on professional or social networking sites 2.0%, state employment centre 0.6%.
- Unemployed by division (LFS 2024 Table 8.7.1, screenshot): Dhaka 687k, Chattogram 584k, Rajshahi 357k, Khulna 331k, Sylhet 216k, Rangpur 206k, Barishal 139k, Mymensingh 104k. The report's own Figure 8.6 gives different numbers for every division (e.g. Barishal 157k, Sylhet 114k), so it's an inconsistency in the report; use the table, not the figure.
- Check (second check, 2026-12-28): every value in lfs_unemployment_by_education_2022_vs_2024.csv matches the 2024 screenshots (Tables 8.2.1, 8.4.1) and the 2022 text (Tables 8.2.1 p. 74-75, 8.4.1). 2024 national rate is printed as 3.66% (Table 8.3.1), replacing the 3.65% derived earlier. Added data/bd_lfs/lfs_unemployment_rate_age_2022_vs_2024.csv (Table 8.3.1: 15-24 10.97% -> 9.65%, 25-34 2.88% -> 4.76%, women 15-24 7.54% -> 5.05%) and lfs_job_search_mode_2024.csv (Table 8.5.1). Small inconsistency: female total rate 3.48 (Tables 8.3.1, 8.4.1) vs 3.47 (Table 8.4.2).
- Check (second check, 2026-12-28): Table 8.7.1 values match the screenshot; division rows add up to the printed totals in every column (2,624k). Figure 8.6 on the same page differs for every division and sums to 2,461k, not 2,624k. Saved as data/bd_lfs/lfs_unemployment_division_2024.csv (both sets of values). Also noted: in Tables 8.1.1, 8.2.1 and 8.7.1 the rural total (1,800k) equals the national male total and rural female (531k) equals urban male; the rows add up, so this is recorded as unusual, not as an error.
