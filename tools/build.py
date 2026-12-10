import sys
t=open('tools/template.html',encoding='utf-8').read()
for k,f in [('__EMO__','seg_emo.js'),('__JOKES2__','seg_jokes2.js'),('__JOKES__','seg_jokes.js'),('__KAKI__','seg_kaki.js'),('__WEAR__','seg_wear.js')]:
    t=t.replace(k,open('tools/'+f,encoding='utf-8').read().strip())
for k in 'WSCL': t=t.replace(f'__{k}__',open(f'tools/{k}.txt',encoding='utf-8').read().strip())
open('index.html','w',encoding='utf-8').write(t);
print(len(t))
