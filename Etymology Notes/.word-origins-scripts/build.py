import json,re,gzip,collections,sys
from wordfreq import top_n_list
sys.setrecursionlimit(9999)
D=json.load(open('dl/ety/ety/data/etymologies.json'))
RC={}
for root,ws in json.load(open('dl/rd/rootdict-main/data/word_chains.json')).items():
    for w,ch in ws.items(): RC.setdefault(w,[]).append((root,[(x['l'],x['f']) for x in ch]))
# --- GCIDE etymology brackets
raw=gzip.open('dl/gc/usr/share/dictd/gcide.dict.dz').read().decode('utf8','replace').split('\n')
G=collections.defaultdict(list);i=0
hd=re.compile(r"^([A-Z][A-Za-z'\-]*) \\")
while i<len(raw):
    m=hd.match(raw[i])
    if m:
        blk=[]
        for j in range(i,min(i+22,len(raw))):
            l=raw[j].strip()
            if j>i and (re.match(r'^1\.',l) or l=='' ):break
            blk.append(l)
        t=' '.join(blk)
        # last top-level bracket holding an etymology
        cand=[];dep=0;st=0
        for k,c in enumerate(t):
            if c=='[':
                if dep==0:st=k
                dep+=1
            elif c==']' and dep:
                dep-=1
                if dep==0:cand.append(t[st+1:k])
        cand=[c for c in cand if len(c)>6 and re.search(r'\b(OE|AS|F|OF|L|Gr|Icel|D|G|It|Sp|Pg|Ar|See|From|Skr|LL|LG|fr|Dan|Sw|Scand|Ir|Gael|W|Per|Turk|Hind|Heb|NL|Prob|Perh|Cf)\b',c) and not re.match(r'(imp|Compar|p\. ?p|Written|pl)\b',c)]
        if cand:G[m[1].lower()].append(cand[-1])
    i+=1
print('gcide',len(G),file=sys.stderr)
ISO={'ang':'oe','enm':'me','fra':'fr','frm':'fr','fro':'fr','xno':'fr','frk':'other','lat':'la','grc':'gr','ell':'gr','non':'on','isl':'on','dan':'on','swe':'on','nor':'on','nob':'on','nld':'nl','dum':'nl','odt':'nl','gml':'nl','nds':'nl','deu':'de','goh':'de','gmh':'de','ita':'it','spa':'es','por':'es','osp':'es','gle':'ce','gla':'ce','cym':'ce','sga':'ce','ara':'ar','jpn':'ja','hin':'in','san':'in','urd':'in','tam':'in','fas':'fa','pes':'fa','tur':'tu','heb':'he','rus':'ru','sco':'oe','yid':'yi','ces':'other'}
FULL={'Middle English':'me','Old English':'oe','Old French':'fr','Middle French':'fr','French':'fr','Anglo-Norman':'fr','Old Northern French':'fr','Latin':'la','Medieval Latin':'la','Late Latin':'la','Vulgar Latin':'la','New Latin':'la','Ecclesiastical Latin':'la','Ancient Greek':'gr','Koine Greek':'gr','Old Norse':'on','Dutch':'nl','Middle Dutch':'nl','Middle Low German':'nl','Low German':'nl','German':'de','Italian':'it','Spanish':'es','Portuguese':'es','Arabic':'ar','Sanskrit':'in','Hindi':'in','Proto-West Germanic':'gem','Proto-Germanic':'gem'}
TOK=[('AS','oe'),('OE','me'),('ME','me'),('OF','fr'),('F','fr'),('LL','la'),('NL','la'),('L','la'),('Gr','gr'),('Icel','on'),('Dan','on'),('Sw','on'),('Scand','on'),('Norw','on'),('OD','nl'),('D','nl'),('LG','nl'),('OLG','nl'),('G','de'),('OHG','de'),('It','it'),('Sp','es'),('Pg','es'),('Ar','ar'),('Ir','ce'),('Gael','ce'),('W','ce'),('Celt','ce'),('Per','fa'),('Pers','fa'),('Turk','tu'),('Hind','in'),('Skr','in'),('Heb','he'),('Russ','ru'),('Malay','ml'),('Jap','ja'),('Chin','zh')]
TD=dict(TOK)
def gc(w,depth=0):
    for e in G.get(w,[])[:3]:
        head=re.split(r'[;,.]? ?\b(?:akin to|Akin to|cf\.|Cf\.|perh\. akin|prob\. akin|orig\. the same|the same word)\b',e)[0]
        seq=[]
        for m in re.finditer(r'(?<![A-Za-z\'])([A-Z][A-Za-z]{0,5})\.?(?= )',head):
            c=TD.get(m[1])
            if c and (not seq or seq[-1]!=c):seq.append(c)
        if seq==['me'] :seq=[]
        s=[x for x in seq if x!='me']
        if 'in' in s[1:]:s=s[:s.index('in',1)]
        for z,nm in(('gr','Gr'),('de','G'),('nl','D|LG|OD'),('es','Sp|Pg'),('ce','W|Ir|Gael|Celt')):
            if z in s[1:] and not re.search(r'(?:fr\.|from|,)\s+(?:'+nm+r')\.',head):s=s[:s.index(z,1)]
        if s and s[0]=='la' and re.match(r'(It|Sp|Pg)\. ',head):s=[{'It':'it'}.get(head[:2],'es')]+s
        if s:return s,e
        m=re.search(r'(?:See|From|Fr\.|fr\.)\s+\{([A-Za-z\-]+)\}',e) or (re.search(r'\{([A-Za-z\-]+)\}',e) if depth==0 else None)
        if m and depth<3 and m[1].lower()!=w:
            r=gc(m[1].lower(),depth+1)
            if r:return r[0],e
    return None
