from speakers import SPK,SPN,num
import json,re,os,shutil,collections
P='/mnt/project-files/word-origins/obsidian-new/';shutil.rmtree(P,ignore_errors=True)
N='English Word Origins';V='Etymology Notes/'+N+'/'  # folder in the vault; links carry the full path so they never land in the old folder
LANGN={'Old English words','French words','Latin words','Old Norse words','Greek words','Dutch words','Words from everywhere else'}  # kept in languages/
SUB=lambda a:'languages/'+a if a in LANGN else a
def lk(t):
    o=[]
    for l in t.split('\n'):
        bar='\\|' if l.startswith('|') else '|'
        def f(m):
            a,_,b=m[2].replace('\\|','|').partition('|')
            return m[1]+'[['+V+'images/'+a+']]' if m[1] else '[['+V+SUB(a)+bar+(b or a)+']]'
        o.append(re.sub(r'(!?)\[\[([^\]]+)\]\]',f,l))
    return '\n'.join(o)
D=json.load(open('page/words.json'));W=D['words'];S=D['share'];C=json.load(open('page/content.json'));A=json.load(open('page/acc.json'));SY=json.load(open('page/syntax.json'));LG=json.load(open('page/langs.json'))
md=lambda s:re.sub(r'</?b[^>]*>','**',re.sub(r'</?i>','*',s))
def w(n,desc,body,home=False):
    p=P+N+'/'+SUB(n)+'.md';os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w').write(lk(f'---\ntags: [etymology]\n---\n{"" if home else "Part of [["+N+"]]."}\n\n{body}\n'.replace('---\n\n\n','---\n\n')))
CLS={'K':'Greek, often through Latin','R':'French or Latin','G':'Old English, or a Germanic cousin','O':'Taken whole from Latin, Greek, Italian, Spanish or farther away'}
import chart
fw={'oe':'20%','on':'2%','fr':'28%','la':'28%','gr':'5%','nl':'1%'}
pc=lambda b,k:(lambda v:'0%' if v==0 else 'under 1%' if v<1 else f'{round(v)}%')(S[b].get(k,0))
L=[('oe','Old English','What the Angles and Saxons spoke. It supplies the small words and the words for body, home and farm.','[[Word clues]]: kn-, wr-, wh-, gh, sh-.'),
('fr','French','Arrived with the Normans after 1066, then kept coming. Law, government, food and fashion are full of it. Most of it goes back to Latin.','Endings -age, -ance and -ment: over 80% of the base words with them came through French rather than straight from Latin.'),
('la','Latin','Came in through the church, then in floods through scholars from the 1500s.','Endings -ate and -ct: 75% to 80% of the base words with them came straight from Latin.'),
('on','Old Norse','Brought by Viking settlers from the 800s on. It gave English everyday words, even *they* and *them*.','sk- at the start, though only about half are Norse. A hard g before e or i, as in *get* and *gift*.'),
('gr','Greek','Mostly science, medicine and ideas, often passed along through Latin and French first. The counts below only include words taken straight from Greek.','ph, rh, ps-, ch said “k”, -ology.'),
('nl','Dutch and Low German','Traders, sailors and brewers across the North Sea.','No reliable spelling clue. Sea, trade and craft words are worth checking.')]
nm=lambda k:{'oe':'Old English words','fr':'French words','la':'Latin words','on':'Old Norse words','gr':'Greek words','nl':'Dutch words'}[k]
def ex(k,n=60): return [x for x in W if not x[4] and x[1].split('.')[0]==k and len(x[0])>2 and x[7]==2][:n]
for k,n,i,cl in L:
    rows='\n'.join(f"| {x[0]} | {x[2].split('|')[0]} | {('*'+x[5].strip('*')+'*, “'+D['roots'][x[5]]+'”') if x[5] else ''} |" for x in ex(k,25))
    w(nm(k),'',f"# {n}\n\n{i}\n\n| Word list | From {n} |\n| --- | --- |\n| 100 most common words | {pc('100',k)} |\n| 1,000 most common | {pc('1000',k)} |\n| All {S['n']:,} traced words | {pc('all',k)} |\n| 1973 dictionary survey of about 75,000 words | {fw[k]} |\n\n**Clues:** {cl}\n\n## Common words\n\n| Word | Form in {n} | Proto-Indo-European root |\n| --- | --- | --- |\n{rows}\n\n**More:** {', '.join(x[0] for x in ex(k,90)[25:])}\n\nThe words were traced automatically from the sources in [[English Word Origins]], so expect a few mistakes.")
