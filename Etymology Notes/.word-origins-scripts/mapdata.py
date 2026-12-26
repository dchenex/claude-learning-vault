import json,csv,subprocess
A={'Afro-Asiatic':'DZA EGY LBY MAR TUN SAH MRT SDN SOM SOL DJI ETH ERI ISR PSX JOR LBN SYR IRQ SAU YEM OMN ARE QAT BHR KWT MLT TCD NER',
'Niger-Congo':'SEN GMB GNB GIN SLE LBR CIV BFA GHA TGO BEN NGA CMR CAF GAB GNQ COG COD UGA KEN RWA BDI TZA MOZ MWI ZMB ZWE BWA NAM LSO SWZ AGO COM MLI ZAF',
'Sino-Tibetan':'CHN TWN MMR BTN HKG MAC SGP','Austronesian':'IDN MYS BRN PHL MDG TLS FJI WSM TON SLB VUT KIR FSM MHL PLW NCL PYF COK NIU ASM WLF TUV NRU GUM MNP',
'Turkic':'TUR AZE TKM UZB KAZ KGZ CYN','Uralic':'HUN FIN EST','Austroasiatic':'VNM KHM','Kra-Dai':'THA LAO','Families of one or a few':'JPN KOR PRK MNG GEO','The Americas':'PRY GRL','Other':'PNG SDS'}
F={c:f for f,s in A.items() for c in s.split()}
S={}
for f,s in {'Dravidian':'Telangana|Andhra Pradesh|Karnataka|Kerala|Tamil Nadu|Puducherry','Sino-Tibetan':'Manipur|Nagaland|Mizoram|Arunachal Pradesh|Ladakh','Austroasiatic':'Meghalaya','Turkic':'Xinjiang|Tatarstan|Chuvash|Sakha (Yakutia)|Tuva','Other':'Chechnya|Ingush|Dagestan','Families of one or a few':'Kalmyk','The Americas':'Nunavut','Indo-European':'Western Cape|Northern Cape'}.items():
    for x in s.split('|'):S[x]=f
c=json.load(open('ne_50m_admin_0_countries.json'));a=json.load(open('ne_50m_admin_1_states_provinces.json'))
sp={'IND','CHN','RUS','ZAF','CAN'};out=[];used=set()
for f in c['features']:
    k=f['properties']['ADM0_A3']
    if k in('ATA','KAS','ATF') or k in sp:continue
    f['properties']={'fam':F.get(k,'Indo-European'),'c':k};out.append(f)
for f in a['features']:
    k=f['properties']['adm0_a3'];n=f['properties']['name']
    if k not in sp:continue
    if n in S:used.add(n)
    f['properties']={'fam':S.get(n,F.get(k,'Indo-European')),'c':k};out.append(f)
print('unused',set(S)-used)
json.dump({'type':'FeatureCollection','features':out},open('in.json','w'))
L=json.load(open('../page/langs.json'));alias={'Serbo-Croatian':'Serbian-Croatian','Punjabi':'Panjabi','Mongolian':'Khalkha','Māori':'Maori','Greek':'Greek (Modern)','Arabic':'Arabic (Modern Standard)','Hebrew':'Hebrew (Modern)','Armenian':'Armenian (Eastern)','Kurdish':'Kurdish (Central)','Tibetan':'Tibetan (Standard Spoken)','Quechua':'Quechua (Huallaga)'}
FIX={'Azerbaijani':(48,40.5),'Uzbek':(66,41)}
R={}
for r in csv.DictReader(open('../wals/languages.csv')):
    if r['Latitude'] and r['ISO639P3code'] or r['Name'] in alias.values():R.setdefault(r['Name'],r)
P=[]
for l in L:
    r=R.get(alias.get(l[2],l[2]))
    if l[2] in FIX:P.append({'type':'Feature','properties':{'n':l[2],'fam':l[0]},'geometry':{'type':'Point','coordinates':list(FIX[l[2]])}});continue
    if not r or not r['Latitude']:print('noloc',l[2]);continue
    P.append({'type':'Feature','properties':{'n':l[2],'fam':l[0]},'geometry':{'type':'Point','coordinates':[float(r['Longitude']),float(r['Latitude'])]}})
