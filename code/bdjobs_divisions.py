"""Map each Bdjobs ad to one of Bangladesh's eight divisions from its location field (version 1.1).
Usage (from the repo root): python code/bdjobs_divisions.py
Districts are matched by name, and common Dhaka city areas and upazila towns by a hand-made list.
Ads naming places in two or more divisions, "Anywhere in Bangladesh", abroad or no place are kept as separate groups.
The mapping is approximate: a few place names (such as Sherpur or Kaliganj) exist in more than one division.
Writes data/bdjobs/bdjobs_ads_by_division.csv."""
import re, sys, pandas as pd
DIV = {
'Barishal':['mathbaria','swarupkathi','dumki','barishal','barisal','barguna','bhola','jhalokati','jhalakathi','patuakhali','pirojpur'],
'Chattogram':['chattogram','chittagong','bandarban','brahmanbaria','chandpur','cumilla','comilla','cox','feni','khagrachhari','khagrachari','lakshmipur','laxmipur','noakhali','rangamati'],
'Dhaka':['dhaka','faridpur','gazipur','gopalganj','kishoreganj','kishorganj','madaripur','manikganj','munshiganj','narayanganj','narsingdi','rajbari','shariatpur','tangail'],
'Khulna':['khulna','bagerhat','chuadanga','jashore','jessore','jhenaidah','kushtia','magura','meherpur','narail','satkhira'],
'Mymensingh':['mymensingh','jamalpur','netrokona','netrakona','sherpur'],
'Rajshahi':['rajshahi','bogura','bogra','joypurhat','naogaon','natore','chapai','nawabganj','pabna','sirajganj'],
'Rangpur':['rangpur','dinajpur','gaibandha','kurigram','lalmonirhat','nilphamari','panchagarh','thakurgaon','saidpur'],
'Sylhet':['sylhet','habiganj','moulvibazar','maulvibazar','sunamganj','sreemangal','srimangal'],
}
# Dhaka metro areas and Dhaka-division towns that are not district names
DHAKA_AREAS = ['moghbazaar', 'ecb chottor', 'bosila', 'amin bazar', 'sayedabad', 'jurain', 'shaymoli', 'adamjee', 'pirerbag', 'malibag', 'sirajdikhan', 'shahjahanpur', 'postagola', 'keranigonj', 'naria', 'sher-e-bangla', 'nilkhet', 'kamlapur', 'kalshi', 'luxmibazar', 'shegunbagicha', 'siddirganj', 'bangsal', 'sakhipur', 'uttar khan', 'nobinagor', 'kalachandpur', 'nikli'] + ['banani','uttara','gulshan','savar','dhanmondi','ashulia','tongi','mirpur','mohammadpur','kaliakair','tejgaon','mohakhali',
 'basundhara','bashundhara','sreepur','motijheel','badda','nikunja','bhaluka_x','dohs','rupganj','banasree','purana paltan','paltan','shyamoli',
 'baridhara','kawran','karwan','banglamotor','vatara','keraniganj','demra','jatrabari','khilgaon','rampura','malibagh','moghbazar','mogbazar',
 'shantinagar','farmgate','panthapath','kalabagan','lalbagh','wari','old dhaka','sadarghat','kamrangirchar','agargaon','shewrapara','kafrul',
 'cantonment','airport','khilkhet','uttarkhan','dakshinkhan','tejturi','segunbagicha','elephant road','new market','azimpur','hazaribagh',
 'mugda','sabujbag','shahbag','ramna','kakrail','bijoy nagar','bijoynagar','topkhana','dilkusha','gulistan','bangshal','chawkbazar','postogola',
 'shyampur','kadamtali','madhabdi','dhamrai','nawabganj_x','dohar','bhulta','kanchpur','siddhirganj','fatullah','araihazar','sonargaon',
 'joydebpur','konabari','kashimpur','mouchak','zirani','bhawal','kapasia','kaliganj','tarabo','pubail','aminbazar','hemayetpur','nabinagar',
 'zirabo','baipail','dhour','abdullahpur','turag','pallabi','kazipara','shewrapara','banashree','aftabnagar','kuril','bawnia','tongi',
 'mirpur dohs','niketan','lalmatia','adabor','shekhertek','kallyanpur','gabtoli','darussalam','tejkunipara','green road','hatirpool','eskaton',
 'katabon','bashabo','basabo','manda','meradia','gendaria','sutrapur','kotwali','narinda','tikatuli','arambagh','fakirapool','naya paltan',
 'shiddheshwari','siddheswari','mogbazar','rajarbagh','khilgaon','goran','merul','badda','beraid','satarkul','bhatara','nadda','notun bazar',
 'jamuna future park','progoti sarani','kuratoli','nikunja','ashkona','dakshinkhan','uttara epz_x','bhaluka']
