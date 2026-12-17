"""Put one known mistake into correct Bible sentences and count how many the checker catches."""
import random
from corpus import load, syl
from karen_grammar_check import *
random.seed(11)
S=[s for _,k,_ in load() for s in sentences(k)]
S=[s for s in S if 6<len(syl(s))<60 and not check(s)]
J=lambda s:" "+" ".join(syl(s))+" "
def back(j): return j.replace(" ","").replace(",",", ")
def last(a,b): return lambda j: j[:j.rstrip().rfind(a)]+b+j[j.rstrip().rfind(a)+len(a):]
T=[("G1","closing လီၤ left off",r" လီၤ \. $",lambda j:j.replace(" လီၤ . "," . ")),
("G2","all ဘၣ် left off a negative",r" (?:ယ|န|ပ|သု|အ) တ (?:မ့ၢ်|အိၣ်|သ့|မၤ|ထံၣ်|နာ်|လဲၤ) (?!တ ဂ့ၤ).*ဘၣ် (?:လီၤ )?\. $",lambda j:re.sub(" ဘၣ်(?= )","",j)),
("G3","က added to a negative",r" (?:ယ|န|သု) တ (?:မၤ|လဲၤ|ဟ့ၣ်|စံး) ",lambda j:re.sub(r" (ယ|န|သု) တ (မၤ|လဲၤ|ဟ့ၣ်|စံး) ",r" \1 က တ \2 ",j,count=1)),
("G4","မ် without တက့ၢ်",r"^ မ် .* တ က့ၢ် \. $",lambda j:j.replace(" တ က့ၢ် ."," လီၤ .")),
("G5","သုတ without တဂ့ၤ",r" (?:ဒ် သိး|မ်) အ သု တ .* တ ဂ့ၤ",lambda j:j.replace(" တ ဂ့ၤ","")),
("G6","လၢ left off before အပူၤ",r"^[^,]* (?:\S+ ){2}လၢ \S+ \S+ အ (?:ပူၤ|ကျါ) လီၤ \. $",lambda j:j.replace(" လၢ "," ").replace(" ဆူ "," ").replace(" ဒီး "," ")),
("G7","အသိး left off after ဒ်",r" ဒ် (?:တၢ်|ပှၤ|အ|ယွၤ) .* အ သိး ",lambda j:j.replace(" အ သိး","")),
("G8","လဲၣ် changed to လီၤ",r" (?:မ တၤ|မ နုၤ) .* လဲၣ် \. $",lambda j:j.replace(" လဲၣ် ."," လီၤ .")),
("G9","အီၤ moved in front of ကွံာ်/က့ၤ/န့ၢ်",r" (?:ကွံာ်|က့ၤ|န့ၢ်|ထီၣ်) အီၤ ",lambda j:re.sub(r" (ကွံာ်|က့ၤ|န့ၢ်|ထီၣ်) အီၤ ",r" အီၤ \1 ",j,count=1)),
("G10","number put before ပှၤ",r" ပှၤ (?:ခံ|သၢ|နွံ) ဂၤ ",lambda j:re.sub(r" ပှၤ (ခံ|သၢ|နွံ) ဂၤ ",r" \1 ပှၤ ",j)),
("G11","wrong counting word",r" (?:ဟံၣ်|ကီၢ်|ဖိ ခွါ|က လူး) (?:ခံ|သၢ|လွံၢ်|နွံ) (?:ဖျၢၣ်|ဘ့ၣ်|ဂၤ) ",lambda j:re.sub(r" (ဟံၣ်|ကီၢ်|ဖိ ခွါ|က လူး) (ခံ|သၢ|လွံၢ်|နွံ) (?:ဖျၢၣ်|ဘ့ၣ်|ဂၤ) ",r" \1 \2 ဒု ",j)),
("G12","တဖၣ် added after a number",r" (?:ခံ|သၢ|လွံၢ်|နွံ) ဂၤ (?!တ ဖၣ်)",lambda j:re.sub(r" (ခံ|သၢ|လွံၢ်|နွံ) ဂၤ ",r" \1 ဂၤ တ ဖၣ် ",j,count=1)),
("G13","တဖၣ် put before the describing word",r" ဖး ဒိၣ် တ ဖၣ် (?!တ)",lambda j:j.replace(" ဖး ဒိၣ် တ ဖၣ် "," တ ဖၣ် ဖး ဒိၣ် ")),
("G14","ယၤ/နၤ used as the subject",r"^ (?:ဒီး )?(?:ယ|န) က (?:မၤ|ဟ့ၣ်|ပာ်|လဲၤ) ",lambda j:re.sub(r"^ (ဒီး )?(ယ|န) က ",lambda m:" "+(m[1] or "")+m[2]+"ၤ က ",j)),
("G16","negative left off နီတဂၤ",r" နီ တ (?:ဂၤ|မံၤ) ဘၣ် \. $",lambda j:re.sub(" ဘၣ်(?= )","",j).replace(" . "," လီၤ . "))]
tot=hit=0
for rule,name,pat,f in T:
    X=[s for s in S if re.search(pat,J(s))]; X=random.sample(X,min(200,len(X)))
    h=sum(any(a[0]==rule for a in check(back(f(J(s))))) for s in X); tot+=len(X); hit+=h
    print(f"{rule:4} {name:45} {h}/{len(X)}" + (f" = {h/len(X):.0%}" if X else ""))
print("ALL",hit,tot,f"{hit/tot:.0%}")
