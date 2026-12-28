import re,json,datetime,html,sys
R=sys.argv[1]
B='BACK'
IN,SKY,YEL,SEA,PINK,W='#1c1a52','#a3daf4','#ffd24a','#0b5f7d','#ffc9c2','#ffffff'
RED='#b0103c'
def e(n,x,note='',tag='',**k): return dict(n=n,x=x,note=note,tag=tag)
def draw(d,ink,hi):
    x=re.sub(r'\[(.+?)\]',lambda m:f'<b style="color: {hi}; font-weight: 800">{m[1]}</b>',d['x'])
    g=f'<span style="font-size: 23px; font-weight: 700; padding: 1px 10px; border: 2px solid {ink}; border-radius: 20px; margin-right: 8px">Backronym</span>' if d['tag'] else ''
    nt=f'<p style="margin: 6px 0 0; font-size: 30px; line-height: 1.28">{g}{d["note"]}</p>' if d['note'] else ''
    return f'''<div><h3 style="margin: 0; font: 400 56px/1.1 'Bowlby One', 'Arial Black', sans-serif">{d["n"]}</h3>
<p style="margin: 5px 0 0; font-size: 33px; line-height: 1.2; font-weight: 600">{x}</p>{nt}</div>'''
def panel(bg,title,sub,art,items):
    dark=bg in (IN,SEA,VIO,CRI); ink=W if dark else IN; hi=YEL if dark else RED
    span={7:'grid-column: 2; grid-row: 4 / 6; ',8:'grid-column: span 2; ',9:''}[len(items)]
    return f'''<section style="background: {bg}; color: {ink}; min-height: 0; box-sizing: border-box; padding: 50px 44px 36px 64px; display: flex; flex-direction: column; gap: 28px">
<div><h2 style="margin: 0; font: 400 74px/1.08 'Bowlby One', 'Arial Black', sans-serif">{title}</h2><p style="margin: 8px 0 0; font-size: 33px; line-height: 1.35">{sub}</p></div>
<div style="flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(4, minmax(0, 1.09fr)) minmax(0, .82fr); column-gap: 40px; row-gap: 22px">
{chr(10).join(draw(d,ink,hi) for d in items)}
<div style="{span}display: flex; align-items: center; justify-content: center">{art}</div>
</div></section>'''
dk={}
VIO,CRI='#3a3870','#8c0c30'
space=[e('NASA','[N]ational [A]eronautics and [S]pace [A]dministration','The US space agency, opened in 1958',**dk),
e('SETI','[S]earch for [E]xtra[T]errestrial [I]ntelligence','Listening for signals from other worlds',**dk),
e('WIMP','[W]eakly [I]nteracting [M]assive [P]article','A dark matter candidate; its rival, MACHO, was named in reply',**dk),
e('MACHO','[MA]ssive [C]ompact [H]alo [O]bject','The rival dark matter candidate: dim, heavy things such as black holes',**dk)]
sky=[e('RADAR','[RA]dio [D]etection [A]nd [R]anging','Also reads the same backward',**dk),e('BASE jumping','[B]uilding, [A]ntenna, [S]pan, [E]arth','The four kinds of things people jump from',size=41)]
land=[e('LIDAR','[LI]ght [D]etection [A]nd [R]anging',"Radar’s cousin that uses laser light",**dk),e('Navy SEALs','[SE]a, [A]ir, [L]and','The three places they operate',**dk)]
sea=[e('SONAR','[SO]und [NA]vigation and [R]anging',"Radar’s underwater cousin",**dk),e('SCUBA','[S]elf-[C]ontained [U]nderwater [B]reathing [A]pparatus')]
doc=[e('ACHOO','[A]utosomal Dominant [C]ompelling [H]elio-[O]phthalmic [O]utburst','The photic sneeze reflex: sneezing when you suddenly see bright light, like the sun',B),
e('APGAR score','[A]ppearance, [P]ulse, [G]rimace, [A]ctivity, [R]espiration','The newborn check, named for Dr. Virginia Apgar; the words came later',B,size=42),
e('EKG','[E]lektro[K]ardio[G]ramm','German for electrocardiogram, which is why it has a K; also called an ECG'),
e('CAT scan','[C]omputed [A]xial [T]omography','X-ray slices built into a 3D picture; now usually just CT'),
e('MRI','[M]agnetic [R]esonance [I]maging','A body scan that uses magnets and radio waves, not X-rays'),
e('CPAP','[C]ontinuous [P]ositive [A]irway [P]ressure','The machine that treats sleep apnea'),
e('CRISPR','[C]lustered [R]egularly [I]nterspaced [S]hort [P]alindromic [R]epeats','The bacterial defense behind gene editing')]
tech=[e('CAPTCHA','[C]ompletely [A]utomated [P]ublic [T]uring test to tell [C]omputers and [H]umans [A]part','A contrived acronym, made to sound like “capture”'),
e('GIF','[G]raphics [I]nterchange [F]ormat','Its creator says it like “jif”'),
e('JPEG','[J]oint [P]hotographic [E]xperts [G]roup','The photo format is named after the committee that made it'),
e('QR code','[Q]uick [R]esponse','Invented in Japan in 1994 to track car parts'),
e('SIM card','[S]ubscriber [I]dentity [M]odule','The chip that ties a phone to your number'),
e('USB','[U]niversal [S]erial [B]us','One plug meant to replace many different ones'),
e('URL','[U]niform [R]esource [L]ocator','A web address'),
e('Modem','[MO]dulator-[DEM]odulator','A blend of two words; it turns data into signals and back'),
e('ATM','[A]utomated [T]eller [M]achine','So “ATM machine” says machine twice')]
day=[e('RSVP',"[R]épondez [S]’il [V]ous [P]laît",'French for “please reply”, so “please RSVP” says please twice'),
e('AM / PM','[A]nte [M]eridiem / [P]ost [M]eridiem','Latin for before midday and after midday'),
e('ZIP code','[Z]one [I]mprovement [P]lan','Introduced by the US Post Office in 1963'),
e('AMBER Alert','[A]merica’s [M]issing: [B]roadcast [E]mergency [R]esponse','Named for Amber Hagerman; the words were fitted to her name later',B,size=42),
e('CARE package','[C]ooperative for [A]merican [R]emittances to [E]urope','Began as food parcels sent after World&nbsp;War&nbsp;II',size=40),
e('MRE','[M]eal, [R]eady-to-[E]at','The packaged rations US troops eat in the field',**dk),
e('VIN','[V]ehicle [I]dentification [N]umber','So “VIN number” says number twice')]
stuff=[e('3M','[M]innesota [M]ining and [M]anufacturing','The three Ms; it started out as a mining company'),
e('LEGO','[LE]g [GO]dt','Danish for “play well”; more of a blend than a strict acronym'),
e('WD-40','[W]ater [D]isplacement, [40]th formula','It took 40 tries to get right'),
e('EPCOT','[E]xperimental [P]rototype [C]ommunity [O]f [T]omorrow','Walt Disney first planned it as a real city'),
e('PTFE','[P]oly[T]etra[F]luoro[E]thylene','Better known as Teflon, the nonstick coating'),
e('PVC','[P]oly[V]inyl [C]hloride','The plastic in white plumbing pipes'),
e('TASER','[T]homas [A]. [S]wift’s [E]lectric [R]ifle','Named after a Tom Swift adventure book'),
e('Vantablack','[V]ertically [A]ligned [N]ano[T]ube [A]rray + [black]','An extremely dark black coating',size=42),
e('HEPA filter','[H]igh-[E]fficiency [P]articulate [A]ir','The fine filter in air purifiers and vacuums',size=42),
e('LASER','[L]ight [A]mplification by [S]timulated [E]mission of [R]adiation')]
fakes=[e('SOS','People say: Save Our Souls, or Save Our Ship','<b>Really:</b> a Morse code distress signal <span style="white-space: nowrap">(··· − − − ···)</span>, picked because it is easy to send and recognize'),
e('Adidas','People say: All Day I Dream About Sports','<b>Really:</b> the founder’s name, Adi Dassler'),
e('Wiki','People say: What I Know Is','<b>Really:</b> the Hawaiian word for “quick”'),
e('Wi-Fi','People say: Wireless Fidelity','<b>Really:</b> a made-up brand name that plays on <span style="white-space: nowrap">“hi-fi”</span>'),
e('Ping','People say: Packet InterNet Groper','<b>Really:</b> the sound of sonar, which its author had in mind when he named the network tool'),
e('SCRAM','People say: Safety Control Rod Axe Man','<b>Really:</b> plain slang for “get out fast”, borrowed as the name for an emergency nuclear reactor shutdown'),
e('Mayday','People say: nothing specific, but it is often taken for a code','<b>Really:</b> the French “m’aider”, meaning “help me”')]
sv=lambda w,h,b:f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="flex: none">{b}</svg>'
a_doc=sv(440,130,f'<path d="M0 75H110l14-20 14 20h24l10 14 20-84 22 118 16-48h30l16-24 16 24H440" fill="none" stroke="{RED}" stroke-width="8" stroke-linejoin="round"/>')
a_tech=sv(330,130,f'<path d="M12 6h64l26 26v86a8 8 0 0 1-8 8H12a8 8 0 0 1-8-8V14a8 8 0 0 1 8-8z" fill="{IN}"/><rect x="24" y="52" width="58" height="50" rx="8" fill="{YEL}"/><path d="M24 77h20M62 77h20M53 52v14M53 88v14" stroke="{IN}" stroke-width="4"/><circle cx="53" cy="77" r="10" fill="none" stroke="{IN}" stroke-width="4"/><rect x="128" y="42" width="58" height="46" fill="{SKY}" stroke="{IN}" stroke-width="6"/><rect x="140" y="54" width="10" height="10" fill="{IN}"/><rect x="140" y="70" width="10" height="10" fill="{IN}"/><rect x="183" y="30" width="84" height="70" rx="8" fill="{RED}"/><path d="M267 65H330" stroke="{IN}" stroke-width="12"/>')
a_day=sv(240,140,f'<rect x="4" y="8" width="228" height="126" rx="6" fill="{W}" stroke="{IN}" stroke-width="6"/><path d="M7 12l111 72L229 12" fill="none" stroke="{IN}" stroke-width="6" stroke-linejoin="round"/><circle cx="118" cy="84" r="24" fill="{RED}"/><path d="M107 84l8 9 15-17" fill="none" stroke="{W}" stroke-width="5"/>')
def brick(x,y,n,c,d): return ''.join(f'<rect x="{x+12+i*36}" y="{y-10}" width="22" height="12" fill="{d}"/>' for i in range(n))+f'<rect x="{x}" y="{y}" width="{n*36+10}" height="42" fill="{c}"/><rect x="{x}" y="{y+34}" width="{n*36+10}" height="8" fill="{d}"/>'
a_stuff=sv(300,140,brick(20,96,4,RED,'#860a2c')+brick(174,96,3,YEL,'#e0ab16')+brick(92,54,4,IN,'#0f0d36')+brick(56,12,2,W,'#d5e6ef'))
cloud=lambda x,y,k:f'<path transform="translate({x} {y}) scale({k})" d="M0 50a25 25 0 0 1 14-46 36 36 0 0 1 66-6 28 28 0 0 1 40 18 18 18 0 0 1 0 34z" fill="#fff"/>'
def fish(x,y,c,k=1): return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0q22-20 48 0l16-12v24L48 0q-26 20-48 0z" fill="{c}"/><circle cx="12" cy="-2" r="2.5" fill="{IN}"/></g>'
wave='M0 830'+'q25 -24 50 0t50 0'*12+'V1270H0z'
crime=[e('APB','[A]ll-[P]oints [B]ulletin','A police alert sent out to every station and officer',**dk),
e('BOLO','[B]e [O]n the [L]ook[O]ut','Another name for much the same police alert as an APB',**dk),
e('CI','[C]onfidential [I]nformant','The snitch',**dk),
e('M.O.','[M]odus [O]perandi','Latin for “way of operating”; a criminal’s usual method',**dk),
e('SWAT','[S]pecial [W]eapons [A]nd [T]actics','Police units for high-risk situations',**dk),
e('Unsub','[UN]known [SUB]ject','A blend; what the FBI calls a suspect it can’t name yet',**dk)]
eng=[e('FMEA','[F]ailure [M]ode and [E]ffects [A]nalysis','Listing every way a design could fail before it does',**dk),
e('MOSFET','[M]etal-[O]xide-[S]emiconductor [F]ield-[E]ffect [T]ransistor','The tiny switch that computer chips hold by the billions',**dk),
e('PID controller','[P]roportional-[I]ntegral-[D]erivative','The math that keeps cruise control at a steady speed',**dk),
e('SCADA','[S]upervisory [C]ontrol [A]nd [D]ata [A]cquisition','The systems that run power grids and water plants',**dk),
e('Tokamak','[TO]roidal’naya [KA]mera s [MA]gnitnymi [K]atushkami','Russian for “toroidal chamber with magnetic coils”; a doughnut-shaped fusion reactor',**dk)]
new=[e('Quasar','[QUAS]i-stell[AR] radio source','A blend; a hugely bright galaxy core',**dk),
e('CERN','[C]onseil [E]uropéen pour la [R]echerche [N]ucléaire','French name of the lab with the giant particle collider',**dk),
e('FPGA','[F]ield-[P]rogrammable [G]ate [A]rray','A chip you can rewire after it is built',**dk),
e('MEMS','[M]icro-[E]lectro[M]echanical [S]ystems','Microscopic machines, like the motion sensor in a phone',**dk),
e('FAST','[F]ace, [A]rms, [S]peech, [T]ime','How to spot a stroke'),
e('TENS unit','[T]ranscutaneous [E]lectrical [N]erve [S]timulation','The sticky pads that buzz sore muscles'),
e('DOA','[D]ead [O]n [A]rrival','Also used for ideas that never had a chance and gadgets broken out of the box'),
e('BASIC','[B]eginner’s [A]ll-purpose [S]ymbolic [I]nstruction [C]ode','The 1964 language made so anyone could program'),
e('BIOS','[B]asic [I]nput/[O]utput [S]ystem','The first thing a PC runs when you turn it on'),
e('RAID','[R]edundant [A]rray of [I]nexpensive [D]isks','Many drives acting as one, so most setups survive a dead one; the I was later changed to “Independent”'),
e('VoIP','[Vo]ice over [I]nternet [P]rotocol','Phone calls that travel over the internet'),
e('NFT','[N]on-[F]ungible [T]oken','“Non-fungible” means it can’t be swapped like for like'),
e('NATO','[N]orth [A]tlantic [T]reaty [O]rganization','In French it is OTAN, the same letters backward'),
e('UNESCO','[U]nited [N]ations [E]ducational, [S]cientific and [C]ultural [O]rganization','Keeps the World Heritage list'),
e('FICO score','[F]air, [I]saac and [CO]mpany','Named for two people, Bill Fair and Earl Isaac'),
e('TKO','[T]echnical [K]nock[O]ut','The referee stops the fight, even if nobody is out cold'),
e('MSG','[M]ono[S]odium [G]lutamate','The savory seasoning'),
e('Velcro','[VEL]ours + [CRO]chet','A blend of the French for “velvet” and “hook”; inspired by burrs stuck to a dog'),
e('SITREP','[SIT]uation [REP]ort','A quick update on what is happening',**dk),
e('FUBAR','[F]ouled [U]p [B]eyond [A]ll [R]ecognition','WWII slang; this is the polite version',**dk),
e('MOAB','[M]assive [O]rdnance [A]ir [B]last','Nicknamed the “Mother Of All Bombs”',**dk),
e('RPG','[R]uchnoy [P]rotivotankovy [G]ranatomyot','Russian for a handheld anti-tank grenade launcher; “rocket-propelled grenade” was fitted to the letters later',**dk)]
new+=[e('RFID','[R]adio-[F]requency [ID]entification','The chip in key cards, toll tags and lost pets'),
e('FM radio','[F]requency [M]odulation','The sound rides on tiny changes in the wave’s frequency'),
e('CPR','[C]ardio[P]ulmonary [R]esuscitation','Chest compressions that keep blood moving'),
e('RICE','[R]est, [I]ce, [C]ompression, [E]levation','The old rule for a sprained ankle'),
e('NICU','[N]eonatal [I]ntensive [C]are [U]nit','Said “nick-you”; where the tiniest babies go'),
e('LHC','[L]arge [H]adron [C]ollider','CERN’s 17-mile ring that found the Higgs boson'),
e('ChatGPT','[G]enerative [P]re-trained [T]ransformer','That’s the GPT part, at least'),
e('HTTPS','[H]yper[T]ext [T]ransfer [P]rotocol [S]ecure','The start of nearly every web address'),
e('DARPA','[D]efense [A]dvanced [R]esearch [P]rojects [A]gency','The Pentagon lab, first called ARPA, that funded the early internet'),
e('ASMR','[A]utonomous [S]ensory [M]eridian [R]esponse','The tingles some people get from whispers and tapping'),
e('BAU','[B]ehavioral [A]nalysis [U]nit','The FBI’s profilers'),
e('Nitinol','[NI]ckel [TI]tanium [N]aval [O]rdnance [L]aboratory','The metal that springs back to its old shape when heated')]
al={}
for l in (space,sky,land,sea,doc,tech,day,stuff,new,eng,crime):
    for x in l: al[x['n']]=x
