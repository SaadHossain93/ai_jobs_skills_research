#!/usr/bin/env bash
# Downloads the open CSV files for the AI, jobs and skills gap study.
# Run on your own computer: bash get_data.sh
set -euo pipefail
mkdir -p raw && cd raw
curl -L -o indeed_ai_posting.csv https://github.com/hiring-lab/ai-tracker/raw/HEAD/AI_posting.csv
curl -L -o indeed_postings_us.csv https://github.com/hiring-lab/job_postings_tracker/raw/HEAD/US/aggregate_job_postings_US.csv
curl -L -o indeed_postings_by_sector_us.csv https://github.com/hiring-lab/job_postings_tracker/raw/HEAD/US/job_postings_by_sector_US.csv
echo "Done. Download these by hand from their pages (see sources.csv):"
echo " - BLS AI exposure categories XLSX"
echo " - O*NET 31.1 database (text or Excel zip)"
echo " - Career Bridge Bdjobs dataset from Mendeley Data"
echo " - BBS Labour Force Survey 2022 and 2024 reports"
