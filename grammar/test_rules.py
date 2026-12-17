import random,sys
from collections import Counter,defaultdict
from corpus import load
from karen_grammar_check import *
random.seed(7); D=load(); c=Counter(); ex=defaultdict(list); n=0; allS=[]
for r,k,e in D:
    for s in sentences(k):
        n+=1; allS.append(s)
        for a in check(s): c[a[0]]+=1; ex[a[0]].append((r,a[1],s))
print('Bible sentences',n,'flags',sum(c.values()),f'{sum(c.values())/n:.2%}')
for r in NAMES:
    print(f'{r} {c[r]} {c[r]/n:.3%} {NAMES[r]}')
    for x in random.sample(ex[r],min(int(sys.argv[1]) if len(sys.argv)>1 else 4,len(ex[r]))): print('      ',x[0],'|',x[1],'|',x[2][:170])
