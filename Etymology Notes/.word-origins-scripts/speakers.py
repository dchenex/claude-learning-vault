import json
# Total speakers worldwide, first plus second language. Ethnologue 2026 via Wikipedia's list where present (50 million and up), else the language's own Wikipedia article.
T='''English 1.5 billion|Mandarin 1.2 billion|Hindi 611 million|Spanish 561 million|Arabic 480 million|French 334 million|Bengali 274 million|Portuguese 269 million|Indonesian 255 million|Urdu 246 million|Russian 210 million|German 133 million|Japanese 126 million|Marathi 99 million|Vietnamese 97 million|Telugu 96 million|Swahili 95 million|Hausa 94 million|Turkish 94 million|Tagalog 87 million|Tamil 86 million|Cantonese 86 million|Korean 82 million|Amharic 78 million|Thai 71 million|Italian 66 million|Kannada 59 million|Yoruba 53 million
Persian 127 million|Dutch 30 million|Swedish 13 million|Polish 43 million|Ukrainian 39 million|Czech 12 million|Bulgarian 7.9 million|Malayalam 38 million|Burmese 43 million|Zulu 28 million|Khmer 21 million|Georgian 3.9 million|Hebrew 9 million|Lao 4.5 million|Hawaiian 24,000|Māori 190,000|Irish 2.1 million|Welsh 650,000
Punjabi 156 million*|Javanese 69 million*|Hungarian 12 million*|Greek 13.5 million*|Romanian 22 million*|Serbo-Croatian 17 million*|Azerbaijani 24 million*|Igbo 34 million*|Uzbek 36 million*|Somali 24 million*|Icelandic 390,000*|Basque 806,000|Estonian 1.2 million*|Finnish 5 million*|Lithuanian 4 million*|Albanian 7.5 million*|Armenian 5.3 million*|Danish 5.5 million*|Norwegian 4.3 million*|Malagasy 25 million*|Kurdish 29 million*
Navajo 170,000*|Cherokee 2,000*|Mongolian 5 million*|Tibetan 6 million*|Quechua 7.2 million*'''
SPK=dict(x.split(' ',1) for l in T.split('\n') for x in l.split('|'))
def num(s):
    s=s.strip('*').replace(',','')
    return float(s.split()[0])*(1e9 if 'billion' in s else 1e6 if 'million' in s else 1)
SPN='*Native speakers only, because no count of second-language speakers turned up.'
n=[l[2] for l in json.load(open('page/langs.json'))]
assert set(n)==set(SPK),set(n)^set(SPK)