names={'de':'German','it':'Italian','es':'Spanish and Portuguese','ce':'Celtic','ar':'Arabic','fa':'Persian','in':'Languages of India','tu':'Turkish','he':'Hebrew','ja':'Japanese','ru':'Russian','yi':'Yiddish','ml':'Malay'}
w('Words from everywhere else','',"# Words from everywhere else\n\nEach of these gave under 1% of the traced words. Many reached English through another language first, and are counted under that one.\n\n"+'\n'.join(f"- **{n}:** {', '.join(x[0] for x in ex(k,16))}" for k,n in names.items() if ex(k)))
CK=lambda k:(lambda a,b:(f'Spelling: **{a}**.' if a!='no sure sign' else 'No sure spelling sign.')+f' Topics: {b}.')(*(C['CLUE'][k].split('|')))
steps='\n'.join(f"| {i+1} | **{s[0]}** {s[1]} | {CLS[r[1]]} | {A['r'][r[0]]}% |" for i,(s,r) in enumerate(zip(C['STEP'],chart.RULES)))
w(N,'',f"""# Where a word comes from

![[word-origins-chart.png]]

Etymologists find the oldest written form of a word, then ask how it got into English. That splits into four branches.

- **Always here.** Already in Old English, with cousins in German or Dutch. {CK('inh')} See [[Old English words]].
	- Older: Proto-Germanic, then Proto-Indo-European
- **Borrowed.** Turns up after English met the people who had it, in a matching form and meaning.
	- [[Old Norse words|Old Norse]]. {CK('on')}
	- [[Dutch words|Dutch]] or German. {CK('nl')}
	- [[French words|French]]. {CK('fr')} Most go back to Latin.
	- [[Latin words|Latin]]. {CK('la')}
	- [[Greek words|Greek]]. {CK('gr')}
	- [[Words from everywhere else|Everywhere else]]. {CK('far')}
- **Made in English.** Joined, cut or named: *sunflower, brunch, sandwich, buzz*. No older match, but its pieces or its maker are known.
- **Nobody knows.** No theory has enough evidence: *boy, bad, big*

Spelling is only a hint. Used together, the [[Word clues]] picked the right source for {A['all']}% of {A['n']:,} words they had not been tuned on, but only {A['r']['short']}% of short plain words. [[How etymologists trace a word]] has the checks that settle it.

The page [index.html](<Etymology Notes/English Word Origins/page/index.html>) lights up the path of any word you type, with {S['n']:,} common words on record. It is also [online](https://claude.ai/artifact/DkLfH22gDdyefYWPCSLRnx), private to you.

## Where English got its words

![[english-word-tree.png]]

| Source | Top 100 | Top 1,000 | All {S['n']:,} | 1973 survey |
| --- | --- | --- | --- | --- |
"""+'\n'.join(f"| [[{nm(k)}\\|{n}]] | {pc('100',k)} | {pc('1000',k)} | {pc('all',k)} | {fw[k]} |" for k,n,_,_ in L)+f"""

The rest is in [[Words from everywhere else]]. Each word counts once, under the language it entered English from.

## Notes behind the chart

- [[Language families]]
- [[Word clues]]
- [[How etymologists trace a word]]
- [[Sentence order by language]]
- [[Mouth sounds]]
- [[Missing sounds by language]]

## Sources

- Word histories: [Etymological Wordnet via ety](https://github.com/jmsv/ety-python) and [RootDict](https://github.com/huangxp12/rootdict), both from Wiktionary (CC BY-SA), and Webster's 1913 dictionary (GCIDE). More than 900 common words were corrected by hand; the rest were traced automatically, so expect some mistakes. Check anything important on [Etymonline](https://www.etymonline.com/) or in the OED
- 1973 survey: Finkenstaedt and Wolff, *Ordered Profusion*, as reported by [Wikipedia](https://en.wikipedia.org/wiki/Foreign-language_influences_in_English)
""",True)
SPC=(f"\n\n## Spelling clues\n\nGrouped by where the words came from. Each clue was tested on the {S['n']:,} traced words. They are hints, so every one has exceptions.\n"+''.join(f"\n### {o}\n\n| Clue | How often | Examples | Exceptions |\n| --- | --- | --- | --- |\n"+''.join(f"| **{c[0]}** | {c[2]}% {c[1].replace('of these words ','')} | {c[3]} | {c[4]} |\n" for c in C['CL'] if c[5]==o) for o in dict.fromkeys(c[5] for c in C['CL'])))
import re as _r
from roots import LAT,GRE,OLD
def _hl(r,w):return _r.sub('|'.join(r.split(', ')),lambda m:'**'+m[0]+'**',w,count=1)
w('Word clues','',"# Word clues\n\n## Root words\n\nLearn one root and you can crack open dozens of words. **trans** (across) + **port** (carry) is to carry across. Latin and Greek often have their own root for the same idea, so *scrib* and *graph* both mean “write”.\n"+''.join(f"\n### From {n}\n\n| Root | Meaning | Words |\n| --- | --- | --- |\n"+''.join(f"| **{r}** | {m} | {', '.join(_hl(r,x) for x in e.split())} |\n" for r,m,e in l) for n,l in(('Latin',LAT),('Greek',GRE),('Old English',OLD)))+"\nThe full lists are in [[Latin words]] and [[Greek words]]."+SPC)
w('How etymologists trace a word','',"# How etymologists trace a word\n\nNo source I found counts how often each method is used. The order is a judgment: first the methods that standard descriptions of the field lean on most.\n\n"+'\n\n'.join(f"{i+1}. **{m[0]}.** {md(m[1])} {md(m[2])}" for i,m in enumerate(C['ME']))+"\n\n## How to choose a branch\n\nThere is no fixed recipe. These are the checks that working etymologists describe.\n\n- **Date it.** A word in Old English before about 1100 has usually always been here.\n- **Go back one stage at a time.** Each sound change should match what happened in other words.\n- **Follow the meaning too.** Each shift has to be believable.\n- **Compare the cousins.** Matches in German, Dutch and Norse point to a shared ancestor.\n- **Try home first.** If a good native explanation exists, prefer it to a loan.\n- **Distrust lookalikes.** English *care* and Latin *cura* are unrelated.\n- **Don't explain a mystery with a mystery.**\n- **Accept “unknown”.**"+"\n\nSources: [Liberman on method](https://blog.oup.com/2006/08/an_etymologist_/), [Merriam-Webster](https://www.merriam-webster.com/help/faq-etymology), [Wikipedia on etymology](https://en.wikipedia.org/wiki/Etymology), [Durkin, *Oxford Guide to Etymology*, chapter 1](https://users.pfw.edu/dfleming/_HEL2022/Durkin_Etymologych1.pdf)")
w('Mouth sounds','',"# Mouth sounds\n\nThe International Phonetic Alphabet (IPA) gives each speech sound one symbol. This runs from the lips back to the throat.\n\n![[ipa-mouth.png]]\n\n## Consonants\n\nEach number matches a spot in the drawing. In a pair, the voice buzzes on the right one. Yellow marks the sounds English uses. Gray boxes are judged impossible to say.\n\n![[ipa-consonants.png]]\n\n## Vowels\n\nFront of the mouth on the left, tongue high at the top. In a pair, the right one has rounded lips. The vowels in “say” and “go” glide, starting near e and o. Many Americans say “law” with the vowel of “father”.\n\n![[ipa-vowels.png]]\n\n## Notes\n\n| | Where | Official name | IPA | How | Note |\n| --- | --- | --- | --- | --- | --- |\n"+'\n'.join(f"| {i+1} | **{m[0]}** | {m[4]} | {m[1]} | {md(m[2])} | {md(m[3])} |" for i,m in enumerate(C['PL']))+"\n\n**Three things describe a consonant:** where it is made (the table above), how the air flows (stopped like t, or squeezed like s), and whether the voice buzzes (z does, s does not).\n\nDiagrams redrawn from the [IPA Chart](https://www.cambridge.org/core/product/F6F557051ABF7E5F89C02F8EB7D32158), © International Phonetic Association, Creative Commons Attribution-ShareAlike.\n\nSee [[Missing sounds by language]].")
K=C['KEY'];EIGHT=['Arabic','French','German','Hindi','Japanese','Mandarin','Russian','Spanish'];L8=sorted((l for l in LG if l[2] in EIGHT),key=lambda l:l[2]);U=[k for k in K if any(k in l[7] for l in L8)]
w('Missing sounds by language','',"# Missing sounds by language\n\nEight major languages compared with English, both ways. “Lacks” means the language doesn’t use the sound to tell words apart, though speakers may still say it.\n\n| Language | English sounds it lacks | Sounds it has that English lacks | Good to know |\n| --- | --- | --- | --- |\n"+'\n'.join(f"| **{l[2]}** | {' '.join('English r,' if x=='ɹ' else x+',' for x in l[6]).rstrip(',')} | {', '.join(K[x][0] for x in l[7])} | {C['NT'][l[2]]} |" for l in L8)+"\n\n## What the names mean\n\n"+'\n'.join(f"- **{v[0]}:** {v[1]}" for v in (K[k] for k in U))+"\n\nFrom [PHOIBLE](https://phoible.org/). Its sources disagree on some languages, so this follows the majority, corrected from Wikipedia’s page on each language’s sounds. Some “missing” sounds still turn up in borrowed words.")
O={o[0]:o for o in C['ORD']};pos={'before':'before the noun','after':'after the noun','either':'either side','both':'both ways','':''}
w('Sentence order by language','',"# Sentence order by language\n\nThe usual order of three parts. The subject (S) does it, the verb (V) is the action, and the object (O) is what it is done to.\n\n"+'\n\n'.join(f"## {o[4][0].upper()+o[4][1:]}\n\n**{o[1]}.** {o[3]}\n\n{', '.join(l[2] for l in LG if SY[l[2]][0]==o[0])}" for o in C['ORD'])+"\n\nFrom [WALS](https://wals.info/chapter/81). Javanese was not in it, so its order is from general knowledge.")
b="# Language families\n\n![[language-map.png]]\n\nColored by the family of the most widely spoken home language today.\n\nEach language with how many people in the world speak it, as a first or second language, and the script it uses. The counts are rounded estimates from different years. "+SPN.replace('*','\\*')+" Nobody has proved that the separate families share an ancestor.\n"
star='\\*'
F={}
for l in sorted(LG,key=lambda l:-num(SPK[l[2]])):F.setdefault(l[0],{}).setdefault(l[1],[]).append(l)
for f,bb in F.items():
    b+=f"\n## {f}\n\n{C['FN'].get(f,'')}\n\n"
    for n,ls in bb.items():
        ind=''
        if n:b+=f"- **{n}**\n";ind='\t'
        b+=''.join(f"{ind}- {x[2]}: {SPK[x[2]].replace('*',star)}, {x[3]}\n" for x in ls)
