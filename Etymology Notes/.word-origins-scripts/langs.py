import json
P={}
for o in json.load(open('ph.json')):P.setdefault(o[0],o)
# ph.json is written only after a full run; family | branch | language | script | word for three (own script) | romanized
T='''Indo-European|Germanic|English|Latin|three|
Indo-European|Germanic|Dutch|Latin|drie|
Indo-European|Germanic|German|Latin|drei|
Indo-European|Germanic|Danish|Latin|tre|
Indo-European|Germanic|Norwegian|Latin|tre|
Indo-European|Germanic|Swedish|Latin|tre|
Indo-European|Germanic|Icelandic|Latin|þrír|
Indo-European|Romance, from Latin|French|Latin|trois|
Indo-European|Romance, from Latin|Spanish|Latin|tres|
Indo-European|Romance, from Latin|Portuguese|Latin|três|
Indo-European|Romance, from Latin|Italian|Latin|tre|
Indo-European|Romance, from Latin|Romanian|Latin|trei|
Indo-European|Celtic|Irish|Latin|trí|
Indo-European|Celtic|Welsh|Latin|tri|
Indo-European|Greek|Greek|Greek|τρία|tría
Indo-European|Albanian|Albanian|Latin|tre|
Indo-European|Armenian|Armenian|Armenian|երեք|yerek
Indo-European|Baltic|Lithuanian|Latin|trys|
Indo-European|Slavic|Russian|Cyrillic|три|tri
Indo-European|Slavic|Ukrainian|Cyrillic|три|try
Indo-European|Slavic|Bulgarian|Cyrillic|три|tri
Indo-European|Slavic|Polish|Latin|trzy|
Indo-European|Slavic|Czech|Latin|tři|
Indo-European|Slavic|Serbo-Croatian|Cyrillic and Latin|три|tri
Indo-European|Iranian|Persian|Arabic|سه|se
Indo-European|Iranian|Kurdish|Latin and Arabic|sê|
Indo-European|Indo-Aryan|Hindi|Devanagari|तीन|tīn
Indo-European|Indo-Aryan|Urdu|Arabic|تین|tīn
Indo-European|Indo-Aryan|Punjabi|Gurmukhi and Arabic|ਤਿੰਨ|tinn
Indo-European|Indo-Aryan|Bengali|Bengali|তিন|tin
Indo-European|Indo-Aryan|Marathi|Devanagari|तीन|tīn
Afro-Asiatic|Semitic|Arabic|Arabic|ثلاثة|thalātha
Afro-Asiatic|Semitic|Hebrew|Hebrew|שלוש|shalosh
Afro-Asiatic|Semitic|Amharic|Ethiopic|ሦስት|sost
Afro-Asiatic|Cushitic|Somali|Latin|saddex|
Afro-Asiatic|Chadic|Hausa|Latin|uku|
Niger-Congo|Bantu|Swahili|Latin|tatu|
Niger-Congo|Bantu|Zulu|Latin|thathu|
Niger-Congo|West Africa|Yoruba|Latin|ẹ̀ta|
Niger-Congo|West Africa|Igbo|Latin|atọ|
Sino-Tibetan|Chinese|Mandarin|Chinese characters|三|sān
Sino-Tibetan|Chinese|Cantonese|Chinese characters|三|saam
Sino-Tibetan|Tibeto-Burman|Burmese|Burmese|သုံး|thone
Sino-Tibetan|Tibeto-Burman|Tibetan|Tibetan|གསུམ|sum
Austronesian|Philippines|Tagalog|Latin|tatlo|
Austronesian|Indonesia|Indonesian|Latin|tiga|
Austronesian|Indonesia|Javanese|Latin and Javanese|telu|
Austronesian|Madagascar|Malagasy|Latin|telo|
Austronesian|Polynesia|Māori|Latin|toru|
Austronesian|Polynesia|Hawaiian|Latin|kolu|
Turkic||Turkish|Latin|üç|
Turkic||Azerbaijani|Latin|üç|
Turkic||Uzbek|Latin|uch|
Dravidian||Tamil|Tamil|மூன்று|mūṉṟu
Dravidian||Malayalam|Malayalam|മൂന്ന്|mūnnu
Dravidian||Kannada|Kannada|ಮೂರು|mūru
Dravidian||Telugu|Telugu|మూడు|mūḍu
Uralic||Finnish|Latin|kolme|
Uralic||Estonian|Latin|kolm|
Uralic||Hungarian|Latin|három|
Austroasiatic||Vietnamese|Latin|ba|
Austroasiatic||Khmer|Khmer|បី|bei
Kra-Dai||Thai|Thai|สาม|sǎam
Kra-Dai||Lao|Lao|ສາມ|sǎam
Families of one or a few|Japonic|Japanese|Kanji and kana|三つ|mittsu
Families of one or a few|Koreanic|Korean|Hangul|셋|set
Families of one or a few|Mongolic|Mongolian|Cyrillic and Mongolian|гурав|gurav
Families of one or a few|Kartvelian|Georgian|Georgian|სამი|sami
Families of one or a few|No known relatives|Basque|Latin|hiru|
The Americas|Quechuan|Quechua|Latin|kinsa|
The Americas|Na-Dene|Navajo|Latin|tááʼ|
The Americas|Iroquoian|Cherokee|Cherokee|ᏦᎢ|tsoi'''
OV={'Cherokee':'p b f v θ ð z ʒ ŋ ɹ'.split()}
SK={'Marathi':['tʃ'],'Somali':['dʒ'],'Zulu':'b d ɡ'.split(),'Armenian':'b d ɡ dʒ'.split(),'Welsh':'b d ɡ'.split(),'Basque':['h'],'Portuguese':['tʃ','dʒ'],'Serbo-Croatian':['j'],'Norwegian':['ʒ'][:0],'Mongolian':['h'],'Japanese':['ʃ'],'Korean':['ʃ'],'Swedish':['j'],'Spanish':['ð']}
TONE='Punjabi Hausa Somali Zulu Yoruba Igbo Mandarin Cantonese Burmese Tibetan Vietnamese Thai Lao Navajo Cherokee'.split()
EXSK={'Indonesian':['frontround'],'Finnish':['ʔ'],'Danish':['ts','dz'],'Dutch':['β'],'Korean':['frontround'],'French':[]}
EXAD={'French':['ʁ'],'German':['ç','ʁ'],'Danish':['ʁ'],'Hebrew':['ʁ'],'Portuguese':['ʁ'],'Czech':['ř'],'Arabic':['ʕ','x'],'Welsh':[],'Korean':['tense'],'Swedish':['ɧ'],'Hausa':['ejective']}
ORDER='p b t d k ɡ f v θ ð s z ʃ ʒ tʃ dʒ h m n ŋ l ɹ j w'.split()
out=[]
for l in T.split('\n'):
    f,b,n,s,w,r=l.split('|');rec=[f,b,n,s,w,r]
    if n!='English':
        o=P[n];miss=set(o[1])
        for p in o[2]:
            k,q=p[:-1].split('(');a,c=map(int,q.split('/'))
            if a/c<=1/3 and k in 'hŋwʒfvʃzð':miss.add(k)
        miss=set(OV.get(n,miss))-set(SK.get(n,[]))
        ex=[x for x in o[3] if x not in EXSK.get(n,[])]
        ex+=[x for x in EXAD.get(n,[]) if x not in ex]
        if 'ʁ' in ex and 'ɣ' in ex:ex.remove('ɣ')
        rec+=[[x for x in ORDER if x in miss],ex+(['tones'] if n in TONE else [])]
    out.append(rec);print(n,rec[6:])
json.dump(out,open('page/langs.json','w'),ensure_ascii=False)