json.dump({'type':'FeatureCollection','features':P},open('pts.json','w'))
import random,math
from concurrent.futures import ThreadPoolExecutor
WD=json.load(open('../page/widths.json')) # measured text widths: node fit.js save
import sys;sys.path.insert(0,'..');import os;os.chdir('..')
from speakers import SPK;os.chdir('geo')
V={'world':dict(clip='-180,-57,180,84',proj='+proj=robin',simp='14%',isl=1500,W=1240,view=None,fs=15),
'europe':dict(clip='-45,25,85,80',proj='+proj=laea +lat_0=52 +lon_0=14',simp='45%',isl=300,W=1240,view=(-27,35,62,69),fs=17),
'asia':dict(clip='45,-22,165,62',proj='+proj=laea +lat_0=20 +lon_0=102',simp='40%',isl=600,W=1240,view=(64,-9,143,48),fs=17)}
def run(k):
    v=V[k]
    cmds=[f"node_modules/.bin/mapshaper in.json -clean -simplify {v['simp']} keep-shapes -filter-islands min-area={v['isl']}km2 -clip bbox={v['clip']} -proj {v['proj']} -dissolve c,fam -o f_{k}.json format=geojson precision=1",
      f"node_modules/.bin/mapshaper pts.json -proj {v['proj']} -o p_{k}.json format=geojson precision=1"]
    if v['view']:
        a,b,c,d=v['view'];mx=(a+c)/2;my=(b+d)/2
        json.dump({'type':'FeatureCollection','features':[{'type':'Feature','properties':{'n':n},'geometry':{'type':'Point','coordinates':q}} for n,q in zip('WESN',[(a,my),(c,my),(mx,b),(mx,d)])]},open(f'v_{k}.json','w'))
        cmds.append(f"node_modules/.bin/mapshaper v_{k}.json -proj {v['proj']} -o vv_{k}.json format=geojson precision=1")
    for c in cmds:subprocess.run(c,shell=True,check=True,stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(3) as ex:list(ex.map(run,V))
def tw(s,fs):return sum((1.0 if ord(c)>0x2e80 else .3 if c in 'iljtfI .' else .82 if c in 'mwMW' else .56) for c in s)*fs
def place(P,W,H,fs,seed=1):
    """label placement: pick from ring positions, reduce overlaps by annealing"""
    R=random.Random(seed);names=list(P);box={n:(WD[n]*fs+16,fs*2.45) for n in names};C={}
    for n in names:
        x,y=P[n];w,h=box[n];c=[]
        for d in(8,20,36,54,76):
            for a in range(0,360,20):
                u,v=math.cos(math.radians(a)),math.sin(math.radians(a))
                cx=x+u*(d+w/2);cy=y+v*(d+h/2)
                if cx-w/2<3 or cx+w/2>W-3 or cy-h/2<3 or cy+h/2>H-3:continue
                c.append((cx,cy,(d-8)*.35+(0 if a in(0,180) else 1.5)))
        C[n]=c
    cur={n:R.choice(C[n][:18]) for n in names}
    def cost(n,p):
        w,h=box[n];cx,cy,t=p
        for m in names:
            mx,my=P[m];r=6
            if abs(mx-cx)<w/2+r and abs(my-cy)<h/2+r:t+=60
            if m==n:continue
            q=cur[m];w2,h2=box[m];ox=(w+w2)/2+2-abs(cx-q[0]);oy=(h+h2)/2-abs(cy-q[1])
            if ox>0 and oy>0:t+=80+ox*oy*.2
            # leader crossing another label
            for s in(.25,.5,.75):
                lx=P[n][0]+(cx-P[n][0])*s;ly=P[n][1]+(cy-P[n][1])*s
                if abs(lx-q[0])<w2/2+4 and abs(ly-q[1])<h2/2+4:t+=25
                if math.hypot(lx-mx,ly-my)<11:t+=30
        return t
    T=60
    for i in range(16000):
        n=R.choice(names);p=R.choice(C[n]);d=cost(n,p)-cost(n,cur[n])
        if d<0 or R.random()<math.exp(-d/T):cur[n]=p
        T=max(.4,T*.9996)
    bad=[n for n in names if cost(n,cur[n])>=60]
    return cur,box,bad,sum(cost(n,cur[n]) for n in names)
IN={'europe':'Dutch German Danish Norwegian Swedish Icelandic English French Spanish Portuguese Italian Romanian Irish Welsh Greek Albanian Armenian Lithuanian Russian Ukrainian Bulgarian Polish Czech Serbo-Croatian Turkish Azerbaijani Finnish Estonian Hungarian Georgian Basque Kurdish'.split(),
'asia':'Hindi Urdu Punjabi Bengali Marathi Mandarin Cantonese Burmese Tibetan Tagalog Indonesian Javanese Tamil Malayalam Kannada Telugu Vietnamese Khmer Thai Lao Japanese Korean Mongolian Uzbek'.split()}
IN['world']=[l[2] for l in L if l[2] not in IN['europe']+IN['asia']]
out={}
for k,v in V.items():
    fam=json.load(open(f'f_{k}.json'))['features'];pts={f['properties']['n']:f['geometry']['coordinates'] for f in json.load(open(f'p_{k}.json'))['features']}
    xy=[q for f in fam for g in ([f['geometry']['coordinates']] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates']) for r in g for q in r]
    if v['view']:
        e={f['properties']['n']:f['geometry']['coordinates'] for f in json.load(open(f'vv_{k}.json'))['features']}
        x0,x1,y0,y1=e['W'][0],e['E'][0],e['S'][1],e['N'][1]
    else:
        x0,x1=min(p[0] for p in xy)-3e5,max(p[0] for p in xy)+3e5;y0,y1=min(p[1] for p in xy)-2e5,max(p[1] for p in xy)+2e5
    K=v['W']/(x1-x0);H=round((y1-y0)*K);T=lambda p:(round((p[0]-x0)*K,1),round((y1-p[1])*K,1))
    D={}
    for f in fam:
        g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];o=''
        for p in ps:
            for r in p:
                z=[]
                for q in map(T,r):
                    if not z or z[-1]!=q:z.append(q)
                if len(z)>3 and max(a for a,b in z)>-5 and min(a for a,b in z)<v['W']+5 and max(b for a,b in z)>-5 and min(b for a,b in z)<H+5:o+='M'+'L'.join(f'{a:g} {b:g}' for a,b in z)+'Z'
        if o:D[f['properties']['fam']]=D.get(f['properties']['fam'],'')+o
    P={n:T(pts[n]) for n in IN[k]}
    best=min((place(P,v['W'],H,v['fs'],s) for s in range(6 if k=='world' else 3)),key=lambda r:(len(r[2]),r[3]))
    print(k,H,'overlaps',best[2],{f:len(d) for f,d in D.items()})
    out[k]=dict(w=v['W'],h=H,fs=v['fs'],d=D,p=[[n,*P[n],round(best[0][n][0]),round(best[0][n][1]),round(best[1][n][0]),round(best[1][n][1])] for n in IN[k]])
json.dump(out,open('../page/map.json','w'),ensure_ascii=False,separators=(',',':'))
