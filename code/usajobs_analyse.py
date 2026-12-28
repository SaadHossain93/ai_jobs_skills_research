import pandas as pd, numpy as np, sys, os, collections, math
src, blsf, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
df = pd.read_csv(src, low_memory=False)
df['period'] = np.where(df.year <= 2022, 'pre_2020_22', 'post_2023_25')
YEARS = list(range(2020, 2026))
def groups(d):
    for y in YEARS: yield str(y), d[d.year == y]
    yield 'pre_2020_22', d[d.period == 'pre_2020_22']
    yield 'post_2023_25', d[d.period == 'post_2023_25']
def ci(p, n): se = math.sqrt(p*(1-p)/n); return p-1.96*se, p+1.96*se

# concept parsing
def items(s):
    return set(s.split(';')) if isinstance(s, str) else set()
df['concept_set'] = df.concepts.map(items)
df['skill_set'] = df.skills.map(items)
df['ai_concept'] = df.concept_set.map(lambda s: any(i.startswith('AI::') for i in s))
df['ai_concept_tech'] = df.concept_set.map(lambda s: 'AI::AI tech term' in s or 'AI::AI Specific tool' in s)
df['any_ai_match'] = df.ai_matches.fillna(0) > 0
for c in ['ai_score', 'ai_score_v2', 'ai_strict_score', 'ai_lenient_score']:
    df[c+'_0'] = df[c].fillna(0)
df['strict_pos'] = df.ai_strict_score_0 > 0
df['lenient_pos'] = df.ai_lenient_score_0 > 0

# 1. AI by year
rows = []
for g, d in groups(df):
    n = len(d); r = {'group': g, 'ads': n}
    for flag in ['any_ai_match', 'strict_pos', 'lenient_pos', 'ai_concept', 'ai_concept_tech']:
        p = d[flag].mean(); lo, hi = ci(p, n)
        r[f'share_{flag}'] = round(p, 4); r[f'{flag}_ci_low'] = round(max(lo, 0), 4); r[f'{flag}_ci_high'] = round(hi, 4)
    for c in ['ai_score', 'ai_score_v2', 'ai_strict_score', 'ai_lenient_score']:
        r[f'mean_{c}_all_ads'] = round(d[c+'_0'].mean(), 5)
        r[f'mean_{c}_matched_ads'] = round(d[c].mean(), 5)
    r['mean_ai_matches_matched'] = round(d.ai_matches.mean(), 2)
    rows.append(r)
ai = pd.DataFrame(rows)
ai.insert(1, 'coding_regime', ai.group.map(lambda g: 'post Jan-2024 coding' if g in ('2024','2025') else ('mixed' if g=='post_2023_25' else 'pre Jan-2024 coding')))
ai.to_csv(f'{out}/ai_scores_by_year.csv', index=False)

# two-proportion z tests pre vs post
def ztest(flag):
    a = df[df.period == 'pre_2020_22'][flag]; b = df[df.period == 'post_2023_25'][flag]
    p1, p2, n1, n2 = a.mean(), b.mean(), len(a), len(b); p = (a.sum()+b.sum())/(n1+n2)
    z = (p2-p1)/math.sqrt(p*(1-p)*(1/n1+1/n2)) if 0 < p < 1 else float('nan')
    return p1, p2, z
tests = pd.DataFrame([dict(flag=f, pre=round(t[0],4), post=round(t[1],4), z=round(t[2],2)) for f in ['any_ai_match','strict_pos','lenient_pos','ai_concept','ai_concept_tech','wfh','proflicenses','yesunion'] for t in [ztest(f)]])
tests.to_csv(f'{out}/pre_post_tests.csv', index=False)

# share tables for sets
def share_table(col, name, min_share=0.0, label_fn=None):
    cnt = {}
    for g, d in groups(df):
        c = collections.Counter(); [c.update(s) for s in d[col]]
        cnt[g] = {k: v/len(d) for k, v in c.items()}
    t = pd.DataFrame(cnt).fillna(0)
    t.index.name = name
    t['change_2022_2025_pp'] = (t['2025'] - t['2022'])*100
    t['change_pre_post_pp'] = (t['post_2023_25'] - t['pre_2020_22'])*100
    t['ratio_post_pre'] = (t['post_2023_25'] / t['pre_2020_22'].replace(0, np.nan))
    t['change_2022_2023_pp'] = (t['2023'] - t['2022'])*100
    t['change_2023_2024_pp'] = (t['2024'] - t['2023'])*100
    t['change_2024_2025_pp'] = (t['2025'] - t['2024'])*100
    # Jan 2024 coding change: flag items whose 2023->2024 jump is 5pp+ and bigger than the 2020-2023 yearly swings
    pre_sw = (t[['2020','2021','2022','2023']].diff(axis=1).abs().max(axis=1))*100
    t['coding_break_flag'] = (t['change_2023_2024_pp'].abs() >= 5) & (t['change_2023_2024_pp'].abs() > 2*pre_sw)
    t = t[(t['pre_2020_22'] >= min_share) | (t['post_2023_25'] >= min_share)]
    if label_fn: t.insert(0, 'label', [label_fn(i) for i in t.index])
    t = t.sort_values('post_2023_25', ascending=False)
    return t.round(4)
