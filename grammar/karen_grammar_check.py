"""S'gaw Karen grammar checker. Rules come from patterns measured in the S'gaw Karen Bible (Mason, 1853).
It only reports; it never changes a file.

  python karen_grammar_check.py "file.txt"            whole file -> file_grammar_report.txt next to this script
  python karen_grammar_check.py "file.txt" 12         one line only
  python karen_grammar_check.py "file.txt" 12-40      a range of lines
"""
import re, sys, os
from corpus import syl, SYL

W = lambda x: " ".join(syl(x))
NUM = "ခံ|သၢ|လွံၢ်|ယဲၢ်|ဃု|နွံ|ဃိး|ခွံ"
NUM10 = NUM.replace("|ဃု", "")   # ဃု also means "seek"
ENDS = [W(x) for x in "လီၤ တက့ၢ် တဂ့ၤ ဘၣ် လဲၣ် ဧါ လံ ဒၣ် ဧၢ စ့လၤ လၤ အၤမ့ၣ်".split()]
PERSON = "ပိာ် မုၣ်|ပိာ် ခွါ|ဖိ ခွါ|ဖိ မုၣ်|က လူး|စီၤ ပၤ"
NOUNCL = [(PERSON, "ဂၤ"), ("သိ ဖါ|ဂီၤ ဖံး|က သ့ၣ်|ထွံၣ်", "ဒု"), ("ဟံၣ်|က စၢၢ်|လၢၢ်|အူ ဒၢ", "ဖျၢၣ်"),
          ("ကီၢ်|လံာ်|က ဘီ", "ဘ့ၣ်"), ("ကျဲ|ပျံၤ", "ဘိ")]
CLS = "ဂၤ|ဒု|ဖျၢၣ်|ဘ့ၣ်|ဘိ|မံၤ"
# (wrong order, right order) : pairs that run one way 98-100% of the time
ORDER = [("အီၤ ကွံာ်", "ကွံာ် အီၤ"), ("အီၤ က့ၤ", "က့ၤ အီၤ"), ("အီၤ န့ၢ်", "န့ၢ် အီၤ"), ("အီၤ ဃာ်", "ဃာ် အီၤ"), ("အီၤ ထီၣ်", "ထီၣ် အီၤ"),
         ("အီၤ တ့ၢ်", "တ့ၢ် အီၤ"), ("ဝဲ ကွံာ်", "ကွံာ် ဝဲ"), ("ဝဲ က့ၤ", "က့ၤ ဝဲ"), ("ဝဲ ထီၣ်", "ထီၣ် ဝဲ"), ("ဝဲ တ့ၢ်", "တ့ၢ် ဝဲ"),
         ("ကွံာ် ထီၣ်", "ထီၣ် ကွံာ်"), ("လံ ကွံာ်", "ကွံာ် လံ"), ("လံ ထီၣ်", "ထီၣ် လံ"), ("လံ တ့ၢ်", "တ့ၢ် လံ"), ("လီၤ ထီၣ်", "ထီၣ် လီၤ")]
NEGV = "မ့ၢ်|အိၣ်|သ့|သ့ၣ် ညါ|မၤ|ထံၣ်|နာ်|ကဲ|စံး|ပျံၤ|နၢ် ဟူ|နၢ် ပၢၢ်|လဲၤ|ဟဲ|န့ၢ်|ဒိး|အဲၣ်|စူၢ်"
QWORD = "မ တၤ|မ နုၤ|ဖဲ လဲၣ်"

NAMES = {
 "G1": "Sentence has no closing word", "G2": "Negative တ has no ဘၣ်", "G3": "Future က together with negative တ",
 "G4": "မ် (let / may) has no တက့ၢ် or တဂ့ၤ", "G5": "သုတ (must not / lest) has no တဂ့ၤ", "G6": "Place or reason word has no လၢ / ဆူ / ဖဲ before it",
 "G7": "ဒ် (like / as) has no အသိး", "G8": "Question word but no လဲၣ်", "G9": "Words after the verb are in the wrong order",
 "G10": "Number is before ပှၤ instead of after", "G11": "Unusual counting word for this noun", "G12": "တဖၣ် used with an exact number",
 "G13": "တဖၣ် is before the describing word", "G14": "Object pronoun used as the subject", "G15": "Own-self word does not match the subject",
 "G16": "နီတ… (not even one) has no negative"}
