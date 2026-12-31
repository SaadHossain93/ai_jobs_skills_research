# AI, jobs and skills: the United States, India and Bangladesh

By Saad Bin Hossain, independent researcher (MS in Business Analytics, Southern New Hampshire University). A working paper and the data behind it. The study asks where Americans are losing and gaining jobs as AI spreads, how people are trained for work, which skills employers ask for, and how the picture changes in India and Bangladesh.

**Read the paper:** [paper.md](paper.md) (also as `paper.pdf`).

## Main findings

- BLS projects that the most AI-exposed US occupations, 31.3% of jobs, will grow only 2.0% from 2025 to 2035. Clerical and customer service jobs shrink; software, data and analytical jobs grow.
- US federal job ads did not ask for more AI after ChatGPT: about 1% of ads named an AI term or tool in every year from 2022 to 2025. The big 2025 change in federal ads was a shift in which jobs were advertised, at the time of the federal hiring freeze.
- AI-exposed jobs need degrees and prior experience, and rely most on writing, reading and speaking.
- Indian data and tech ads mention AI or machine learning in a third of cases; Bangladeshi job ads mention AI in under 1% and ask mostly for sales. In Bangladesh, vocational training in the last 12 months fell from 1.46% to 0.48% of people 15+ between 2022 and 2024, women's labour force participation fell from 42.8% to 38.4%, managers, professionals and technicians fell from 9.9% to 8.4% of jobs, and graduate unemployment rose from 12.0% to 13.54% (20.39% for women graduates), the highest of any education level.

All results are descriptive and do not show that AI caused any change.

## What is in this repository

| Folder or file | What it holds |
|---|---|
| `paper.md`, `paper.pdf` | The paper |
| `figures/` | The 15 charts in the paper (PNG) |
| `data/` | Processed tables for each dataset (see `data/README.md` for sources and licences) |
| `code/` | Scripts that rebuild the tables and figures |
| `docs/methods-log.md` | The step-by-step log of how each dataset was found, cleaned and analysed |
| `docs/sources.csv`, `references.md` | Every source checked, with links |

## How to reproduce

You need Python 3 with pandas and matplotlib (`pip install pandas matplotlib`).

1. **Figures.** From the repository root, run `python code/make_figures.py`. It rebuilds every PNG in `figures/` from the tables in `data/`.
2. **Bangladesh job ads.** `python code/bdjobs_summary.py data/bdjobs/bdjobs_unique_ads.csv data/bdjobs/` rebuilds the Bdjobs keyword and summary tables. `python code/bdjobs_divisions.py` maps each ad to a division (Figure 15), and `python code/confidence_intervals.py` adds 95% intervals to the Bdjobs and Naukri keyword shares. Run both before `make_figures.py`.
3. **US federal ads.** The raw sample (40 MB) is not included. To rebuild it, in Google Colab or on your own computer, take 420 random ads from each monthly file of [loyoladatamining/usajobs_coded](https://huggingface.co/datasets/loyoladatamining/usajobs_coded) from 2020_01 to 2025_12 with pandas `sample(n=420, random_state=1)`, add `year` and `month` columns, and save the result as one CSV. Then run `python code/usajobs_analyse.py <sample.csv> data/bls/bls_ai_exposure.csv data/usajobs/`.
4. **Other sources.** `bash code/get_data.sh` downloads the open Indeed files. The BLS workbook, O\*NET, the Bdjobs dataset and the BBS Labour Force Survey reports are downloaded by hand from the links in `references.md`. The steps used to process the BLS, Indeed, Naukri, O\*NET and Labour Force Survey data are described in `docs/methods-log.md`; those steps were run interactively and are not yet packaged as scripts.

## Status and next steps

- Version 1.1, December 2026. Changes from version 1: five small corrections (the Canaries version date and full title, the count of extensions in section 7, two split sentences); Australia highlighted in Figure 6; 95% intervals for the Bdjobs and Naukri shares; and a new Figure 15 comparing where Bangladeshi job ads are with where unemployed people are, by division.
- The 2024 Labour Force Survey comparison is partial: chapters 6 and 8 are covered from tables supplied as screenshots, but chapter 7 (informal employment) and chapters 9 onward of the 2024 report were not available.
- Part two, a survey of workers and job seekers in Bangladesh shared through Facebook, is planned.

## Licence

| What | Licence | File |
|---|---|---|
| Code in `code/` | MIT | [LICENSE](LICENSE) |
| Paper, figures, `references.md` and `docs/` | CC BY 4.0 | [LICENSE-CONTENT](LICENSE-CONTENT) |
| Data in `data/` | The licence of each source (CC BY 4.0, CC BY-NC 4.0, MIT or public domain) | [data/README.md](data/README.md) |

Copyright 2026 Saad Bin Hossain for the code, paper and figures. The datasets are not covered by the MIT or CC BY licences above. In particular, the Indian (Naukri) tables come from a CC BY-NC 4.0 dataset, so they may be reused only for non-commercial purposes.

## How to cite

Bin Hossain, S. (2026). *Who Loses, Who Gains, and What Employers Ask For: AI, Jobs and Skills in the United States, India and Bangladesh*. Working paper, version 1.1.
## Building the PDF

`paper.pdf` was made with `pandoc paper.md -o paper.docx --resource-path=.` and then `soffice --headless --convert-to pdf paper.docx`. Rebuild it the same way after editing `paper.md`.