pick=lambda s:[al.pop(k) for k in s.split('|')]
detect=pick('RADAR|LIDAR|SONAR|SETI|LASER|MEMS|RFID|FM radio')
doctor=pick('APGAR score|EKG|CAT scan|MRI|CPAP|FAST|CPR|NICU')
space_=pick('NASA|CERN|LHC|Tokamak|WIMP|MACHO|Quasar|Vantablack')
day_=pick('RSVP|AM / PM|ZIP code|AMBER Alert|CARE package|VIN|UNESCO|RICE')
files=pick('CAPTCHA|GIF|JPEG|BASIC|BIOS|RAID|NFT|ChatGPT')
conn=pick('USB|URL|HTTPS|QR code|SIM card|Modem|VoIP|ATM')
mil=pick('MRE|Navy SEALs|SITREP|FUBAR|MOAB|RPG|NATO|DARPA')
action=pick('ACHOO|SCUBA|BASE jumping|TKO|MSG|CRISPR|TENS unit|ASMR')
case=pick('APB|BOLO|CI|M.O.|SWAT|Unsub|DOA|BAU')
brands=pick('3M|LEGO|EPCOT|PTFE|Velcro|TASER|FICO score|WD-40')
shop=pick('FMEA|PID controller|SCADA|MOSFET|FPGA|HEPA filter|PVC|Nitinol')
assert not al,al
stars=''.join(f'<circle cx="{1880+(i*197)%700}" cy="{50+(i*131)%520}" r="{2+i%3}"/>' for i in range(34))
planet=f'''<svg aria-hidden="true" width="1740" height="719" viewBox="1100 0 1500 620" style="position: absolute; right: 0; top: 0"><g fill="#fff" opacity=".55">{stars}</g><g transform="translate(860 30) scale(1.45)"><circle cx="1080" cy="130" r="190" fill="{PINK}"/><path d="M1080-60a190 190 0 0 1 0 380 250 250 0 0 0 0-380z" fill="#f09d97"/><path d="M905 200q150 60 365-90" stroke="{RED}" stroke-width="16" fill="none"/><circle cx="1000" cy="70" r="24" fill="#f09d97"/><circle cx="1040" cy="236" r="14" fill="#f09d97"/>
<g transform="translate(838 292) rotate(-24)"><rect x="-92" y="-18" width="62" height="36" fill="{SKY}"/><rect x="30" y="-18" width="62" height="36" fill="{SKY}"/><path d="M-72-18v36M-51-18v36M51-18v36M72-18v36M-92 0h62M30 0h62" stroke="{IN}" stroke-width="3"/><path d="M-30 0h60" stroke="#fff" stroke-width="6"/><rect x="-20" y="-26" width="40" height="52" fill="#fff"/><rect x="6" y="-26" width="14" height="52" fill="#cfdde8"/><path d="M-16 34a16 14 0 0 1 32 0z" fill="{YEL}"/></g></g></svg>'''
vb=lambda w,h,box,b:f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="{box}" style="flex: none; max-height: 100%">{b}</svg>'
A=dict(
doctor=vb(420,130,'0 0 440 130',a_doc.split('>',1)[1].rsplit('<',1)[0]),
conn=vb(400,158,'0 0 330 130',a_tech.split('>',1)[1].rsplit('<',1)[0]),
day=vb(300,175,'0 0 240 140',a_day.split('>',1)[1].rsplit('<',1)[0]),
brands=vb(370,173,'0 0 300 140',a_stuff.split('>',1)[1].rsplit('<',1)[0]),
action=vb(190,200,'760 238 148 184',f'''<g><path d="M772 296a62 54 0 0 1 124 0q-15-12-31 0-15-12-31 0-15-12-31 0-15-12-31 0z" fill="{RED}"/><path d="M772 296l58 66M834 296v60M896 296l-58 66" stroke="{IN}" stroke-width="2.5" fill="none"/><circle cx="834" cy="362" r="8" fill="{IN}"/><path d="M834 370v24M834 376l-14-14M834 376l14-14M834 394l-9 20M834 394l9 20" stroke="{IN}" stroke-width="7" stroke-linecap="round"/></g>
'''),
detect=vb(150,215,'990 218 178 268',f'''<g><path d="M1078 482l26-86 26 86z" fill="{IN}"/><g transform="translate(1104 384) rotate(-38)"><path d="M-62 0a62 46 0 0 0 124 0z" fill="#fff"/><path d="M-62 0a62 46 0 0 0 124 0h-18q-8 32-58 42z" fill="#cfdde8"/><path d="M0 0v-34" stroke="{IN}" stroke-width="6"/><circle cy="-36" r="8" fill="{YEL}"/></g><path d="M1036 322a50 50 0 0 1 34-26M1018 296a84 84 0 0 1 46-34M1000 268a120 120 0 0 1 58-42" stroke="{YEL}" stroke-width="7" fill="none" stroke-linecap="round"/></g>
'''),
space=vb(330,190,'0 0 330 190',f'<ellipse cx="165" cy="95" rx="150" ry="34" fill="none" stroke="{YEL}" stroke-width="12" transform="rotate(-16 165 95)"/><circle cx="165" cy="95" r="74" fill="{PINK}"/><path d="M165 21a74 74 0 0 1 0 148 100 100 0 0 0 0-148z" fill="#f09d97"/><path d="M21 136A150 34 -16 0 0 309 54" fill="none" stroke="{YEL}" stroke-width="12"/><g fill="#fff"><circle cx="40" cy="40" r="4"/><circle cx="290" cy="150" r="4"/><circle cx="262" cy="22" r="3"/></g>'),
files=vb(300,190,'0 0 300 190',f'<rect x="5" y="5" width="290" height="180" rx="10" fill="{SKY}" stroke="{IN}" stroke-width="8"/><path d="M5 44h290V15a10 10 0 0 0-10-10H15A10 10 0 0 0 5 15z" fill="{IN}"/><circle cx="28" cy="25" r="7" fill="{RED}"/><circle cx="52" cy="25" r="7" fill="{YEL}"/><path d="M108 82l-36 32 36 32M192 82l36 32-36 32M168 74l-34 82" fill="none" stroke="{IN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'),
mil=vb(260,200,'0 0 260 200',f'<path d="M88 66Q60 8 130 6t40 74" fill="none" stroke="{YEL}" stroke-width="6" stroke-dasharray="2 10" stroke-linecap="round"/><g transform="rotate(14 90 120)"><rect x="46" y="54" width="82" height="134" rx="38" fill="#cfdde8"/><circle cx="87" cy="76" r="7" fill="{VIO}"/></g><g transform="rotate(-10 170 120)"><rect x="130" y="58" width="82" height="134" rx="38" fill="#fff"/><circle cx="171" cy="80" r="7" fill="{VIO}"/><path d="M150 112h42M150 132h42M150 152h28" stroke="{VIO}" stroke-width="7"/></g>'),
case=vb(280,200,'0 0 280 200',f'<path d="M168 126l72 60" stroke="{YEL}" stroke-width="26" stroke-linecap="round"/><circle cx="116" cy="84" r="72" fill="#fff" stroke="{IN}" stroke-width="14"/><g fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"><path d="M84 118Q74 48 116 48t34 62"/><path d="M102 126Q92 68 116 68t16 58"/><path d="M117 90v34"/></g>'),
shop=vb(260,200,'0 0 260 200',f'<path d="M70 10v180M110 10v180M150 10v180M190 10v180M10 60h240M10 100h240M10 140h240" stroke="{YEL}" stroke-width="10"/><rect x="42" y="32" width="176" height="136" rx="8" fill="{IN}"/><rect x="82" y="66" width="96" height="68" fill="{PINK}"/><circle cx="60" cy="50" r="6" fill="{YEL}"/>'),
fake=vb(330,170,'0 0 330 170',f'<g transform="rotate(-8 165 85)"><rect x="24" y="30" width="282" height="112" rx="12" fill="{PINK}"/><rect x="36" y="42" width="258" height="88" rx="6" fill="none" stroke="{RED}" stroke-width="6"/><text x="165" y="110" text-anchor="middle" font-family="Bowlby One, Arial Black, sans-serif" font-size="66" fill="{RED}">FAKE</text></g>'))
panels=[panel(SEA,'Detection and signals','Send out a signal, or listen for one',A['detect'],detect),
panel(PINK,'At the doctor','Scans, scores and tiny patients',A['doctor'],doctor),
panel(VIO,'Space and physics','From dark matter to one of the darkest coatings',A['space'],space_),
panel(YEL,'Everyday life','Invitations, packages and sprained ankles',A['day'],day_),
panel(W,'Files and code','What computers are made to understand',A['files'],files),
panel(SKY,'Getting connected','Plugs, chips and calls',A['conn'],conn),
panel(VIO,'In uniform','Rations, reports and very large bombs',A['mil'],mil),
panel(PINK,'Body and thrills','Sneezes, jumps and tingles',A['action'],action),
panel(CRI,'On the case','What the police say on the radio and on TV',A['case'],case),
panel(SKY,'Brands and names','Teflon, burrs and a Tom Swift novel',A['brands'],brands),
panel(SEA,'In the workshop','Chips, filters and pipes',A['shop'],shop),
panel(IN,'The impostors','These never stood for anything. The words came later.',A['fake'],fakes)]
body=f'''<div style="width: 4400px; height: 6600px; overflow: hidden; display: flex; flex-direction: column; background: {IN}; font-family: Figtree, system-ui, sans-serif">
<header style="position: relative; flex: none; overflow: hidden; color: {W}; padding: 80px 64px 64px">{planet}
<div style="position: relative"><h1 style="margin: 0; font: 400 200px/1.02 'Bowlby One', 'Arial Black', sans-serif">What the letters<br>stand for</h1>
<p style="margin: 30px 0 0; font-size: 50px; line-height: 1.35">88 acronyms worth remembering, plus 7 impostors that never stood for anything.</p>
<p style="margin: 12px 0 0; font-size: 36px; line-height: 1.4"><b style="color: {YEL}">Backronym</b> means the words were chosen to fit a name or word that was already there.</p></div></header>
<div style="flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(4, minmax(0, 1fr))">
{chr(10).join(panels)}
</div></div>'''
H=int(sys.argv[2])
doc_=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>What the letters stand for</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Figtree:wght@400;600;700;800&display=swap">
<style>
body{{margin:0}}
a{{color:#b0103c}}a:hover{{color:#1c1a52}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":4400,"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
open(R+'/canvas/project/Main.dc.html','w').write(doc_)
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Acronyms infographic","launch":{"view":"canvas"},"pages":[],"boards":{"Main.dc.html":{"x":0,"y":0,"w":4400,"h":H,"title":"Acronyms infographic"}},"order":["Main.dc.html"],"notes":{},"designSystems":[]},open(R+'/canvas/project/canvas.json','w'))
print([len(x) for x in (detect,doctor,space_,day_,files,conn,mil,action,case,brands,shop)],len(fakes))