ESCO_TOP = {'S1':'communication, collaboration and creativity','S2':'information skills','S3':'assisting and caring','S4':'management skills','S5':'working with computers','S6':'handling and moving','S7':'constructing','S8':'working with machinery and specialised equipment','T1':'core skills','T2':'thinking skills','T3':'self-management skills','T4':'social and communication skills','T5':'physical and manual skills','T6':'life skills'}
sk = share_table('skill_set', 'skill_code', 0, lambda c: 'ESCO group (unverified): ' + ESCO_TOP.get(c.split('.')[0], '?'))
sk.to_csv(f'{out}/skills_share_by_year.csv')
co = share_table('concept_set', 'concept', 0.01)
co.to_csv(f'{out}/concepts_share_by_year.csv')
df['tech_set'] = df.concept_set.map(lambda s: {i.split('::')[1] for i in s if i.startswith('technology::')})
te = share_table('tech_set', 'technology', 0)
te.to_csv(f'{out}/technology_share_by_year.csv')
# rising/falling summaries (items with >=2% share in 2022 or 2025)
rf = []
for kind, t in [('skill', sk), ('concept', co), ('technology', te)]:
    base = t[(t['2022'] >= 0.02) | (t['2025'] >= 0.02)]
    clean = base[~base.coding_break_flag]
    for comp, col in [('2022_to_2025_excl_break_items', 'change_2022_2025_pp'), ('2022_to_2023_same_coding', 'change_2022_2023_pp'), ('2024_to_2025_same_coding', 'change_2024_2025_pp')]:
        src_t = clean if comp.startswith('2022_to_2025') else base
        srt = src_t.sort_values(col)
        for direction, part in [('fell', srt[srt[col] < 0].head(5)), ('rose', srt[srt[col] > 0].tail(5)[::-1])]:
            for item, r in part.iterrows():
                rf.append(dict(kind=kind, comparison=comp, direction=direction, item=item, label=r.get('label', ''), share_2022=r['2022'], share_2023=r['2023'], share_2024=r['2024'], share_2025=r['2025'], change_pp=round(r[col], 2)))
    for item, r in base[base.coding_break_flag].iterrows():
        rf.append(dict(kind=kind, comparison='jumped_at_jan_2024_coding_change', direction='', item=item, label=r.get('label',''), share_2022=r['2022'], share_2023=r['2023'], share_2024=r['2024'], share_2025=r['2025'], change_pp=round(r['change_2023_2024_pp'],2)))
pd.DataFrame(rf).to_csv(f'{out}/rising_falling_summary.csv', index=False)

# AI-related concepts/technologies
AI_TECH = ['Data mining software', 'Expert system software', 'Voice recognition software', 'Business intelligence and data analysis software', 'Analytical or scientific software', 'Object or component oriented development software', 'Development environment software', 'Data base management system software', 'Cloud-based data access and sharing software', 'Information retrieval or search software']
df['ai_set'] = df.apply(lambda r: {i for i in r.concept_set if i.startswith('AI::')} | {'technology::'+t for t in r.tech_set if t in AI_TECH}, axis=1)
air = share_table('ai_set', 'ai_related_concept', 0)
air.to_csv(f'{out}/ai_related_concepts_by_year.csv')

