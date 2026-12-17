import sys,random
from collections import Counter
from karen_grammar_check import *
random.seed(3); B='C:/AI_Files/'
for p in ['EGW_AI_Books/DA_Karen_Edit/DA_Chap_01_KarenJCS.txt','EGW_AI_Books/DA_Karen_Edit/DA_Chap_02_Karen.txt','Karen STC Draft (tagged).txt','MH_Karen_Edit_1.0.txt']:
    res,ns=run(B+p,(1,267) if 'MH' in p else None); c=Counter(r[1] for r in res)
    print('##',p,ns,'sentences',len(res),'flags',f'{len(res)/max(ns,1):.1%}',dict(sorted(c.items())))
    for k in sorted(c):
        for x in random.sample([r for r in res if r[1]==k],min(int(sys.argv[1]),c[k])): print('   ',x[0],k,x[2],'|',x[4][:230])
