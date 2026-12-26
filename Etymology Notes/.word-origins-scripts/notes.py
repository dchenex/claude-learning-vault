import json,re,os,shutil,collections
P='/mnt/project-files/word-origins/';shutil.rmtree(P,ignore_errors=True)
D=json.load(open('page/words.json'));W=D['words'];S=D['share'];C=json.load(open('page/content.json'));A=json.load(open('page/acc.json'));SY=json.load(open('page/syntax.json'));LG=json.load(open('page/langs.json'))
md=lambda s:re.sub(r'</?b[^>]*>','**',re.sub(r'</?i>','*',s))
def w(n,desc,body,home=False):
    p=P+('' if home else 'Word origins/')+n+'.md';os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w').write(f'---\ntags: [etymology]\n---\n{"" if home else "Part of [[Word origins]]."}\n\n{body}\n'.replace('---\n\n\n','---\n\n'))
CLS={'K':'Greek, often through Latin','R':'French or Latin','G':'Old English, or a Germanic cousin','O':'Taken whole from Latin, Greek, Italian, Spanish or farther away'}
import chart
fw={'oe':'20%','on':'2%','fr':'28%','la':'28%','gr':'5%','nl':'1%'}
pc=lambda b,k:(lambda v:'0%' if v==0 else 'under 1%' if v<1 else f'{round(v)}%')(S[b].get(k,0))
L=[('oe','Old English','What the Angles and Saxons spoke. It supplies the small words and the words for body, home and farm.','[[Spelling clues]]: kn-, wr-, wh-, gh, sh-.'),
('fr','French','Arrived with the Normans after 1066, then kept coming. Law, government, food and fashion are full of it. Most of it goes back to Latin.','Endings -age, -ance and -ment: over 80% of the base words with them came through French rather than straight from Latin.'),
('la','Latin','Came in through the church, then in floods through scholars from the 1500s.','Endings -ate and -ct: about 80% of the base words with them came straight from Latin.'),
('on','Old Norse','Brought by Viking settlers from the 800s on. It gave English everyday words, even *they* and *them*.','sk- at the start, though only about half are Norse. A hard g before e or i, as in *get* and *gift*.'),
('gr','Greek','Mostly science, medicine and ideas, often passed along through Latin and French first. The counts below only include words taken straight from Greek.','ph, rh, ps-, ch said “k”, -ology.'),
('nl','Dutch and Low German','Traders, sailors and brewers across the North Sea.','No reliable spelling clue. Sea, trade and craft words are worth checking.')]
nm=lambda k:{'oe':'Old English words','fr':'French words','la':'Latin words','on':'Old Norse words','gr':'Greek words','nl':'Dutch words'}[k]
def ex(k,n=60): return [x for x in W if not x[4] and x[1].split('.')[0]==k and len(x[0])>2 and x[7]==2][:n]
for k,n,i,cl in L:
    rows='\n'.join(f"| {x[0]} | {x[2].split('|')[0]} | {('*'+x[5].strip('*')+'*, “'+D['roots'][x[5]]+'”') if x[5] else ''} |" for x in ex(k,25))
    w(nm(k),'',f"# {n}\n\n{i}\n\n| Word list | From {n} |\n| --- | --- |\n| 100 most common words | {pc('100',k)} |\n| 1,000 most common | {pc('1000',k)} |\n| All {S['n']:,} traced words | {pc('all',k)} |\n| 1973 dictionary survey of about 75,000 words | {fw[k]} |\n\n**Clues:** {cl}\n\n## Common words\n\n| Word | Form in {n} | Proto-Indo-European root |\n| --- | --- | --- |\n{rows}\n\n**More:** {', '.join(x[0] for x in ex(k,90)[25:])}\n\nThe words were traced automatically from the sources in [[Word origins]], so expect a few mistakes.")
