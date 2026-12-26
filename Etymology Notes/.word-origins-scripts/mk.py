import json
W=json.load(open('page/words.json'));n=f"{len(W['words']):,}"
CL=[['ph, said “f”','of these words pass through Greek','philosophy, photo, physical','','65'],
['ch, said “k”','pass through Greek','technology, chaos, Christmas','','82'],
['rh','pass through Greek, though only 6 common words have it','rhythm, rhyme, rhetoric','','100'],
['-tion and -sion','come from French or Latin','information, question, position','','100'],
['-ity','come from French or Latin','community, quality, ability','','100'],
['-ment','come from French or Latin','government, moment, treatment','settlement, on an Old English base','96'],
['-ous','come from French or Latin','famous, serious, dangerous','righteous, from Old English','95'],
['-ct','come from French or Latin','fact, project, effect','','99'],
['-que','come from French or Latin','unique, technique, antique','picturesque and baroque came by way of Italian','88'],
['-ette, -eau, -oir','come from French','bureau, cigarette, memoir','','93'],
['sk- at the start','come from Old Norse','sky, skin, skill','skeleton is Greek, sketch and skate are Dutch','47'],
['sh- at the start','come from Old English','she, short, shoe','shock, from French','81'],
['kn- with a silent k','come from Old English','know, knee, knight','knife, from Old Norse','73'],
['wr- with a silent w','come from Old English','write, wrist, wrap','wrong, from Old Norse','88'],
['gh','come from Old English','night, high, enough','though and tight, from Old Norse. Delight is French and only looks the part','84'],
['wh-','come from Old English','what, when, while','whiskey, from Gaelic','79']]
CL=[[a,b,int(e),c,d] for a,b,c,d,e in CL]
ME=[['Read old texts','Find the earliest written uses and follow the spelling and meaning forward. This is called philology.','<b class="h">sad</b> was Old English <i>sæd</i>, “satisfied, full”. Later texts show it drifting to “weary”, then “sorrowful”.'],
['Compare related languages','Line up matching words in sister languages to work out the ancestor. This is the comparative method.','English <b class="h">three</b>, German <i>drei</i>, Latin <i>tres</i> and Sanskrit <i>trayas</i> point back to *tréyes.'],
['Apply sound laws','Sounds shift in regular patterns, so a real match has to follow the pattern. This is where phonetics comes in.','Latin p, t, k match English f, th, h: <i>pater</i> and <b class="h">father</b>, <i>tres</i> and <b class="h">three</b>, <i>cornu</i> and <b class="h">horn</b>.'],
['Track loanwords','Work out who borrowed the word, from whom and when.','<b class="h">friar</b> came from Old French <i>frere</i>, from Latin <i>frater</i>, “brother”.'],
['Break the word into parts','Split off prefixes, suffixes and compounds. This is morphology.','<b class="h">window</b> is Old Norse <i>vindauga</i>: <i>vindr</i> “wind” plus <i>auga</i> “eye”.'],
['Study shifts in meaning','Check that the change in sense is a kind that happens elsewhere. This is semantics.','<b class="h">bead</b> first meant “prayer”, then the small balls used to count prayers.'],
['Use dialects and maps','Regional forms keep older sounds and show where a word spread.','Old English gave southern England <i>ey</i> for “egg”. The Norse form <b class="h">egg</b> spread from the north and won.'],
['Look at the thing itself','History and objects explain names. German scholars call this <i>Wörter und Sachen</i>, “words and things”.','<b class="h">sandwich</b> is named after the Earl of Sandwich, which no sound law could tell you.'],
['Look at how people use it','Everyday use wears words down. This is pragmatics, and it supports the other methods.','<b class="h">goodbye</b> is a worn-down “God be with ye”.'],
['Rule out coincidence','Two words can match by chance, so a lookalike proves nothing on its own.','English <b class="h">have</b> and Latin <i>habere</i> mean the same and look related. They come from different roots.']]
MO=[['Both lips','p b m w','pie, by, my, we','Lips are the easiest to see and copy, which is part of why babies start here: mama, papa.'],
['Lip and teeth','f v','fee, very','Greek <i>ph</i> words landed here. It was once a puff of p, and became f.'],
['Tongue and teeth','θ ð','thin, this','The two “th” sounds. The spelling <i>th</i> hides the difference.'],
['Ridge behind the teeth','t d n s z l','tie, die, no, see, zoo, low','The busiest spot. About 97% of languages have a t and an n.'],
['Just behind the ridge','ʃ ʒ tʃ dʒ ɹ','she, vision, chin, gin, red','Old English <i>sk</i> slid here and became <i>sh</i>. Norse kept <i>sk</i>.'],
['Roof of the mouth','j','yes','The IPA uses j for the y sound, as German spelling does.'],
['Back of the tongue','k ɡ ŋ','key, go, sing','The silent <i>gh</i> in night was once a rasp made here, like German <i>ch</i>.'],
['Throat','h','he','Just breath. Many languages, French included, dropped it.']]
TW=[['Mama and papa','Languages with no link to each other have these. Babies start with lip sounds and an open “ah”, and parents take it as their name. An m turns up in about 97% of languages and a p in about 90%.'],
['Huh?','A 2013 study compared conversations in 10 languages, from Icelandic to Lao to Siwu in Ghana, and found nearly the same word for “what did you say?” in all of them. It argues that the need for a quick, easy sound shaped it separately each time.'],
['Dog and dog','In Mbabaram, an Aboriginal Australian language, the word for dog was <b>dog</b>. It came from an older <i>gudaga</i>. English <b>dog</b> came from Old English <i>docga</i>. Pure coincidence.'],
['Much and mucho','English <b>much</b> goes back to a root meaning “big”. Spanish <b>mucho</b> comes from Latin <i>multus</i>.'],
['Arigato and obrigado','Japanese <b>arigatō</b> grew from <i>arigatai</i>, “rare, hard to come by”. Portuguese <b>obrigado</b> means “obliged”, from Latin. Both say thank you.'],
['Two birds, two eagles','English kills two birds with one stone. Chinese shoots two eagles with one arrow, <b>一箭双雕</b>. The Chinese one comes from an old dynastic history, and there is no known sign that either was translated from the other.'],
['Speak of the devil','Chinese says “speak of Cao Cao and Cao Cao arrives”, after a warlord. The two seem to match by chance, but idioms do travel, so separate origins are likely rather than proven.'],
['Tones','Pitch that changes a word’s meaning seems to have developed separately in East Asia, Africa and the Americas. In Vietnamese, one leading account is that lost consonants left their pitch behind. About 23% of the languages in the sound database are listed with tones.']]
KEY={'r':['rolled r','the trill in Spanish perro'],'ɾ':['tapped r','Spanish pero. Americans say it in “water”'],'ɲ':['ñ (ɲ)','Spanish señor'],'x':['raspy ch (x)','Scottish loch, German Bach'],'ɣ':['soft gh (ɣ)','a voiced version of the ch in loch'],'ʁ':['French r (ʁ)','made at the very back of the mouth'],'ɸ':['two-lip f (ɸ)','like blowing out a candle'],'β':['two-lip v (β)','the soft b in Spanish saber'],'ʔ':['glottal stop (ʔ)','the catch in “uh-oh”'],'q':['deep k (q)','a k made further back'],'ts':['ts','the start of tsar, as one sound'],'dz':['dz','the end of “kids”, as one sound'],'ʎ':['ly (ʎ)','Italian gli'],'ɬ':['hissed l (ɬ)','Welsh ll'],'ɮ':['buzzed l (ɮ)','a voiced version of Welsh ll'],'tɬ':['tl (tɬ)','t released into a hissed l'],'ħ':['strong h (ħ)','h squeezed in the throat'],'ʕ':['throat squeeze (ʕ)','the Arabic letter ayn'],'ɓ':['inward b (ɓ)','b with air drawn slightly in'],'ɗ':['inward d (ɗ)','d with air drawn slightly in'],'kp':['kp','k and p at the same moment'],'ɡb':['gb','g and b at the same moment'],'retro':['curled-tongue sounds','tongue tip curled back, as in Hindi ṭ and ḍ'],'ç':['soft ch (ç)','German ich'],'ejective':['popped consonants','ejectives, made with a pop from the throat'],'click':['clicks','like “tsk-tsk”, used inside words'],'aspirated':['puffed vs plain pairs','a puff of air changes the word. English has both, but never uses them to tell words apart'],'breathy':['breathy consonants','Hindi bh, dh'],'nasalV':['nasal vowels','French bon'],'frontround':['rounded front vowels','French tu, German ü'],'ř':['Czech ř','a rolled r and zh together'],'tense':['tense consonants','Korean ㅃ ㄸ ㄲ'],'ɧ':['Swedish sj (ɧ)','a breathy sh'],'tones':['tones','pitch that changes the meaning of a word']}
FN={'Indo-European':'About 3.2 billion speakers. English is on the Germanic branch.','Sino-Tibetan':'About 1.4 billion speakers.','Niger-Congo':'About 500 million speakers.','Afro-Asiatic':'About 500 million speakers.','Austronesian':'About 325 million speakers, from Madagascar to Hawaii.','Dravidian':'About 250 million speakers.','Turkic':'About 180 million speakers.','Austroasiatic':'About 115 million speakers.','Kra-Dai':'About 80 million speakers. Its “three” is thought to be borrowed from Chinese.','Uralic':'About 21 million speakers.','Families of one or a few':'Five separate families, or none at all.','The Americas':'Three of the many separate families.'}
import chart
ACC=json.load(open('page/acc.json'))
STEP=[['Does it have Greek spelling?','ph, rh or ps. ch said “k”. y in the middle, as in system. Parts like -ology, -gram, poly-, tele-, bio-.'],
['Does a longer word end the French or Latin way?','-tion, -ity, -ment, -ous, -ance, -ence, -age, -ive, -able, -ate, -al, -ic, -ary, -ry, -ure, -or, -ant, -ent, -ice, -ize, -ist, -ct.'],
['Does it look Old English?','kn-, wr-, wh-, sh, th, gh, ck, w, or a final k. Double oo, ee, tt, dd, ll, ff.'],
['Does a longer word end in a, i, o or u?','English rarely ends its own words this way: idea, piano, tsunami.'],
['Does a longer word start with a Latin prefix?','con-, de-, dis-, ex-, in-, inter-, pre-, pro-, re-, sub-, trans-.'],
['Does it have v, j, qu, oi or au, or a soft c or g?','voice, judge, quiet, city, gentle.'],
['Is it one syllable?','Short plain words lean Old English: hand, bone, sun. This is a weak clue, so check it.'],
['Is it longer than that?','Longer words with no other clue lean French or Latin. Also weak, so check it.']]
PG=[['The sounds that count','A <b>phoneme</b> is a sound that can change one word into another. Swap the p in <i>pat</i> for b and you get <i>bat</i>, so p and b are separate phonemes in English.'],
['The same sound, two ways','Hold a hand in front of your mouth and say <i>pin</i>, then <i>spin</i>. Only the first p puffs. English treats both as one p. In Thai and Hindi, that puff makes a different word.'],
['Minimal pairs','Two words that differ in one sound, such as <i>sip</i> and <i>zip</i>. Finding such a pair is how linguists show that two sounds count.'],
['Rules for combining','Each language limits which sounds go together. English ends words in “ng”, as in <i>sing</i>, but never starts one that way. Vietnamese does.'],
['Sounds that change by their neighbors','Latin <i>in-</i> turns to <i>im-</i> before p, b and m: <i>impossible</i>, <i>imbalance</i>. The lips get ready early for the next sound.'],
['Why it helps with word origins','A combination that breaks the rules hints at a loan. English does not start its own words with “ts”, so <i>tsunami</i> stands out. It also explains sound laws, since a change hits every word with that sound.']]
ORD=[['SVO','Doer, action, thing','SVO','English is here. So are most of its sources in modern form, French included.','I eat apples'],
['SOV','Doer, thing, action','SOV','The most common order in the atlas: 564 of 1,376 languages, against 488 for the English order. Latin usually leaned this way too.','I apples eat'],
['VSO','Action first','VSO','The verb opens the sentence.','Eat I apples'],
['VOS','Action first, doer last','VOS','Rare: 25 languages in the atlas.','Eat apples I'],
['split','Verb second, then verb last','SVO','A main sentence puts the verb second. In a clause after a word like “because”, it moves to the end. Old English did much the same.','I eat apples, but “because I apples eat”'],
['free','No single usual order','','Word endings or context show who did what, so the order can shift for emphasis. Old English had such endings. As they wore away, English came to rely on order.','flexible']]
t=open('page/template.html').read()
J=lambda x:json.dumps(x,ensure_ascii=False)
for k,v in {'__B__':f"{ACC['base']:,}",'__ACC__':str(ACC['all']),'__RULES__':J(chart.RULES),'__PEEL__':J(chart.PEEL.pattern),'__ACCR__':J(ACC['r']),'__STEP__':J(STEP),'__PG__':J(PG),'__SY__':J(json.load(open('page/syntax.json'))),'__ORD__':J(ORD),'__N__':n,'__SHARES__':J(W['share']),'__LANGS__':J(json.load(open('page/langs.json'))),'__CLUES__':J(CL),'__METHODS__':J(ME),'__MOUTH__':J(MO),'__TWINS__':J(TW),'__KEY__':J(KEY),'__FN__':J(FN)}.items():t=t.replace(k,v)
open('page/index.html','w').write(t)
json.dump({'CL':CL,'ME':ME,'MO':MO,'TW':TW,'KEY':KEY,'FN':FN,'STEP':STEP,'PG':PG,'ORD':ORD},open('page/content.json','w'),ensure_ascii=False)