# SOC major groups
SOC = {'11':'Management','13':'Business and financial operations','15':'Computer and mathematical','17':'Architecture and engineering','19':'Life, physical and social science','21':'Community and social service','23':'Legal','25':'Educational instruction and library','27':'Arts, design, entertainment, sports and media','29':'Healthcare practitioners and technical','31':'Healthcare support','33':'Protective service','35':'Food preparation and serving','37':'Building and grounds cleaning and maintenance','39':'Personal care and service','41':'Sales','43':'Office and administrative support','45':'Farming, fishing and forestry','47':'Construction and extraction','49':'Installation, maintenance and repair','51':'Production','53':'Transportation and material moving','55':'Military specific'}
df['soc2'] = df.title_code.str[:2]
mix = {g: d.soc2.value_counts(normalize=True) for g, d in groups(df)}
mix = pd.DataFrame(mix).fillna(0); mix.index.name = 'soc2'
mix['change_2022_2025_pp'] = (mix['2025']-mix['2022'])*100
mix['change_2023_2024_pp'] = (mix['2024']-mix['2023'])*100
mix['change_pre_post_pp'] = (mix['post_2023_25']-mix['pre_2020_22'])*100
mix.insert(0, 'group', [SOC.get(i, '?') for i in mix.index])
mix.sort_values('post_2023_25', ascending=False).round(4).to_csv(f'{out}/soc_major_group_mix.csv')
# AI share by SOC group, pre vs post
a = df.groupby(['soc2','period']).agg(ads=('any_ai_match','size'), any_ai_match=('any_ai_match','mean'), lenient_pos=('lenient_pos','mean'), strict_pos=('strict_pos','mean'), ai_concept_tech=('ai_concept_tech','mean'), mean_ai_score_v2_all=('ai_score_v2_0','mean')).unstack('period')
a.columns = [f'{m}_{p}' for m, p in a.columns]
a.insert(0, 'group', [SOC.get(i, '?') for i in a.index])
a.round(4).to_csv(f'{out}/ai_by_soc_group.csv')

# wages (annual only)
def num(s): return pd.to_numeric(s.astype(str).str.replace(',', '').str.replace('$', ''), errors='coerce')
df['wmin'] = num(df.wage_min); df['wmax'] = num(df.wage_max)
ann = df[(df.wage_freq == 'annually') & df.wmin.between(10000, 500000)].copy()
ann['wmid'] = np.where(ann.wmax.between(10000, 600000), (ann.wmin+ann.wmax)/2, ann.wmin)
w = pd.DataFrame([{'group': g, 'ads_with_annual_wage': len(d), 'share_of_sample': round(len(d)/len(df[df.year==int(g)]) if g.isdigit() else len(d)/len(df[df.period==g]),3), 'median_wage_min': d.wmin.median(), 'median_wage_mid': d.wmid.median()} for g, d in groups(ann)])
w.to_csv(f'{out}/wages_by_year.csv', index=False)

# flags
fl = ['wfh', 'proflicenses', 'yesunion', 'driverslicense', 'CitizenshipReq', 'WorkAuthReq', 'GovContract']
pd.DataFrame([{'group': g, 'ads': len(d), **{f'share_{f}': round(d[f].mean(), 4) for f in fl}} for g, d in groups(df)]).to_csv(f'{out}/job_conditions_by_year.csv', index=False)

# BLS exposure join
bls = pd.read_csv(blsf)[['code', 'exp_cat']]
df['soc7'] = df.title_code.str[:7]
j = df.merge(bls, left_on='soc7', right_on='code', how='left')
j['exp_cat'] = j.exp_cat.fillna('No BLS match')
order = ['Low', 'Moderate', 'High', 'Very high', 'No BLS match']
bm = pd.DataFrame({g: d.exp_cat.value_counts(normalize=True) for g, d in groups(j)}).reindex(order).fillna(0)
bm.index.name = 'bls_exposure'
bm['change_2022_2025_pp'] = (bm['2025']-bm['2022'])*100
bm['change_pre_post_pp'] = (bm['post_2023_25']-bm['pre_2020_22'])*100
bm.round(4).to_csv(f'{out}/bls_exposure_mix.csv')
b2 = j.groupby(['exp_cat','period']).agg(ads=('any_ai_match','size'), any_ai_match=('any_ai_match','mean'), lenient_pos=('lenient_pos','mean'), ai_concept_tech=('ai_concept_tech','mean'), mean_ai_score_v2_all=('ai_score_v2_0','mean')).unstack('period')
b2.columns = [f'{m}_{p}' for m, p in b2.columns]
b2.reindex(order).round(4).to_csv(f'{out}/ai_by_bls_exposure.csv')
# monthly AI series for checking timing
mo = df.groupby(['year','month']).agg(any_ai_match=('any_ai_match','mean'), lenient_pos=('lenient_pos','mean'), ai_concept_tech=('ai_concept_tech','mean'), mean_ai_score_v2_all=('ai_score_v2_0','mean')).round(4)
mo.to_csv(f'{out}/ai_monthly.csv')
print('bls match rate', (j.exp_cat != 'No BLS match').mean())
