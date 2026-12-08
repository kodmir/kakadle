import sys, re, json
from collections import deque
ALPHA = set("abcçdefgğhıijklmnoöprsştuüvyz")
norm = str.maketrans({"â":"a","î":"i","û":"u","Â":"a","Î":"i","Û":"u"})
def tlower(s):
    return s.replace("I","ı").replace("İ","i").lower().translate(norm)
sets=[]
for p in sys.argv[1:]:
    s=set()
    for line in open(p,encoding="utf-8"):
        w=tlower(line.strip())
        if len(w)==4 and all(c in ALPHA for c in w): s.add(w)
    sets.append(s); print(p,len(s),file=sys.stderr)
words=sorted(set.union(*sets))
inter=set.intersection(*sets)
print("union",len(words),"inter",len(inter),"kaka" in words,file=sys.stderr)
# neighbors
W=set(words)
def nb(w):
    for i in range(4):
        for c in ALPHA:
            if c!=w[i]:
                x=w[:i]+c+w[i+1:]
                if x in W: yield x
dist={"kaka":0};q=deque(["kaka"])
while q:
    u=q.popleft()
    for v in nb(u):
        if v not in dist: dist[v]=dist[u]+1;q.append(v)
from collections import Counter
print("reachable",len(dist),Counter(dist.values()),file=sys.stderr)
json.dump({"words":words,"inter":sorted(inter),"dist":dist},open("/tmp/build/data.json","w"),ensure_ascii=False)
