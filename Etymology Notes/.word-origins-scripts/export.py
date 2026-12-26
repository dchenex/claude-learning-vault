from build import *
from wordfreq import zipf_frequency as zf
GL={}
for x in open('gloss.txt').read().strip().split('|'):
    a,b=x.split(' ',1);GL['*'+a]=b;GL['*'+a+'-']=b
for r,v in json.load(open('dl/rd/rootdict-main/data/en/roots.en.json')).items():
    if r[0]=='*':GL[r]=v['gloss']
AB=[(r'\bOE\.','Middle English'),(r'\bAS\.','Old English'),(r'\bOF\.','Old French'),(r'\bOHG\.','Old High German'),(r'\bMHG\.','Middle High German'),(r'\bLG\.','Low German'),(r'\bLL\.','Late Latin'),(r'\bNL\.','New Latin'),(r'\bOS\.','Old Saxon'),(r'\bOD\.','Old Dutch'),(r'\bOFries\.','Old Frisian'),(r'\bIcel\.','Icelandic'),(r'\bGoth\.','Gothic'),(r'\bSkr\.','Sanskrit'),(r'\bGr\.','Greek'),(r'\bDan\.','Danish'),(r'\bSw\.','Swedish'),(r'\bRuss\.','Russian'),(r'\bLith\.','Lithuanian'),(r'\bPg\.','Portuguese'),(r'\bPr\.','Provençal'),(r'\bSp\.','Spanish'),(r'\bIt\.','Italian'),(r'\bIr\.','Irish'),(r'\bGael\.','Scottish Gaelic'),(r'\bAr\.','Arabic'),(r'\bPer\.','Persian'),(r'\bTurk\.','Turkish'),(r'\bHind\.','Hindi'),(r'\bHeb\.','Hebrew'),(r'\bScand\.','Scandinavian'),(r'\bProv\.','dialect'),(r'\bprob\.','probably'),(r'\bperh\.','perhaps'),(r'\borig\.','originally'),(r'\bcf\.','compare'),(r'\bCf\.','Compare'),(r'\bfr\.','from'),(r'\bFr\.','From'),(r'\bp\. ?p\.','past participle'),(r'\bp\. ?pr\.','present participle'),(r'\bdim\.','diminutive'),(r'\bequiv\.','equivalent'),(r'\bL\.','Latin'),(r'\bF\.','French'),(r'\bG\.','German'),(r'\bD\.','Dutch'),(r'\bW\.','Welsh'),(r'\bE\.','English')]
DI={'thorn':'þ','eth':'ð','ae':'æ','AE':'Æ','oe':'œ','root':'','aum':'ä','uum':'ü','oum':'ö','eum':'ë','ium':'ï','aring':'å','adeg':'å','imac':'ī','amac':'ā'}
import unicodedata as U
CM={'=':'\u0304','`':'\u0300',"'":'\u0301','^':'\u0302','"':'\u0308','~':'\u0303',',':'\u0327','.':'\u0323','u':'\u0306'}
def dec(t):
    t=re.sub(r'\s*\[root\]\s*\d*\.?','',t)
    t=re.sub(r"\[([=`'^\"~,.])(ae|oe|[A-Za-z])\]",lambda m:U.normalize('NFC',({'ae':'æ','oe':'œ'}.get(m[2],m[2]))+CM[m[1]]),t)
    t=re.sub(r"\[([A-Za-z])([=`'^\"~,.])\]",lambda m:U.normalize('NFC',m[1]+CM[m[2]]),t)
    t=re.sub(r'\[(\w+)\]',lambda m:DI.get(m[1],m[1]),t).replace('ae]','æ')
    t=t.replace('{','').replace('}','').replace('[','').replace(']','')
    for a,b in AB:t=re.sub(a,b,t)
    t=re.sub(r'\s*\?{2,}\.?','',t)  # cleangk
    t=re.sub(r"(?<=Greek )['`]?[a-z`^~'*,]+",lambda m:re.sub(r"[`^~'*]",'',m[0]),t)
    t=re.sub(r'compareF\.','compare French',t)
    return re.sub(r'\s+',' ',t).strip()
W=words(20000);out=[];cnt={}
SRC={}
for i,w in enumerate(W):
    r=res(w)
    if not r:continue
    s=r['seq'];b=r['base'];f=[]
    # forms: first form per language in the chain
    for x in s:
        y=next((q for a,q in r['forms'] if a==x),'')
        f.append(y if not y.startswith('-') else '')
    # fill an empty first form from Webster's when it names one
    g0=G.get(w) or G.get(b or '') or []
    if g0 and not f[0]:
        nm={'oe':'AS','fr':'OF|F','la':'L|LL|NL','on':'Icel','nl':'D|LG|OD','it':'It','es':'Sp|Pg','de':'G'}.get(s[0])
        m=nm and re.search(r"\b(?:"+nm+r")\. ([^\s,;:.?()]{2,})",g0[0].split('kin to')[0])
        if m:
            q=dec(m[1])
            if q.islower() and q.isalpha() and q not in('and','or','from','fr','word','origin','of','also','the'):f[0]=q
    me=next((q for a,q in r['forms'] if a=='me'),'')
    rootv=''
    for q in (w,b):
        if q and q in RC:
            root,ch=RC[q][0]
            fam={FULL.get(l) for l,_ in ch}
            if s[0] in fam and root in GL and len(RC[q])==1:rootv=root;break
    e=''
    for q in (w,b):
        if q and G.get(q):
            g=gc(q)
            if g and [x for x in g[0] if x!='me'][:1]==s[:1] or (g and set(g[0])&set(s)):
                e=dec(g[1]);e=e[:330]+('…' if len(e)>330 else '');break
    n=r['src']; ag=len({x for x in r.get('votes',[])})<=1 and len(r.get('votes',[]))>1
    out.append([w,'.'.join(s),'|'.join(f) if any(f) else '',me,b or '',rootv,e,2 if n=='hand' or ag else 1])
def share(k):
    c=collections.Counter(o[1].split('.')[0] for o in out[:k]);return {a:round(100*b/k,1) for a,b in c.most_common()}
S={'100':share(100),'1000':share(1000),'all':share(len(out)),'n':len(out)}
print(json.dumps(S));print(sum(1 for o in out if o[5]),sum(1 for o in out if o[6]),sum(1 for o in out if o[2]))
json.dump({'share':S,'roots':{k:v for k,v in GL.items() if any(o[5]==k for o in out)},'words':out},open('page/words.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('page/words.json'))
D2={o[0]:o for o in out}
for w in 'three water nation justice beef people coffee sky they algebra window mother government science dangerous night poison philosophy hazard'.split():print(D2.get(w))

open('page/words.js','w').write('window.WORDS='+open('page/words.json').read()+';')

# HOMONYM roots: several unrelated roots share the spelling, so the gloss and "relatives" would mislead
HOMONYM={'*wer-','*gel-','*ser-','*wel-','*bʰel-','*ḱer-','*ker-','*gʰer-','*(s)ker-','*(s)kel-'}
d=json.load(open('page/words.json'))
for w in d['words']:
    if w[5] in HOMONYM:w[5]=''
    if 'κυβερνισμός' in w[2]:w[2]='gouvernement|gubernare|kybernan'
s=json.dumps(d,ensure_ascii=False,separators=(',',':'));open('page/words.json','w').write(s);open('page/words.js','w').write('window.WORDS='+s+';')
