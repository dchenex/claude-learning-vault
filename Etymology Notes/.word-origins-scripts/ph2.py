import csv,collections,json,unicodedata as U,re
rows=collections.defaultdict(lambda:collections.defaultdict(list));meta={}
for r in csv.DictReader(open('dl/phoible.csv',encoding='utf8')):
    rows[r['ISO6393']][r['InventoryID']].append((U.normalize('NFD',r['Phoneme']),r['SegmentClass'],r['Marginal']))
    meta[r['InventoryID']]=(r['LanguageName']+' '+r['SpecificDialect'],r['Source'])
ENG='p b t d k ɡ tʃ dʒ f v θ ð s z ʃ ʒ h m n ŋ l ɹ j w'.split()
NEAR={'tʃ':['tɕ','ʈʂ','cç','tʂ','c'],'dʒ':['dʑ','ɟʝ','ɖʐ','dʐ','ɟ'],'ʃ':['ɕ','ʂ'],'ʒ':['ʑ','ʐ'],'v':['ʋ'],'h':['ɦ'],'ɹ':['ɻ'],'w':[],'θ':[],'ð':[],'ɡ':['g']}
def n(p):
    p=p.split('|')[0]
    p=re.sub('[\u032a\u033a\u033b\u0320\u031f\u031d\u031e\u0329\u032f\u0361\u035cː ˑ\u031a\u02de\u0306]','',p)
    return p.replace('g','ɡ')
base=lambda p:re.sub('[ʰʲʷˠˤʼʱ\u0325\u030a\u0330\u0324]','',p)
EX={'r':['r'],'ɾ':['ɾ'],'ɲ':['ɲ'],'x':['x','χ'],'ɣ':['ɣ','ʁ'],'ɸ':['ɸ'],'β':['β'],'ʔ':['ʔ'],'q':['q'],'ts':['ts'],'dz':['dz'],'ʎ':['ʎ'],'ɬ':['ɬ','l̥'],'ɮ':['ɮ'],'tɬ':['tɬ'],'ħ':['ħ'],'ʕ':['ʕ'],'ɓ':['ɓ'],'ɗ':['ɗ'],'kp':['kp'],'ɡb':['ɡb'],'retro':['ʈ','ɖ','ɳ','ɽ','ɭ'],'ç':['ç']}
LG='''Dutch nld|German deu|Icelandic isl|Swedish swe|French fra|Spanish spa|Portuguese por|Italian ita|Romanian ron|Irish gle|Welsh cym|Greek ell|Armenian hye|Lithuanian lit|Russian rus|Polish pol|Czech ces|Persian pes|Hindi hin|Urdu urd|Punjabi pan|Bengali ben|Marathi mar|Arabic arb|Hebrew heb|Amharic amh|Somali som|Hausa hau|Swahili swh|Zulu zul|Yoruba yor|Igbo ibo|Mandarin cmn|Cantonese yue|Burmese mya|Tibetan bod|Tagalog tgl|Indonesian ind|Malagasy plt|Māori mri|Hawaiian haw|Turkish tur|Azerbaijani azj|Uzbek uzn|Tamil tam|Malayalam mal|Kannada kan|Telugu tel|Finnish fin|Estonian ekk|Hungarian hun|Vietnamese vie|Khmer khm|Thai tha|Lao lao|Japanese jpn|Korean kor|Mongolian khk|Georgian kat|Basque eus|Quechua quz|Yucatec Maya yua|Navajo nav|Cherokee chr|Danish dan|Norwegian nor|Norwegian nob|Ukrainian ukr|Bulgarian bul|Serbo-Croatian hbs|Serbo-Croatian srp|Albanian als|Albanian aln|Kazakh kaz|Nepali npi|Nepali nep|Javanese jav|Kurdish kmr|Kurdish ckb|Pashto pbu|Pashto pst|Samoan smo|Nahuatl nhn|Nahuatl nci|Inuktitut ike|Inuktitut kal|Guarani gug|Guarani grn|Afrikaans afr|Breton bre|Scottish Gaelic gla|Catalan cat|Maltese mlt|Oromo gaz|Cree crk|Luo luo|Hmong mww|Xhosa xho|Gujarati guj|Sinhala sin|Uyghur uig'''.split('|')
SKIP={'p03d1d','p8d3cc','pb80a4','p2d47f','p9d0a6','pc3351','pf15f7','pf7a44','p38b5f'}
out=[]
for l in LG:
    name,iso=l.rsplit(' ',1);invs={i:v for i,v in rows[iso].items() if i not in SKIP};N=len(invs)
    if not N:print('NONE',name);continue
    S=[]
    for i,v in invs.items():
        c=[n(p) for p,k,m in v if k=='consonant' and m!='TRUE'];S.append((set(c),{base(x) for x in c},v))
    miss=[];part=[]
    for e in ENG:
        h=sum(any(x in b or x in a for x in [e]+NEAR.get(e,[])) for a,b,_ in S)
        if h==0:miss.append(e)
        elif h<=N/2:part.append(f'{e}({h}/{N})')
    ex=[]
    for k,al in EX.items():
        h=sum(any(x in b or x in a for x in al) for a,b,_ in S)
        if h>N/2 or(h==N/2 and N==2 and h):ex.append(k)
    tst=lambda f:sum(f(a,b,v) for a,b,v in S)>=max(1,(N+1)//2)
    if tst(lambda a,b,v:any('ʼ' in x for x in a)):ex.append('ejective')
    if tst(lambda a,b,v:any(x[0] in 'ǀǁǃǂʘ' or any(z in x for z in 'ǀǁǃ|ǂ') for x in a)):ex.append('click')
    if tst(lambda a,b,v:sum(1 for x in a if x.endswith('ʰ') and x[:-1] in a)>=2):ex.append('aspirated')
    if tst(lambda a,b,v:any('ʱ' in x or '\u0324' in x for x in a)):ex.append('breathy')
    vow=lambda f:tst(lambda a,b,v:any(f(p) for p,k,m in v if k=='vowel'))
    if vow(lambda p:'\u0303' in p):ex.append('nasalV')
    if vow(lambda p:p[0] in 'yøœʏ'):ex.append('frontround')
    t=[sum(k=='tone' for _,k,_ in v) for *_,v in S]
    out.append([name,miss,part,ex,max(t),N]);print(name,N,'MISS',' '.join(miss),'| PART',' '.join(part),'| EXTRA',' '.join(ex),'| tones',max(t))
json.dump(out,open('ph.json','w'),ensure_ascii=False)
c=collections.Counter(e for o in out for e in o[1]);print(c,len(out))
# whole database: m, p, etc.
al=collections.Counter();T=0
for iso,inv in rows.items():
    i=next(iter(inv),None)
    if i is None:continue
    s={n(p) for p,k,m in inv[i] if k=='consonant'};b={base(x) for x in s};T+=1
    for e in ENG+['a']:al[e]+=(e in b or e in s)
    al['a']+=any(p[0]=='a' for p,k,m in inv[i] if k=='vowel');al['clicks']+=any(ch in x for x in s for ch in 'ǀǁǃǂʘ');al['tones']+=any(k=='tone' for p,k,m in inv[i])
print(T,{k:round(100*v/T) for k,v in al.most_common()})