w('Language families','',b+"\nSources: [Glottolog](https://glottolog.org/), speakers from [Wikipedia](https://en.wikipedia.org/wiki/List_of_languages_by_total_number_of_speakers) and each language’s article there. Scripts checked against [worldswritingsystems.org](https://www.worldswritingsystems.org/).")
os.makedirs(P+N+'/page');os.makedirs(P+'.scripts')
for f in('index.html','words.js'):shutil.copy('page/'+f,P+N+'/page/')
for f in('mk.py','chart.py','notes.py','mapdata.py','speakers.py','made.py','roots.py','desk.js','examples.js','look.js','fit.js','page/widths.json','pics.js','build.py','hand.py','export.py','gloss.txt','langs.py','ph2.py','page/template.html','page/langs.json','page/syntax.json','page/map.json','page/acc.json'):
    d=P+'.scripts/'+f;os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f,d)
open(P+'.scripts/README.md','w').write("Rebuild the page: copy page/words.js from the English Word Origins folder to page/, strip `window.WORDS=` and the final `;` and save as page/words.json. Then run mk.py (page), pics.js (pictures), notes.py (notes; edit the output path P first). Page text lives in mk.py and page/template.html; chart rules in chart.py (run `chart.py test` to score). build.py, export.py and langs.py need the original datasets and are only for retracing words.\n")
for f in('word-origins-chart.png','english-word-tree.png','ipa-mouth.png','ipa-consonants.png','ipa-vowels.png','language-map.png'):os.makedirs(P+N+'/images',exist_ok=True);shutil.copy(f,P+N+'/images/')
