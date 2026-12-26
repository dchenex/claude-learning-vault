import json
W=json.load(open('page/words.json'));n=f"{len(W['words']):,}"
CL=[['ph, said “f”','of these words pass through Greek','philosophy, photo, physical','','65'],
['ch, said “k”','pass through Greek','technology, chaos, Christmas','','82'],
['rh','pass through Greek, though only 6 common words have it','rhythm, rhyme, rhetoric','','100'],
['-tion and -sion','come from French or Latin','information, question, position','','100'],
['-ity','come from French or Latin','community, quality, ability','','100'],
['-ment','come from French or Latin','government, moment, treatment','settlement, on an Old English base','95'],
['-ous','come from French or Latin','famous, serious, dangerous','righteous, from Old English','95'],
['-ct','come from French or Latin','fact, project, effect','','97'],
['-que','come from French or Latin','unique, technique, antique','picturesque, by way of Italian','94'],
['-ette, -eau, -oir','come from French','bureau, cigarette, memoir','','93'],
['sk- at the start','come from Old Norse','sky, skin, skill','skeleton is Greek, sketch and skate are Dutch','59'],
['sh- at the start','come from Old English','she, short, shoe','shock, from French','86'],
['kn- with a silent k','come from Old English','know, knee, knight','knife, from Old Norse','73'],
['wr- with a silent w','come from Old English','write, wrist, wrap','wrong, from Old Norse','88'],
['gh','come from Old English','night, high, enough','though and tight, from Old Norse. Delight is French and only looks the part','84'],
['wh-','come from Old English','what, when, while','whiskey, from Gaelic','79']]
CL=[[a,b,int(e),c,d,'Greek' if 'Greek' in b else 'Old Norse' if 'Norse' in b else 'Old English' if 'Old English' in b else 'French and Latin'] for a,b,c,d,e in CL]
CL.sort(key=lambda c:['Old English','Old Norse','French and Latin','Greek'].index(c[5]))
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
['Ridge behind the teeth','t d n s z l','tie, die, no, see, zoo, low','The busiest spot. Nearly every language has some kind of t and n.'],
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
KEY={'r':['rolled r','the trill in Spanish perro'],'ɾ':['tapped r','Spanish pero. Americans say it in “water”'],'ɲ':['ñ (ɲ)','Spanish señor'],'x':['raspy ch (x)','Scottish loch, German Bach'],'ɣ':['soft gh (ɣ)','a voiced version of the ch in loch'],'ʁ':['French r (ʁ)','made at the very back of the mouth'],'ɸ':['two-lip f (ɸ)','like blowing out a candle'],'β':['two-lip v (β)','the soft b in Spanish saber'],'ʔ':['glottal stop (ʔ)','the catch in “uh-oh”'],'q':['deep k (q)','a k made further back'],'ts':['ts','the start of tsar, as one sound'],'dz':['dz','the end of “kids”, as one sound'],'ʎ':['ly (ʎ)','Italian gli'],'ɬ':['hissed l (ɬ)','Welsh ll'],'ɮ':['buzzed l (ɮ)','a voiced version of Welsh ll'],'tɬ':['tl (tɬ)','t released into a hissed l'],'ħ':['strong h (ħ)','h squeezed in the throat'],'ʕ':['throat squeeze (ʕ)','the Arabic letter ayn'],'ɓ':['inward b (ɓ)','b with air drawn slightly in'],'ɗ':['inward d (ɗ)','d with air drawn slightly in'],'kp':['kp','k and p at the same moment'],'ɡb':['gb','g and b at the same moment'],'retro':['curled-tongue sounds','tongue tip curled back, as in Hindi ṭ and ḍ'],'ç':['soft ch (ç)','German ich'],'ejective':['popped consonants','ejectives, made with a pop from the throat'],'click':['clicks','like “tsk-tsk”, used inside words'],'aspirated':['puffed vs plain pairs','a puff of air changes the word. English has both, but never uses them to tell words apart'],'breathy':['breathy consonants','Hindi bh, dh'],'nasalV':['nasal vowels','French bon'],'frontround':['rounded front vowels','French tu, German ü'],'ʝ':['Spanish y (ʝ)','a buzzing y, as in yo'],'ʂ':['Mandarin sh (ʂ)','sh with the tongue tip further back'],'ʈ':['curled t (ʈ)','Hindi ṭ'],'ɖ':['curled d (ɖ)','Hindi ḍ'],'ɽ':['curled tap (ɽ)','Hindi ṛ'],'ɳ':['curled n (ɳ)','Hindi ṇ'],'ʋ':['v/w blend (ʋ)','the one Hindi sound that covers both v and w'],'ɴ':['deep n (ɴ)','the n that ends Japanese san'],'pf':['pf','the start of German Pferd, as one sound'],'ɥ':['front w (ɥ)','the glide in French huit'],'emphatic':['heavy consonants','t, d, s and th said with the back of the tongue pulled back'],'soft':['soft consonants','most consonants come in plain and soft pairs, the soft ones said with a y-like tongue'],'ř':['Czech ř','a rolled r and zh together'],'tense':['tense consonants','Korean ㅃ ㄸ ㄲ'],'ɧ':['Swedish sj (ɧ)','a breathy sh'],'tones':['tones','pitch that changes the meaning of a word']}
FN={'Indo-European':'About 3.2 billion native speakers. English is on the Germanic branch.','Sino-Tibetan':'About 1.4 billion native speakers.','Niger-Congo':'About 500 million native speakers.','Afro-Asiatic':'About 500 million native speakers.','Austronesian':'About 325 million native speakers, from Madagascar to Hawaii.','Dravidian':'About 250 million native speakers.','Turkic':'About 180 million native speakers.','Austroasiatic':'About 115 million native speakers.','Kra-Dai':'About 80 million native speakers.','Uralic':'About 21 million native speakers.','Families of one or a few':'Five separate families, or none at all.','The Americas':'Three of the many separate families.'}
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
ORD=[['SVO','SVO: subject, verb, object','SVO','English is here, along with modern French. Danish, Swedish, Norwegian and Icelandic also keep the verb second when something other than the subject comes first.','I eat apples'],
['SOV','SOV: subject, object, verb','SOV','The most common order in the atlas: 564 of 1,376 languages, against 488 for SVO. Latin usually leaned this way too.','I apples eat'],
['VSO','VSO: verb, subject, object','VSO','The verb opens the sentence. Arabic here means the formal, written kind. Everyday spoken Arabic leans toward SVO.','Eat I apples'],
['VOS','VOS: verb, object, subject','VOS','Rare: 25 languages in the atlas.','Eat apples I'],
['split','SVO, then SOV after words like “because”','SVO','A main sentence puts the verb second. After a word like “because”, the verb moves to the end. Old English was partly like this.','I eat apples, … because I apples eat'],
['free','No single usual order','','Word endings or context show who did what, so the order can shift for emphasis. Old English had such endings. As they wore away, English came to rely on order.','flexible']]
Y,B,P,L,G_='#ffd24a','#a3daf4','#ffc9c2','#c9c6ea','#8fe0c8'
nd=lambda id,c,r,t,p,l='',bg='',s=0:dict(id=id,c=c,r=r,t=t,p=p,l=l,bg=bg,s=s)
PL=[['Both lips','p b m','The lips close or nearly touch.','Lips are the easiest to see and copy, which is part of why babies start here: <b>mama</b>, <b>papa</b>.','Bilabial'],
['Lip and teeth','f v','The lower lip touches the upper teeth.','Greek <i>ph</i> words landed here. It was once a puff of p, and became f.','Labiodental'],
['Tongue and teeth','θ ð','The tongue tip meets the teeth: <i>thin</i>, <i>this</i>.','Rare worldwide. Each of these turns up in only about 1 language in 20.','Dental'],
['Ridge behind the teeth','t d n s z l ɹ','The tongue tip meets the bumpy ridge.','The busiest spot. Nearly every language has some kind of t and n.','Alveolar'],
['Just behind the ridge','ʃ ʒ','The tongue pulls back a little: <i>she</i>, <i>vision</i>.','Old English <i>sk</i> slid here and became <i>sh</i>. Norse kept <i>sk</i>.','Postalveolar'],
['Tongue curled back','ʈ ɖ','The tip curls up toward the roof of the mouth.','Common in India. Hindi keeps these apart from plain t and d.','Retroflex'],
['Roof of the mouth','j ɲ','The middle of the tongue rises: <i>yes</i>, Spanish <i>señor</i>.','The IPA uses j for the y sound, as German spelling does.','Palatal'],
['Soft palate','k ɡ ŋ','The back of the tongue rises: <i>key</i>, <i>go</i>, <i>sing</i>.','The silent <i>gh</i> in <i>night</i> was once a rasp made near here, like German <i>ch</i>.','Velar'],
['Uvula','q ʁ','The back of the tongue meets the bit that dangles.','French r is made here.','Uvular'],
['Upper throat','ħ ʕ','The throat itself squeezes.','Arabic uses both of these.','Pharyngeal'],
['Vocal cords','h ʔ','Only breath, or a full stop, as in <i>uh-oh</i>.','French lost its h, though the spelling keeps it.','Glottal']]
GR=[['Plosive','air blocked, then released; also called a stop',['p b','','','t d','','ʈ ɖ','c ɟ','k ɡ','q ɢ','','ʔ']],
['Nasal','air through the nose',['- m','- ɱ','','- n','','- ɳ','- ɲ','- ŋ','- ɴ','x','x']],
['Trill','rolled',['- ʙ','','','- r','','','','x','- ʀ','','x']],
['Tap or flap','one quick touch',['','- ⱱ','','- ɾ','','- ɽ','','x','','','x']],
['Fricative','squeezed through a gap',['ɸ β','f v','θ ð','s z','ʃ ʒ','ʂ ʐ','ç ʝ','x ɣ','χ ʁ','ħ ʕ','h ɦ']],
['Lateral fricative','squeezed past the sides',['x','x','','ɬ ɮ','','','','','','x','x']],
['Approximant','almost touching',['','- ʋ','','- ɹ','','- ɻ','- j','- ɰ','','','x']],
['Lateral approximant','flows past the sides',['x','x','','- l','','- ɭ','- ʎ','- ʟ','','x','x']]]
EX={'p': 'pie', 'b': 'by', 't': 'tie', 'd': 'die', 'k': 'key', 'ɡ': 'go', 'm': 'my', 'n': 'no', 'ŋ': 'sing', 'f': 'fee', 'v': 'very', 'θ': 'thin', 'ð': 'this', 's': 'see', 'z': 'zoo', 'ʃ': 'she', 'ʒ': 'vision', 'h': 'he', 'ɹ': 'red', 'j': 'yes', 'l': 'low', 'ʔ': 'the catch in uh-oh', 'r': 'rolled r, Spanish perro', 'ɾ': 'tapped r, Spanish pero; also the American t in water', 'ɲ': 'Spanish señor', 'x': 'Scottish loch', 'ɣ': 'a voiced loch sound, Greek gamma', 'ʁ': 'French r', 'ɸ': 'like blowing out a candle; the f in Japanese Fuji', 'β': 'the soft b in Spanish saber', 'q': 'a k made further back, Arabic qāf', 'ɬ': 'Welsh ll', 'ɮ': 'a buzzed Welsh ll, in Zulu', 'ħ': 'Arabic ḥ', 'ʕ': 'Arabic ayn', 'ç': 'German ich', 'ʈ': 'a t with the tongue tip curled back, Hindi ṭ', 'ɖ': 'a d with the tongue tip curled back, Hindi ḍ', 'c': 'close to a k and y at once, Hungarian ty', 'ɟ': 'close to a g and y at once, Hungarian gy', 'ɢ': 'a g made further back', 'ɱ': 'the m many people say in comfort, just before the f', 'ɳ': 'an n with the tongue tip curled back, Hindi ṇ', 'ɴ': 'an n made further back, the end of Japanese san', 'ʙ': 'the lips trill, like brr when you are cold', 'ʀ': 'a trill at the uvula, one way to say r in German', 'ⱱ': 'the lower lip flicks past the teeth, in some central African languages', 'ɽ': 'a quick tap with the tongue curled back, Hindi ṛ', 'ʂ': 'Mandarin sh', 'ʐ': 'a buzzed Mandarin sh', 'ʝ': 'a buzzing y, Spanish yo', 'χ': 'a loch sound made further back, Welsh ch', 'ɦ': 'the h many people say in ahead', 'ʋ': 'between v and w, Hindi v', 'ɻ': 'an r with the tongue tip curled back, as some Americans say red', 'ɰ': 'a w said without rounding the lips', 'ɭ': 'an l with the tongue tip curled back, Tamil ḷ', 'ʎ': 'close to lli in million, Italian gli', 'ʟ': 'an l made with the back of the tongue, very rare'}
NT={'Spanish': 'Most of Spain does use the th in “thin”. Latin America does not.', 'Arabic': 'This is formal, standard Arabic. Everyday Arabic varies: Egyptians do say the g in “go”.', 'Mandarin': 'Pinyin b, d and g are really p, t and k without the puff of air. Its h is often the raspy ch.', 'Russian': 'Russian sh and zh are made a little further back than in English.', 'Japanese': 'The usual r is one quick tap, which is why English r and l can sound alike to Japanese speakers.', 'German': 'English w is missing. The German letter w is said as v.', 'French': 'ch as in “chin” and ng as in “sing” turn up only in borrowed words.', 'Hindi': 'f and z came in with borrowed words.'}
VW=[[0,0,'i','y','see',''],[.5,0,'ɨ','ʉ','',''],[1,0,'ɯ','u','','too'],[.2,1/6,'ɪ','ʏ','sit',''],[.84,1/6,'ʊ','','book',''],[0,1/3,'e','ø','',''],[.5,1/3,'ɘ','ɵ','',''],[1,1/3,'ɤ','o','',''],[.5,.5,'ə','','about',''],[0,2/3,'ɛ','œ','bed',''],[.5,2/3,'ɜ','ɞ','',''],[1,2/3,'ʌ','ɔ','cup','law'],[0,5/6,'æ','','cat',''],[.5,5/6,'ɐ','','',''],[0,1,'a','ɶ','',''],[1,1,'ɑ','ɒ','father','']]
# box: id, column, rows, name, examples, detail|quick test ([word] is tappable), color. CLUE: spelling sign | what the words are about
ND=[nd('w',1,'1/7','Your word','How did it get here?','Find its oldest written form and date first. Then ask how it got into English. Check the spelling, then ask what the word is about. If both point the same way, trust your guess more.'),
nd('inh',2,'1/2','Always here','<i>water, night, house</i>','Already in Old English. Short plain words are the hardest to tell by spelling, and most of them belong here.|German has a cousin that looks alike: [water] and <i>Wasser</i>, [house] and <i>Haus</i>.',Y),
nd('pgm',4,'1/2','Proto-Germanic','','Never written down. It was rebuilt by comparing [water], German <i>Wasser</i> and Norse <i>vatn</i>.',Y),
nd('pie',5,'2/6','Proto-Indo-European','','The oldest layer anyone can rebuild, from about 4000 BC. Sounds must match by rule, as in [father] and Latin <i>pater</i>.',L),
nd('bor',2,'2/5','Borrowed','','It turns up after English met the people who had it, in a matching form and meaning.',B),
nd('on',3,'2/3','Old Norse','<i>sky, egg, knife</i>','Brought by Vikings, from the 800s.|It has an sh- twin from Old English: [skirt] and [shirt].',Y),
nd('nl',3,'3/4','Dutch or German','<i>deck, boss, lager</i>','Brought by sailors, traders and brewers.|It names something sailors, brewers or painters would talk about: [skipper], [landscape].',Y),
nd('fr',3,'4/5','French','<i>court, beef, chef</i>','Brought by the Normans, from 1066. Most of it goes back to Latin.|There is a plainer Old English word beside it: [beef] and [cow], [liberty] and [freedom].',B),
nd('la',4,'3/5','Latin','<i>exit, fact, video</i>','Straight from church and scholars, or through French.|It is long, and you would sooner write it than say it: [terminate] for [end].',B),
nd('gr',4,'4/6','Greek','<i>photo, chaos, logic</i>','Often passed along through Latin.|It splits into Greek roots: [photograph] is light plus write.',G_),
nd('far',3,'5/6','Everywhere else','<i>piano, tsunami</i>','Picked up through trade, travel and food.|It names a thing from that place: [piano] from Italy, [tsunami] from Japan.',P),
nd('made',2,'5/6','Made in English','<i>sunflower, brunch, buzz</i>','Joined, cut short, blended, named after someone, or copied from a sound. Nothing older matches.|You can split it, or name the person: [sunflower], [brunch], [sandwich].',P),
nd('unk',2,'6/7','Nobody knows','<i>boy, bad, big</i>','No theory has enough evidence.',L)]
CLUE={'inh':'kn-, wr-, wh-, sh-, gh, th|body, family, home, farm','pgm':'|the unwritten parent of English, German and Norse','pie':'|the oldest layer, rebuilt from sounds that match','bor':'|a matching word in another language','on':'sk-, or a hard g or k|plain everyday words','nl':'no sure sign|ships, trade, beer, painting','fr':'-age, -ance, -ment, -que|law, cooking, fashion, war','la':'-tion, -ity, -ate, -ct, -ous|school, church, science','gr':'ph, rh, ps-, ch as “k”|medicine, theater, ideas','far':'ends in a, i, o or u|food, music, animals, clothes','made':'two words, or cut short|inventions, brands, slang','unk':'|no match in any language'}
for _x in ND:_x['k']=CLUE.get(_x['id'],'|').split('|')
ED=['w inh','w bor','w made','w unk','inh pgm','pgm pie','bor on','bor nl','bor fr','bor far','bor gr','on pgm','nl pgm','fr la','la gr','la pie','gr pie'];ED=[e.split() for e in ED]
t=open('page/template.html').read()
J=lambda x:json.dumps(x,ensure_ascii=False)
from speakers import SPK,SPN
from made import MADE
from roots import LAT,GRE,OLD
for k,v in {'__ROOTS__':J([['From Latin','#a3daf4',LAT],['From Greek','#8fe0c8',GRE],['From Old English','#ffd24a',OLD]]),'__MADE__':J(MADE),'__NT__':J(NT),'__SPK__':J(SPK),'__SPN__':SPN,'__BOX__':J([[528,48,205,130,'Europe below'],[762,115,298,265,'Asia below']]),'__PL__':J(PL),'__GR__':J(GR),'__EX__':J(EX),'__VW__':J(VW),'__MAP__':open('page/map.json').read(),'__ND__':J(ND),'__ED__':J(ED),'__ACS__':str(ACC['r']['short']),'__B__':f"{ACC['base']:,}",'__ACC__':str(ACC['all']),'__RULES__':J(chart.RULES),'__PEEL__':J(chart.PEEL.pattern),'__ACCR__':J(ACC['r']),'__STEP__':J(STEP),'__PG__':J(PG),'__SY__':J(json.load(open('page/syntax.json'))),'__ORD__':J(ORD),'__N__':n,'__SHARES__':J(W['share']),'__LANGS__':J(json.load(open('page/langs.json'))),'__CLUES__':J(CL),'__METHODS__':J(ME),'__MOUTH__':J(MO),'__TWINS__':J(TW),'__KEY__':J(KEY),'__FN__':J(FN)}.items():t=t.replace(k,v)
open('page/index.html','w').write(t)
json.dump({'CL':CL,'ME':ME,'MO':MO,'TW':TW,'KEY':KEY,'NT':NT,'PL':PL,'CLUE':CLUE,'FN':FN,'STEP':STEP,'ND':ND,'PG':PG,'ORD':ORD},open('page/content.json','w'),ensure_ascii=False)