def dd(s):
    o=[]
    for x in s:
        if x and (not o or o[-1]!=x):o.append(x)
    return o
def wk(l,w,seen=()):
    """follow Wiktionary links; returns list of (lang,word)"""
    if (l,w) in seen or len(seen)>7:return []
    r=[(v,k) for x in (D.get(l,{}).get(w) or []) for k,v in x.items() if (v,k)!=(l,w)]
    r=[x for x in r if x[0]!='eng'] or r
    if not r:return []
    best=[]
    pr=[x for x in r if x[0]=='ang'] or [x for x in r if x[0]=='enm'] or r
    for v,k in pr:
        if v=='eng':continue
        c=[(v,k)]+wk(v,k,seen+((l,w),))
        if len(c)>len(best):best=c
    return best
PARTS=lambda w:[k for x in (D.get('eng',{}).get(w) or []) for k,v in x.items() if v=='eng' and k!=w]
SUF=[('ies','y'),('ied','y'),('ily','y'),('iness','y'),('iest','y'),('ier','y'),('ing','e'),('ing',''),('ings',''),('ed','e'),('ed',''),('es',''),('s',''),('ly',''),('ness',''),('er','e'),('er',''),('ers','e'),('ers',''),('est',''),('less',''),('ful',''),('fully',''),('ship',''),('y',''),('ity',''),('ity','e'),('al',''),('ally',''),('ment',''),('ments',''),('able',''),('able','e'),('ation','e'),('ism',''),('ist',''),('ists','')]
VOC=set(w for w in D['eng'] if w.islower())|set(G)
from wordfreq import zipf_frequency as zf
CAP=set(l.strip() for l in open('/usr/share/dict/american-english-large'))
def stems(w):
    return sorted({c for c in _st(w) if zf(c,'en')>2.6 and c!=w and c not in('stat','lin','doe','discus','gam','bas','not')},key=lambda c:-zf(c,'en'))
def _st(w):
    for s,r in SUF:
        if w.endswith(s) and len(w)-len(s)>=2:
            b=w[:-len(s)]
            for c in (b+r,)+((b[:-1],) if len(b)>3 and b[-1]==b[-2] and s in('ing','ed','er','ers','est','ings') else ()):
                if len(c)>=3 and c in VOC:yield c
# hand-checked entries: word -> (chain codes, forms text)
exec(open('hand.py').read())
def res(w,depth=0):
    r=_res(w,depth)
    return clean(r) if r else r
