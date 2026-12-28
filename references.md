# References and sources checked

Every source checked during the study, from `docs/sources.csv`, plus the uploaded paper that is cited but not in that list. "Used" marks the sources analysed in the paper; the others were checked and kept for context or future work.

## Cited study not in the source list

- Brynjolfsson, E., Chandar, B. and Chen, R. "Canaries in the Coal Mine." Stanford Digital Economy Lab working paper, August 2026 version (PDF supplied by the author of this study). Related dashboard: https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/

## Bangladesh Labour Force Survey reports used

- Bangladesh Bureau of Statistics, *Labour Force Survey 2022* (published October 2023) and *Labour Force Survey 2024*. Portal: https://bbs.portal.gov.bd/pages/static-pages/6922e07a933eb65569e27407

## All sources checked

| Name | Kind | Question | Covers | Format and access | Date | Used | Link |
|---|---|---|---|---|---|---|---|
| BLS AI exposure categories + 2025-35 projections | structured | losses and gains | Every detailed US occupation in 4 AI exposure groups built from 5 measures | XLSX download | page modified 2026-11-30 | Yes | https://www.bls.gov/emp/publications/ai-exposure-categories.htm |
| BLS AI and IT occupations 2024-34 (TED) | structured | losses and gains | Projected change for AI-affected occupations | Web chart data | 2026-07-16 |  | https://www.bls.gov/opub/ted/2026/artificial-intelligence-information-technology-and-employment-2024-34.htm |
| Stanford/ADP Canaries dashboard | structured | losses and gains | US employment by AI exposure and age; monthly | Web dashboard | Aug 2026 update | Cited | https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/ |
| Yale Budget Lab AI labor tracker | structured | losses and gains | US occupational mix vs AI exposure | Web; updated regularly | 2026-12-01 |  | https://budgetlab.yale.edu/research/tracking-impact-ai-labor-market |
| Indeed Job Postings Index | structured | losses and gains | Daily postings index for 11 countries; US states metros sectors | CSV on GitHub; CC BY 4.0 | refreshed weekly |  | https://github.com/hiring-lab/job_postings_tracker |
| Indeed AI tracker | structured | skills demand | Daily share of postings with AI or GenAI terms by country | CSV on GitHub; CC BY 4.0 | refreshed monthly | Yes | https://github.com/hiring-lab/ai-tracker |
| O*NET 31.1 database | structured | skills demand | Skills tasks and hot technologies per US occupation | CSV Excel JSON SQL; CC BY 4.0 | site updated 2026-12-15 | Yes | https://onetcenter.org/database.html |
| Lightcast Open Skills | structured | skills demand | 33000+ skills and 75000 titles; limited skill extraction from text | Free API after sign-up | checked 2026-12-28 |  | https://docs.lightcast.io/lightcast-api/docs/free-api-access |
| WARNTracker | structured | losses | US WARN layoff notices 1988-2026 | Web; data page | checked 2026-12-28 |  | https://www.warntracker.com/data |
| NY DOL WARN dashboard | structured | losses | New York WARN notices by county industry date | Web dashboard | checked 2026-12-28 |  | https://dol.ny.gov/warn-dashboard |
| OECD PIAAC Survey of Adult Skills 2023 | structured | skills supply | Adult literacy numeracy problem solving incl. US | Public use files | 2023 cycle | Cited | https://www.oecd.org/en/about/programmes/piaac/piaac-data.html |
| Pew worker AI survey | structured | skills supply | 21% of US workers do some work with AI (Sep 2025) | Report; microdata later | 2025-10-06 | Cited | https://www.pewresearch.org/short-reads/2025/10/06/about-1-in-5-us-workers-now-use-ai-in-their-job-up-since-last-year/ |
| Census BTOS AI use | structured | adoption | Share of US firms using AI by size and sector; biweekly | Web tables | 2026-05 |  | https://census.gov/library/stories/2026/05/ai-use-businesses.html |
| Anthropic Economic Index | structured | adoption and global view | Claude usage by task and country; monthly from Dec 2026 | Hugging Face dataset | 2026-12-15 |  | https://anthropic.com/research/economic-index-data-release-december-2026 |
| ILO GenAI and jobs 2025 update | structured | global view | GenAI exposure by ISCO occupation; ~1 in 4 workers exposed | Report + working paper 140 | 2025-05-20 |  | https://www.ilo.org/publications/generative-ai-and-jobs-2025-update |
| BBS Labour Force Survey | structured | Bangladesh | Employment unemployment education; LFS 2023 annual and quarterly reports | PDF reports | LFS 2023 posted 2024-12-02 | Yes | https://bbs.portal.gov.bd/pages/static-pages/6922e07a933eb65569e27407 |
| Career Bridge (Bdjobs postings) | both | Bangladesh skills demand | 231112 Bdjobs ads with 38 fields incl. full description text | Mendeley Data; CC BY 4.0 | 2026-11-02 | Yes | https://data.mendeley.com/datasets/2ff8wp7jm6/1 |
| Online Labour Index | structured | Bangladesh and global view | Online freelance work demand and worker supply by country and occupation | Web data | checked 2026-12-28 |  | https://onlinelabourobservatory.org/oli-demand/ |
| World Bank South Asia Development Update Oct 2025 | unstructured | Bangladesh and global view | Jobs AI and Trade; annex tables A2.4 A2.5 give exposure by country | PDF | 2025-10 |  | https://thedocs.worldbank.org/en/doc/e59d0c80ed5c4a928630c9d2295ea0ad-0360012025/original/SADU25b-Full-Version-10-3-2025.pdf |
| SSPS Bangladesh freelancing presentation | unstructured | Bangladesh | Freelancer counts skills earnings by sector | PDF | about Jan 2026 |  | https://socialprotection.gov.bd/wp-content/uploads/2026/02/Bangladeshs-500M-Industry.pdf |
| WEF Future of Jobs 2025 skills outlook | unstructured | training | 39% of core skills change by 2030; training needs per 100 workers | Web report | 2025-01 |  | https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/3-skills-outlook/ |
| USAJOBS coded (Loyola) | structured | skills demand | ~3.09M US federal job ads Jan 2017-Mar 2026 with O*NET codes ESCO skills AI scores wages | Hugging Face Parquet; MIT; ~809 MB; no account | checked 2026-12-28 | Yes | https://huggingface.co/datasets/loyoladatamining/usajobs_coded |
| USAJOBS full text (Loyola) | unstructured | skills demand | 3.05M US federal job ads Jan 2017-Mar 2026 full text | Hugging Face Parquet; MIT; 32.2 GB; no account | checked 2026-12-28 |  | https://huggingface.co/datasets/loyoladatamining/usajobs |
| LinkedIn Job Postings 2023-2024 (Kaggle) | both | skills demand | 124000+ US LinkedIn ads with descriptions and salary | Kaggle; free account; licence not confirmed | checked 2026-12-28 |  | https://www.kaggle.com/datasets/arshkon/linkedin-job-postings |
| LinkedIn job postings (Hugging Face) | both | skills demand | 33246 LinkedIn ads about Jun-Nov 2023 with description and skills | Hugging Face CSV; MIT; 135 MB | checked 2026-12-28 |  | https://huggingface.co/datasets/xanderios/linkedin-job-postings |
| NLx Research Hub | both | skills demand | 155M+ US job ads 2015-2025 from state job banks | By request | checked 2026-12-28 |  | https://www.naswa.org/national-labor-exchange/nlx-research-hub |
| Naukri jobs dataset (Hugging Face) | both | India skills demand | 100K-1M Naukri ads about 9-23 Dec 2024 with full description and skills tags | Hugging Face JSONL; CC BY-NC 4.0; no account | checked 2026-12-28 | Yes | https://huggingface.co/datasets/muhammetakkurt/naukri-jobs-dataset |
| PLFS monthly microdata (India) | structured | India | Employment and unemployment Apr-Dec 2025 | microdata.gov.in; portal login | checked 2026-12-28 |  | https://microdata.gov.in/nada/index.php/catalog/291/study-description |
| Naukri JobSpeak June 2026 | unstructured | India | AI-ML roles +25% y/y; IT -3% | Web report | 2026-07-03 |  | https://www.naukri.com/blog/naukri-jobspeak-white-collar-hiring-grows-6-in-june-2026-ai-ml-and-fresher-hiring-lead-the-charge/ |
| NITI Aayog Roadmap for Job Creation in the AI Economy | unstructured | India | AI talent demand vs supply; tech jobs scenarios to 2031 | PDF | 2025-10 |  | https://niti.gov.in/sites/default/files/2025-10/Roadmap_for_Job_Creation_in_the_AI_Economy.pdf |
| Indeed India labour market update Sep 2025 | unstructured | India | 11.7% of postings mention AI | Web | 2025-10 | Cited | https://hiringlab.indeed.com/au/blog/2025/10/25/september-2025-in-labour-market-update-continued-growth-in-ai/ |
