import json,re,zlib,collections
W=json.load(open('page/words.json'))['words']
G={'oe','on','nl','de','yi'}
IDX={w[0]:w for w in W}
B=[w for w in W if not w[4] and len(w[0])>1 and w[1].split('.')[0]!='un']
# id, answer, regex, min syllables
RULES=[
['greek','K',r'ph(?!erd|ol)|^rh|rrh|chr|^sch|^tech|^arch|ache$|^ps|^mn|^pn|psych|ology$|ics$|osis$|^s[y][nms]|^hyp[eno]|^c[y]c|^myst|^myth|^dyn|^typ|^gym|^lyr|^poly|^micro|^tele|^bio|^geo|^thes|^theo|^therm|^thera|gram$|crat|^auto.{3}',1],
['ending','R',r'(tion|sion|cion|xion|ity|ment|ous|ance|ence|ancy|ency|ure|age|ive|ible|able|ate|ary|ory|ery|ct|pt|que|ette|eau|oir|ier|ial|ual|al|ant|ent|ice|ise|ize|ify|ude|ute|ine|ic|or|cy|esque|cle|ple|une|use|ion|ain|ist|ism|ue|it|id|et|in)$',2],
['old','G',r'^kn|^wr|^wh|gh(?!ost)|th|^sh|sh$|^s[wnk]|^tw|ck|^w|[a-z]w|k$|ld$|ng$|nk|ll$|lf$|oo|ee|^y|dd|dle$|tle$|tt|bb|gg|[td]en$|ay$',1],
['whole','O',r'[aiou]$',2],
['prefix','R',r'^(ab[^o]|ac|ad|af[^t]|ag[gn]|al[^mlws]|an[ntc]|ap|as[^kh]|at|co|de|dis|di[fv]|ef|e[xm]|en[^dg]|im|in[^nks]|ir|inter|ob|oc|of[f]|op[^e]|per|pre|pro|re[^a]|se[cpr]|sub|suc|suf|sup|sur|tr|un[i]|vi|cir|mis?c|mal|post|non)',2],
['letters','R',r'qu|v|^j|c[eiy]|oi|g[ei]|au|sion',1],
['short','G',r'',-1],
['long','R',r'',2]]
PEEL=re.compile(r'(ly|ness|ful|less|ing|ed|er|est|ship|hood|dom|some|ward|s)$')
def syl(w): 
    w=re.sub(r'([^aeiouyl])es?$',r'\1',w); return max(1,len(re.findall(r'[aeiouy]+',w)))
def peel(w):
    for _ in range(2):
        m=PEEL.search(w)
        if not m or w.endswith('ss') and m[0]=='s' or re.search(r'(ous|us|is)$',w): return w
        s=w[:m.start()]
        for c in (s,s+'e',s[:-1] if s[-1:]==s[-2:-1] else s,s[:-1]+'y' if s.endswith('i') else s):
            if c in IDX and len(c)>2 and syl(c)>0: w=c;break
        else: return w
    return w
def pred(w):
    w=peel(w);s=syl(w)
    for i,a,r,m in RULES:
        if (m==-1 and s==1) or (m>0 and s>=m and re.search(r,w)): return a,i
def ok(a,w):
    c=w[1].split('.');s=c[0]
    return {'G':s in G,'R':s in('fr','la'),'K':'gr' in c,'O':s not in G and s!='fr'}[a]
def score(L):
    d=collections.defaultdict(lambda:[0,0]);n=0;ex=collections.defaultdict(list)
    for w in L:
        a,i=pred(w[0]);o=ok(a,w);n+=o;d[i][0]+=o;d[i][1]+=1
        if not o: ex[i].append(w[0]+':'+w[1])
    return n/len(L),d,ex
if __name__=='__main__':
    import sys
    H=lambda w:zlib.crc32(w[0].encode())%2
    dev=[w for w in B if H(w)];tst=[w for w in B if not H(w)]
    a,d,ex=score(dev);print('dev',a,len(dev))
    for r in d: print(r,d[r],round(d[r][0]/d[r][1],2),*ex[r][:24])
    top=[w for w in W[:1000] if w[1]!='un' and not w[4]]
    print('dev top1000',score([w for w in top if H(w)])[0])
    # endings check
    c=collections.defaultdict(collections.Counter)
    for w in dev:
        if pred(w[0])[1] in('long','short'):
            c[pred(w[0])[1],peel(w[0])[-2:]]['G' if ok('G',w) else 'R' if ok('R',w) else 'O']+=1
    for k,v in sorted(c.items(),key=lambda x:-sum(x[1].values()))[:40]: print(k,dict(v),end='; ')
    if 'test' in sys.argv:
        a,d,ex=score(tst);json.dump({'all':round(a*100),'n':len(tst),'base':len(B),'r':{k:round(v[0]/v[1]*100) for k,v in d.items()}},open('page/acc.json','w'));print('\nTEST',a,len(tst),{r:(d[r],round(d[r][0]/d[r][1],2)) for r in d})
        print('test top1000',score([w for w in top if not H(w)])[0],'all top1000',score(top)[0])
        print('always R baseline',sum(ok('R',w) for w in tst)/len(tst))
