import json,sys
d=json.load(open('/tmp/build/data.json'))['dist']
rank={}
for i,l in enumerate(open(sys.argv[1],encoding='utf-8')):
    w=l.split()[0].replace("I","ı").replace("İ","i").lower(); rank.setdefault(w,i)
C=open('/tmp/build/C.txt').read().split();S=set(open('/tmp/build/S.txt').read().split())
bad=set('ibne seks meme götü sike piçi orospu amcı tipi günü güce nazi kimi biri göze yağı gücü nesi topu bağı deme etme yeme çeki dini mali hali tabi diye göre veya bile gene hele dahi peki yani sahi hani niye gibi bazı çoğu yine kanı saçı barı zili gidi rupi nice puşt dimi bize size ölme olma içme eder alın ulan şunu bunu onu buna şuna ona sana bana beni seni onun bunu buda şuan onlar hepsi kimse kaka'.split())
pool=[w for w in C if w in d and w not in S and w not in bad]
chs=[{2:8,3:12},{4:10,5:10},{6:10,7:5,8:5},{9:7,10:7,11:6}]
L=[]
for ch in chs:
    c=[]
    for k,n in ch.items(): c+=sorted([w for w in pool if d[w]==k],key=lambda w:rank.get(w,10**9))[:n]
    c.sort(key=lambda w:(d[w],rank.get(w,10**9)))
    print(len(c),[f'{w}:{d[w]}' for w in c],file=sys.stderr)
    L+=c
open('/tmp/build/L.txt','w').write(' '.join(L))
