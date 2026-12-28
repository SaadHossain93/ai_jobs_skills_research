"""Re-derive the Bdjobs (Career Bridge) summary figures from the deduplicated ads.
Usage: python bdjobs_summary.py data/bdjobs/bdjobs_unique_ads.csv data/bdjobs/
Keyword groups are case-insensitive regular expressions over title + description + experience text."""
import sys, os, re, pandas as pd
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
d = pd.read_csv(src)
n = len(d)
text = (d.jobtitle_clean.fillna('') + ' ' + d.jobdesc_clean.fillna('') + ' ' + d.experience_clean.fillna('')).str.lower()
groups = {
    'sales_targets': r'\bsales?\b|\btargets?\b',
    'ai_terms_strict': r'artificial intelligence|machine learning|chatgpt|generative ai|\bllm\b',
    'ai_terms_broad': r'artificial intelligence|machine learning|chatgpt|generative ai|\bllm\b|\bai\b',  # bare "ai" also catches Adobe Illustrator
    'excel': r'\bexcel\b',
    'ms_office': r'ms office|microsoft office',
    'english': r'\benglish\b',
    'communication': r'\bcommunicat',
    'python': r'\bpython\b',
    'sql': r'\bsql\b',
    'data_analysis': r'data analy',
    'digital_marketing': r'digital marketing|\bseo\b|social media',
}
rows = [{'group': g, 'ads': int(text.str.contains(p, regex=True).sum()),
         'pct_ads': round(100 * text.str.contains(p, regex=True).mean(), 2)} for g, p in groups.items()]
pd.DataFrame(rows).sort_values('pct_ads', ascending=False).to_csv(f'{out}/bdjobs_keyword_shares.csv', index=False)
desc = ~d.jobdescription.fillna('').str.contains('Description Not Provided', case=False) & d.jobdescription.notna()
edu = d.edurec_clean.fillna('not specified').str.lower()
summary = {
    'unique_ads': n,
    'pct_with_description': round(100 * desc.mean(), 1),
    'median_description_chars': int(d.loc[desc, 'jobdescription'].str.len().median()),
    'pct_edu_bachelor_or_higher': round(100 * edu.str.contains(r'bachelor|bba|bsc|b\.sc|honours|master|mba|msc|m\.sc|phd|graduate').mean(), 1),
    'pct_edu_ssc_hsc': round(100 * edu.str.contains(r'\bssc\b|\bhsc\b').mean(), 1),
    'pct_edu_not_specified': round(100 * (edu == 'not specified').mean(), 1),
    'median_min_experience_years': float(d.min_experience.median()),
    'pct_no_experience_required': round(100 * (d.min_experience.fillna(0) == 0).mean(), 1),
    'pct_location_dhaka': round(100 * d.location.fillna('').str.fullmatch('Dhaka').mean(), 1),
    'pct_location_anywhere': round(100 * d.location.fillna('').str.contains('Anywhere', case=False).mean(), 1),
}
pd.Series(summary).to_csv(f'{out}/bdjobs_summary.csv', header=['value'])
print(pd.Series(summary)); print(pd.read_csv(f'{out}/bdjobs_keyword_shares.csv'))