# Mymensingh-division towns
MYM = ['dhobaura', 'haluaghat'] + ['bhaluka','trishal','muktagacha','gafargaon','phulpur','valuka']
CTG = ['hatiya', 'kepz', 'korean export', 'nangalkot', 'bayazid', 'debidwar', 'chandina'] + ['ukhia','teknaf','mirsharai','sitakunda','patiya','hathazari','anwara','boalkhali','raozan','agrabad','halishahar','pahartali','patenga',
 'bayezid','khulshi','nasirabad','gec','chawkbazar ctg','karnaphuli','sandwip','rangunia','fatikchhari','chakaria','maheshkhali','feni sadar',
 'begumganj','chowmuhani','laksam','daudkandi','chauddagram','muradnagar','kasba','ashuganj','bhairab_x','kalurghat','muradpur','oxygen','eidgah','ctg']
KHU = ['gangni', 'sonadanga', 'morrelganj'] + ['mongla','benapole','noapara','abhaynagar','jhikargachha','keshabpur','kotchandpur']
RAJ = ['dupchanchia', 'tarash', 'chatmohar', 'shahzadpur'] + ['ishwardi','ishurdi','shahjadpur','ullapara','bera','santhia','sherpur bogura_x','puthia','godagari','paba']
RNG = ['taraganj'] + ['uttara epz','syedpur','birganj','parbatipur','phulbari','hakimpur','hili','domar','jaldhaka','pirganj','badarganj','mithapukur']
SYL = ['chhatak'] + ['beanibazar','golapganj','fenchuganj','jaintiapur','kulaura','chunarughat','madhabpur','bahubal']
DHK2 = ['bhairab','bajitpur','kuliarchar','sreenagar','lohajang','gazaria','tongibari','bhanga','boalmari','tungipara','kotalipara','goalanda',
 'mirzapur','ghatail','madhupur','elenga','gopalpur','belabo','monohardi','palash','shibpur','raipura','singair','saturia','shibalaya']
ABROAD = ['saudi','dubai','uae','qatar','oman','kuwait','malaysia','singapore','japan','korea','usa','united states','uk','united kingdom','canada',
 'australia','india','china','italy','romania','poland','maldives','bahrain','jordan','abroad','overseas','europe','germany','hong kong','thailand','vietnam','cambodia','iraq','libya','turkey','russia','sri lanka','nepal','bhutan','brunei','mauritius','croatia','serbia','hungary']

def part_div(p):
    t = p.lower().replace('`', "'").strip()
    if not t: return None
    if 'anywhere' in t: return 'Anywhere in Bangladesh'
    if 'not specified' in t: return 'Not specified'
    if 'uttara epz' in t or 'nilphamari' in t: return 'Rangpur'
    for a in ABROAD:
        if re.search(r'\b'+re.escape(a)+r'\b', t): return 'Abroad'
    for div, words in DIV.items():
        for w in words:
            if re.search(r'\b'+re.escape(w), t): return div
    for lst, div in ((MYM,'Mymensingh'),(CTG,'Chattogram'),(KHU,'Khulna'),(RAJ,'Rajshahi'),(RNG,'Rangpur'),(SYL,'Sylhet'),(DHK2,'Dhaka'),(DHAKA_AREAS,'Dhaka')):
        for w in lst:
            if w.endswith('_x'): continue
            if re.search(r'\b'+re.escape(w), t): return div
    return None

def ad_div(loc):
    if pd.isna(loc) or not str(loc).strip(): return 'Not specified'
    parts = [p for p in re.split(r'[,;/]| and ', str(loc)) if p.strip()]
    divs = {part_div(p) for p in parts}
    unknown = None in divs
    divs.discard(None)
    real = {d for d in divs if d not in ('Anywhere in Bangladesh','Not specified','Abroad')}
    if len(real) > 1: return 'More than one division'
    if len(real) == 1: return real.pop()
    if divs: return sorted(divs)[0]
    return 'Unmapped'

if __name__ == "__main__":
    ads = pd.read_csv("data/bdjobs/bdjobs_unique_ads.csv", low_memory=False)
    ads["division"] = ads["location"].map(ad_div)
    counts = ads["division"].value_counts()
    lfs = pd.read_csv("data/bd_lfs/lfs_unemployment_division_2024.csv")
    lfs = lfs[lfs.division != "Total"].set_index("division")
    divs = list(lfs.index)
    one = counts.reindex(divs).fillna(0).astype(int)
    out = pd.DataFrame({
        "division": divs,
        "ads_one_division": one.values,
        "pct_of_ads_naming_one_division": (one / one.sum() * 100).round(1).values,
        "unemployed_2024_thousand": lfs["unemployed_total_thousand"].values,
        "pct_of_unemployed_2024": (lfs["unemployed_total_thousand"] / lfs["unemployed_total_thousand"].sum() * 100).round(1).values,
    })
    other = counts.drop(labels=divs, errors="ignore")
    for k, v in other.items():
        out.loc[len(out)] = [k, int(v), None, None, None]
    out.to_csv("data/bdjobs/bdjobs_ads_by_division.csv", index=False)
    print(out.to_string(index=False))
    print("ads naming exactly one division:", int(one.sum()), "of", len(ads))