LEVEL = {k: "Check" for k in NAMES}
for k in "G2 G3 G4 G9 G10 G12 G13 G14 G16".split(): LEVEL[k] = "Likely error"

def sentences(line):
    line = re.sub(r"\{[^}]*\}|\[[\d.\-]+\]-?", " ", line.replace("​", ""))
    line = re.sub(r"[“”\"‘’]", "", line)
    line = re.sub(r"\([^()]*[\u1040-\u1049]+:[^()]*\)", " ", line)          # Bible references in brackets
    S = [s.strip() for s in re.split(r"(?<=[.?!])\s+|(?<=[.?!])(?=[\u1000-\u109f])", line) if re.search("[\u1000-\u109f]", s)]
    return [s for s in S if not re.search(r"[\u1040-\u1049][\u1040-\u1049\u101d]*[.;,]?$", s)]     # a bare reference is not a sentence

def check(s):
    """One sentence -> list of (rule, words concerned, what the Bible normally has)"""
    out = []
    add = lambda r, frag, hint: out.append((r, frag.replace(" ", ""), hint))
    t = syl(s); kt = [x for x in t if SYL.match(x)]
    if len(kt) < 3: return out
    j = " " + " ".join(t) + " "; body = " " + " ".join(kt) + " "
    clauses = [" " + c.strip() + " " for c in re.split(r"[,()]", j)]
    if re.search(r"[.?!]$", s.strip()) and not any(body.endswith(" " + e + " ") for e in ENDS):
        add("G1", " ".join(kt[-4:]), "statement: လီၤ · negative: ဘၣ် · what/who/how question: လဲၣ် · yes/no question: ဧါ · command: တက့ၢ် · don't: တဂ့ၤ · already done: လံ")
    for m in re.finditer(rf" (?:ယ|န|ပ|သု|အ|ဝဲ|သ့ၣ်|န့ၣ်|,|လၢ|ဒီး) တ ({NEGV})(?= (?!ဃီ|န့ၣ်))", j):
        if m[1] in ("ထံၣ်",) and not re.search(" (?:ယ|န|ပ|သု) တ", m[0]): continue
        if not re.search(r" ဘၣ် | တ ဂ့ၤ | လဲၣ် ", j[m.end():] + " "): add("G2", m[0], "တ + verb … ဘၣ်")
    for m in re.finditer(r" (?:ယ|န|ပ|သု|အ) (?:က တ (?!က့ၢ်|ဂ့ၤ|လ့ၢ်)\S+|တ က (?:မၤ|လဲၤ|ဟဲ|အိၣ်|ဟ့ၣ်|စံး|ကဲ|ပာ်|ထံၣ်|သံ|န့ၢ်|မ့ၢ်|သ့|အီၣ်|ဒုး) )", j):
        add("G3", m[0], "\"will not\" is just တ + verb … ဘၣ်, with no က")
    if re.search(r"(?:^| ,| ဒီး| န့ၣ်) မ် (?:အ|ပှၤ|တၢ်|န|ယွၤ|ပ|ယ|သု|စီၤ)", j) and not re.search(r" တ (?:က့ၢ်|ဂ့ၤ) ", j):
        add("G4", re.search(r" မ် .{0,14}", j)[0], "မ် … တက့ၢ် (let it be) or မ် … သုတ … တဂ့ၤ (let it not be)")
    for m in re.finditer(r" (?:ဒ် သိး|မ်) (?:\S+ ){1,3}သု တ ", j):
        if " တ ဂ့ၤ " not in j[m.end() - 1:]: add("G5", m[0], "သုတ + verb … တဂ့ၤ")
    for c in clauses:
        for m in re.finditer(r" အ (ပူၤ|ကျါ|ဖီ ခိၣ်|ဖီ လာ်|မဲာ် ညါ) ", c):
            if not re.search(r" (?:လၢ|ဆူ|ဖဲ|ဒီး|တုၤ|ဒ်|မ့ၢ်|ခီ|စးထီၣ်) ", c[:m.start() + 1]) and len(c[:m.start()].split()) > 1:
                add("G6", " ".join(c[:m.end()].split()[-5:]), "လၢ (in, on, from), ဆူ (to, into) or ဖဲ (at) … " + m[0].replace(" ", ""))
    m = re.search(r" ဒ် (?:တၢ်|ပှၤ|ယွၤ|အ|ပ|န|ယ|သု|လၢ|စီၤ) ", j)
    if m and not re.search(r" သိး ", j[m.end() - 1:]): add("G7", j[m.start():m.start() + 22].rsplit(" ", 1)[0], "ဒ် … အသိး (like …) / ဒ်သိး … (so that …)")
    m = re.search(rf"(?:{QWORD}) ", j)
    if m and body.endswith(" လီၤ ") and not re.search(r" လဲၣ် ", j[m.end() - 1:]) and not re.search(r" နီ တ ", j):
        add("G8", m[0], "a question word is closed by လဲၣ်")
    for a, b in ORDER:
        for c in clauses:
            if f" {a} " in c and not (a == "လီၤ ထီၣ်" and " လဲၤ လီၤ" in c): add("G9", a, b.replace(" ", ""))
    for m in re.finditer(rf" (?!က |ဃာ် )(\S+) (?:{NUM10}) ပှၤ ", j): add("G10", m[0], "ပှၤ + number + ဂၤ")
    for c in clauses:
        for nouns, cl in NOUNCL:
            m = re.search(rf" ({nouns}) (?:(?:{NUM})) ({CLS}) ", c)
            if m and m[2] != cl: add("G11", m[0], m[1].replace(" ", "") + " is counted with " + cl)
    for m in re.finditer(rf" (?:{NUM}) (?:ဂၤ|ဒု|ဖျၢၣ်|ဘ့ၣ်) တ ဖၣ် ", j): add("G12", m[0], "leave out တဖၣ် after an exact number")
    for m in re.finditer(r" တ ဖၣ် (?:အ ဂၤ|ဖး ဒိၣ်) (?!တ)", j): add("G13", m[0], "အဂၤတဖၣ် / ဖးဒိၣ်တဖၣ်")
    for c in clauses:
        m = re.match(r" (?:ဒီး )?(ယၤ|နၤ|အီၤ) (?:က|တ) (?:မၤ|လဲၤ|ဟဲ|အိၣ်|ဟ့ၣ်|စံး|ကဲ|ပာ်|ထံၣ်|သံ|န့ၢ်|မ့ၢ်|သ့|အီၣ်|အဲၣ်|သ့ၣ်) ", c)
        if m: add("G14", m[0], "subject form: ယ / န / အ (strong form: ယဲ / နဲ / အဝဲ)")
        m = re.match(r" (?:ဒီး )?(ယ|န|ပ) (?:က )?(?:တ )?(?:ဆိၣ်|ပာ်|ဟ့ၣ်|မၤ|သန့ၤ|ဃၣ်|ဆီၣ်|ပလီၢ်) (?:(?:လီၤ|ထီၣ်|က့ၤ|ကွံာ်|ဖှိၣ်|ဆီၣ်) ){0,2}(ယ|န|ပ|အ) သး (?:\S+ )?$", c)
        if m and m[1] != m[2]: add("G15", m[0], f"{m[1]} … {m[1]}သး")
    m = re.search(r" နီ တ (?:ဂၤ|မံၤ|ဘျီ|စဲး|ဒု|ဖျၢၣ်) ", j)
    if m and not re.search(r" ဘၣ် | တ ဂ့ၤ ", j): add("G16", m[0], "နီတ… needs တ … ဘၣ် or တဂ့ၤ in the same sentence")
    return out

def run(path, lines=None):
    L = open(path, encoding="utf-8-sig").read().splitlines()
    res = []; ns = 0
    for i, l in enumerate(L, 1):
        if lines and not lines[0] <= i <= lines[1]: continue
        if "\t" in l: l = l.split("\t", 1)[1]
        for s in sentences(l):
            ns += 1
            for r, f, h in check(s): res.append((i, r, f, h, s))
    return res, ns

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    rng = None
    if len(sys.argv) > 2:
        a = [int(x) for x in sys.argv[2].split("-")]; rng = (a[0], a[-1])
    res, ns = run(sys.argv[1], rng)
    txt = [f"Grammar report: {os.path.basename(sys.argv[1])}", f"{ns} sentences checked, {len(res)} to look at", ""]
    for i, r, f, h, s in res:
        txt += [f"Line {i}  [{r}] {LEVEL[r]}: {NAMES[r]}", f"   Found:    {f}", f"   Expected: {h}", f"   Sentence: {s}", ""]
    print("\n".join(txt[:400]))
    if not rng:
        o = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.path.splitext(os.path.basename(sys.argv[1]))[0] + "_grammar_report.txt")
        open(o, "w", encoding="utf-8").write("\n".join(txt)); print("\nSaved:", o)