KEEP={'oe':{'la','gr','he'},'fr':{'la','gr','ar','it','es','fa','in','he','ce','tu','de','nl'},'la':{'gr','ar','he','fa','in'},'it':{'la','gr','ar','fa','de'},'es':{'la','gr','ar','fa','in','na'},'gr':{'he','fa'},'nl':{'zh','ml','fr','it','ar','tu','la'},'de':{'la','gr','it','fr'},'ar':{'fa','in','gr'},'on':set()}
ORD=['fr','it','es','la','gr','tu','ar','he','fa','in','ce','na','zh','ml','de','nl']
def clean(r):
    q=[x for x in r['seq'] if x not in('me','gem')]
    if not q:return None
    if q[0]=='other' and len(q)>1:q=q[1:]
    if r['src']!='hand' and q[0] in KEEP:
        o=[q[0]]
        for x in q[1:]:
            if x in KEEP[q[0]] and x not in o:o.append(x)
            else:break
        q=o
    return dict(r,seq=q)
def _res(w,depth=0):
    if w in HAND:
        v=HAND[w]
        if v.startswith('='):
            r=res(v[1:],depth+1); return r and dict(r,base=v[1:])
        p=[x.split(':',1) for x in v.split(' < ')]
        return dict(seq=[a for a,b in p],forms=[(a,b) for a,b in p],src='hand',base=None)
    ch=wk('eng',w);seq=dd([ISO.get(a,'gem' if a in('gem','gmw') else 'other') for a,b in ch]);s=[x for x in seq if x not in('me',)]
    rc=[c for _,c in RC.get(w,[])]
    rs=[dd([FULL.get(l) for l,f in c if FULL.get(l)]) for c in rc]
    g=gc(w)
    def L(s):return next((x for x in s if x not in('me','gem')),None)
    out=None
    if L(s):out=dict(seq=s,forms=[(ISO.get(a,a),b) for a,b in ch],src='wikt')
    elif rs and any(L(x) for x in rs):
        k=max(range(len(rs)),key=lambda k:len(rs[k]) if L(rs[k]) else -1);out=dict(seq=[x for x in rs[k] if x!='me'],forms=[(FULL.get(l,l),f) for l,f in rc[k] if FULL.get(l) and FULL[l]!='gem'],src='root')
    if g and (out is None):out=dict(seq=g[0],forms=[],src='gcide')
    if out:
        out['base']=None
        if out['src']!='hand' and g and L(out['seq'])in('fr','la','it','oe','on') and L(g[0]) in('fr','la','oe','on','nl') and L(g[0])!=L(out['seq']):
            vv=[x for x in (L(s),*(L(x) for x in rs[:1]),L(g[0])) if x]
            if vv.count(L(g[0]))>=2 or (set(vv)=={'fr','la'}):
                if L(g[0])=='fr' or vv.count('fr')==0:out=dict(seq=g[0],forms=[],src='gcide',base=None)
        votes=[x for x in (L(s),*(L(x) for x in rs),g and L(g[0])) if x];out['votes']=votes
        return out
    if depth<4:
        for c in PARTS(w):
            if len(c)>2 and c[0]!='-' and c[-1]!='-' and c.islower() and (c[:3] in w):
                r=res(c,depth+1)
                if r:return dict(r,base=c)
        for c in stems(w):
            r=res(c,depth+1)
            if r:return dict(r,base=c)
    return None
def words(N):
    return [w for w in top_n_list('en',N*3) if re.fullmatch('[a-z]{2,}|[ai]',w) and w not in DROP and not (w not in CAP and w.capitalize() in CAP and w not in HAND) and (w in CAP or w in HAND)][:N]
if __name__=='__main__':
    N=int(sys.argv[1]);W=words(N)
    R={w:res(w) for w in W}
    for a,b in((0,100),(0,1000),(1000,5000),(5000,N)):
        c=collections.Counter((next((x for x in R[w]['seq'] if x not in('me','gem')),'?') if R[w] else 'NONE') for w in W[a:b]);t=sum(c.values());print(a,b,[(k,round(100*v/t,1)) for k,v in c.most_common(12)])
    print('src',collections.Counter(r['src'] for r in R.values() if r))
    print('NONE',' '.join(w for w in W[:4000] if not R[w])[:6000])
    dis=[(w,R[w]['votes'],R[w]['src']) for w in W[:3000] if R[w] and not R[w].get('base') and len(set(R[w].get('votes',[])))>1]
    print('DIS',len(dis),' '.join(f"{w}:{'/'.join(v)}" for w,v,_ in dis)[:9000])
