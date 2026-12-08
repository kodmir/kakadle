import json,random,sys
d=json.load(open("/tmp/build/data.json"))
freq={}
for i,l in enumerate(open(sys.argv[1],encoding="utf-8")):
    w=l.split()[0].replace("I","ı").replace("İ","i").lower()
    freq.setdefault(w,i)
dist=d["dist"]; inter=set(d["inter"])
cands=[w for w in dist if w in inter and 3<=dist[w]<=7 and freq.get(w,10**9)<8000]
print(len(cands),file=sys.stderr)
from collections import Counter; print(Counter(dist[w] for w in cands),file=sys.stderr)
# common words set for nicer hint paths
common=[w for w in d["words"] if freq.get(w,10**9)<30000]
print("common",len(common),file=sys.stderr)
random.seed(20261208); random.shuffle(cands)
json.dump({"starts":cands,"common":common},open("/tmp/build/pick.json","w"),ensure_ascii=False)
print(cands[:40],file=sys.stderr)
