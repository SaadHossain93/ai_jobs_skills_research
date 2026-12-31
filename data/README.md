# Data

Processed tables only. The large raw files (the 235 MB Bdjobs CSV, the 40 MB USAJOBS sample, the Labour Force Survey PDFs and page screenshots, and the O*NET and BLS workbooks) are not included. The main README says how to get them.

The MIT and CC BY 4.0 licences in the repository root do not cover these files. Each folder keeps the licence of its source.

## Sources, licences and what may be shared

| Folder | Source | Licence | What is shared here | May it be shared publicly? |
|---|---|---|---|---|
| `bdjobs/` | Career Bridge, Bdjobs job ads, Mendeley Data (https://data.mendeley.com/datasets/2ff8wp7jm6/1) | CC BY 4.0 | `bdjobs_unique_ads.csv`: the 5,109 unique ads, deduplicated, with the unreliable category columns dropped; plus two summary tables, and from version 1.1 `bdjobs_keyword_shares_ci.csv` (95% intervals) and `bdjobs_ads_by_division.csv` (ads by division) | Yes, with attribution to Career Bridge and a note of the changes (above). The ads are public job postings; a check found no email addresses, phone numbers or web links in the file. |
| `bls/` | US Bureau of Labor Statistics, AI exposure categories and Employment Projections 2025-35 (https://www.bls.gov/emp/publications/ai-exposure-categories.htm) | US government work, public domain | The occupation table as published | Yes. Cite BLS. |
| `usajobs/` | USAJOBS coded, loyoladatamining on Hugging Face (https://huggingface.co/datasets/loyoladatamining/usajobs_coded) | MIT | Summary tables (shares and means by year) from a 30,240-ad random sample; no ad text | Yes, with the MIT notice of the source (copyright of the dataset's authors). |
| `indeed/` | Indeed Hiring Lab AI Tracker (https://github.com/hiring-lab/ai-tracker) | CC BY 4.0 | Yearly and monthly means of the daily share | Yes, with attribution to Indeed Hiring Lab. |
| `naukri/` | Naukri jobs dataset, muhammetakkurt on Hugging Face (https://huggingface.co/datasets/muhammetakkurt/naukri-jobs-dataset) | CC BY-NC 4.0 | Three summary tables (shares of skill tags, keywords and cities), and from version 1.1 two of them again with 95% intervals; no ad text or job IDs | Yes, for non-commercial use, with attribution and a note that these are aggregates. The dataset card gives no terms beyond CC BY-NC 4.0. The ads were collected from the Naukri website by the dataset's author, and Naukri's own site terms were not checked, which is one reason only aggregates are shared. |
| `onet/` | O*NET 31.1, National Center for O*NET Development (https://onetcenter.org/database.html) | CC BY 4.0 | Group averages joined to BLS exposure groups | Yes, with the attribution statement below. |
| `bd_lfs/` | Bangladesh Bureau of Statistics, Labour Force Survey 2022 and 2024 reports (https://bbs.portal.gov.bd/pages/static-pages/6922e07a933eb65569e27407) | Published government statistics; no licence is stated in the pages used | Figures typed from the published tables, each with its table and page | Shared as cited statistics from public government reports, without the report pages or screenshots. No reuse terms were found in the reports, so check BBS terms before any commercial reuse. |

## Files in `bd_lfs/`

- `lfs_2022_vs_2024.csv`: 128 indicators with the table and page of each figure (two 2024 values derived and marked).
- `lfs_occupation_2022_vs_2024.csv`, `lfs_sector_2022_vs_2024.csv`, `lfs_industry_2022_vs_2024.csv`, `lfs_employment_age_literacy_2022_vs_2024.csv`: chapter 6 (employment).
- `lfs_employment_trend_2010_2024.csv`: the 2024 report's Figures 6.6 and 6.7 (series break in 2022).
- `lfs_unemployment_age_2022_vs_2024.csv`, `lfs_unemployment_by_education_2022_vs_2024.csv`, `lfs_unemployment_rate_age_2022_vs_2024.csv`: chapter 8 (unemployment).
- `lfs_job_search_mode_2024.csv` (Table 8.5.1) and `lfs_unemployment_division_2024.csv` (Table 8.7.1, with the conflicting Figure 8.6 values): 2024 only.

## Attribution statements

- "This repository includes information from O*NET 31.1 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the CC BY 4.0 license. O*NET is a trademark of USDOL/ETA."
- Indeed Hiring Lab AI Tracker data, CC BY 4.0, https://github.com/hiring-lab/ai-tracker
- Career Bridge (Bdjobs) dataset, Mendeley Data, CC BY 4.0. Changed: deduplicated and columns dropped.
- Naukri jobs dataset by muhammetakkurt, CC BY-NC 4.0. Changed: summarised into aggregate shares.
- USAJOBS coded by loyoladatamining, MIT licence.