names={'de':'German','it':'Italian','es':'Spanish and Portuguese','ce':'Celtic','ar':'Arabic','fa':'Persian','in':'Languages of India','tu':'Turkish','he':'Hebrew','ja':'Japanese','ru':'Russian','yi':'Yiddish','ml':'Malay'}
w('Words from everywhere else','',"# Words from everywhere else\n\nEach of these gave under 1% of the traced words. Many reached English through another language first, and are counted under that one.\n\n"+'\n'.join(f"- **{n}:** {', '.join(x[0] for x in ex(k,16))}" for k,n in names.items() if ex(k)))
steps='\n'.join(f"| {i+1} | **{s[0]}** {s[1]} | {CLS[r[1]]} | {A['r'][r[0]]}% |" for i,(s,r) in enumerate(zip(C['STEP'],chart.RULES)))
w('Word origins','',f"""# Where a word comes from

![[word-origins-chart.png]]

## The chart

Take off English endings first (-s, -ed, -ing, -ly, -ness, -ful) and split compounds. Then go down the list and stop at the first yes.

| Step | Question | Likely source | Right |
| --- | --- | --- | --- |
{steps}

On {A['n']:,} words it was not tuned on, the chart named the right source **{A['all']}%** of the time. Always guessing "French or Latin" would get 66%. Steps 7 and 8 are weak, so check those words.

## Confirm the guess

1. Find the oldest spelling in a dictionary or on [Etymonline](https://www.etymonline.com/).
2. Compare German and French. A German lookalike points to Old English, a French one to a loan.
3. Look for a sound swap: English f, th, h against Latin p, t, k (*father* and *pater*). See [[How etymologists trace a word]].

The page [index.html](<Word origins/page/index.html>) does this for any word you type and traces {S['n']:,} common words back to their roots. It is also [online](https://claude.ai/artifact/DkLfH22gDdyefYWPCSLRnx), private to you.

## Where English got its words

![[english-word-tree.png]]

| Source | Top 100 | Top 1,000 | All {S['n']:,} | 1973 survey |
| --- | --- | --- | --- | --- |
"""+'\n'.join(f"| [[{nm(k)}\\|{n}]] | {pc('100',k)} | {pc('1000',k)} | {pc('all',k)} | {fw[k]} |" for k,n,_,_ in L)+f"""

The rest is in [[Words from everywhere else]]. Each word counts once, under the language it entered English from.

## Notes behind the chart

- [[Spelling clues]]
- [[How etymologists trace a word]]
- [[Mouth sounds]]
- [[Missing sounds by language]]
- [[Phonology for beginners]]
- [[Sentence order by language]]
- [[Same idea, separate origins]]
- [[Language families]]

## Sources

- Word histories: [Etymological Wordnet via ety](https://github.com/jmsv/ety-python) and [RootDict](https://github.com/huangxp12/rootdict), both from Wiktionary (CC BY-SA), and Webster's 1913 dictionary (GCIDE)
- 1973 survey: Finkenstaedt and Wolff, *Ordered Profusion*, as reported by [Wikipedia](https://en.wikipedia.org/wiki/Foreign-language_influences_in_English)
""",True)
w('Spelling clues','',f"# Spelling clues\n\nEach clue was tested on the {S['n']:,} traced words. They are hints, so every one has exceptions.\n\n| Clue | How often | Examples | Exceptions |\n| --- | --- | --- | --- |\n"+'\n'.join(f"| **{c[0]}** | {c[2]}% {c[1].replace('of these words ','')} | {c[3]} | {c[4]} |" for c in C['CL']))
w('How etymologists trace a word','',"# How etymologists trace a word\n\nNo source I found counts how often each method is used. The order is a judgment: first the methods that standard descriptions of the field lean on most.\n\n"+'\n\n'.join(f"{i+1}. **{m[0]}.** {md(m[1])} {md(m[2])}" for i,m in enumerate(C['ME']))+"\n\nSources: [Wikipedia on etymology](https://en.wikipedia.org/wiki/Etymology), [Durkin, *Oxford Guide to Etymology*, chapter 1](https://users.pfw.edu/dfleming/_HEL2022/Durkin_Etymologych1.pdf)")
w('Mouth sounds','',"# Mouth sounds\n\nThe International Phonetic Alphabet (IPA) gives each speech sound one symbol. This runs from the lips back to the throat.\n\n| Where | IPA | As in | Note |\n| --- | --- | --- | --- |\n"+'\n'.join(f"| **{m[0]}** | {m[1]} | {m[2]} | {md(m[3])} |" for m in C['MO'])+"\n\n**Three things describe a consonant:** where it is made (the table above), how the air flows (stopped like t, or squeezed like s), and whether the voice buzzes (z does, s does not).\n\nSee [[Missing sounds by language]] and [[Phonology for beginners]].")
K=C['KEY']
w('Missing sounds by language','',"# Missing sounds by language\n\nConsonants compared with English, both ways.\n\n| Language | English sounds it lacks | Sounds it has that English lacks |\n| --- | --- | --- |\n"+'\n'.join(f"| **{l[2]}** | {' '.join('English r,' if x=='ɹ' else x+',' for x in l[6]).rstrip(',')} | {', '.join(K[x][0] for x in l[7])} |" for l in LG if len(l)>6)+"\n\n## What the names mean\n\n"+'\n'.join(f"- **{v[0]}:** {v[1]}" for v in K.values())+"\n\nFrom [PHOIBLE](https://phoible.org/). Its sources disagree on some languages, so this follows the majority. Some “missing” sounds still turn up in loanwords. b, d, g listed as missing usually means similar sounds made without the voice.")
w('Phonology for beginners','',"# Phonology for beginners\n\nPhonetics asks how a sound is physically made. Phonology asks which differences a language cares about, and what its rules are for combining sounds.\n\n"+'\n\n'.join(f"**{m[0]}.** {md(m[1])}" for m in C['PG'])+"\n\nSource: [Psychology of Language](https://opentextbc.ca/psyclanguage/chapter/describing-sounds/). See also [[Mouth sounds]].")
O={o[0]:o for o in C['ORD']};pos={'before':'before the noun','after':'after the noun','either':'either side','both':'both ways','':''}
w('Sentence order by language','',"# Sentence order by language\n\nSyntax is the system for building sentences. This compares the usual order of doer, action and thing.\n\n"+'\n\n'.join(f"**{o[1]}** ({o[4]}). {o[3]}" for o in C['ORD'])+"\n\n| Language | Usual order | Adjective goes | Words like “in” go |\n| --- | --- | --- | --- |\n"+'\n'.join(f"| **{l[2]}** | {O[SY[l[2]][0]][4]} | {pos[SY[l[2]][1]]} | {pos[SY[l[2]][2]]} |" for l in LG)+"\n\nFrom [WALS](https://wals.info/chapter/81). Blank means the atlas has no entry. Javanese was not in it, so its order is from general knowledge.")
w('Same idea, separate origins','',"# Same idea, separate origins\n\n"+'\n\n'.join(f"**{m[0]}.** {md(m[1])}" for m in C['TW'])+"\n\nSources: [false cognates](https://en.wikipedia.org/wiki/False_cognate), [the “Huh?” study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832628/), [tone](https://en.wikipedia.org/wiki/Tone_(linguistics)), [parallel idioms](https://www.theworldofchinese.com/2021/10/parallel-idioms-that-cross-language-barriers/)")
b="# Language families\n\nEach language with its word for “three” and the script it uses. Nobody has proved that the separate families share an ancestor.\n"
F={}
for l in LG:F.setdefault(l[0],{}).setdefault(l[1],[]).append(l)
for f,bb in F.items():
    b+=f"\n## {f}\n\n{C['FN'].get(f,'')}\n\n"
    for n,ls in bb.items():
        ind=''
        if n:b+=f"- **{n}**\n";ind='\t'
        b+=''.join(f"{ind}- {x[2]}: {x[4]}{' ('+x[5]+')' if x[5] else ''}, {x[3]}\n" for x in ls)
w('Language families','',b+"\nSources: [Glottolog](https://glottolog.org/), [Numeralbank](https://github.com/numeralbank). Scripts checked against [worldswritingsystems.org](https://www.worldswritingsystems.org/).")
os.makedirs(P+'Word origins/page');os.makedirs(P+'.scripts')
for f in('index.html','words.js'):shutil.copy('page/'+f,P+'Word origins/page/')
for f in('mk.py','chart.py','notes.py','shot.js','pics.js','build.py','hand.py','export.py','gloss.txt','langs.py','ph2.py','page/template.html','page/langs.json','page/syntax.json','page/acc.json'):
    d=P+'.scripts/'+f;os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f,d)
open(P+'.scripts/README.md','w').write("Rebuild the page: copy ../Word origins/page/words.js to page/, strip `window.WORDS=` and the final `;` and save as page/words.json. Then run mk.py (page), pics.js (pictures), notes.py (notes; edit the output path P first). Page text lives in mk.py and page/template.html; chart rules in chart.py (run `chart.py test` to score). build.py, export.py and langs.py need the original datasets and are only for retracing words.\n")
for f in('word-origins-chart.png','english-word-tree.png'):shutil.copy(f,P+'Word origins/')
