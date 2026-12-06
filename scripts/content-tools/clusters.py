import sys, syl, re
lang=sys.argv[1]; sp=syl.Splitter(lang)
for pat in sys.argv[2:]:
    ex=[s for w,s in sp.dict.items() if re.search(pat, w)]
    print(pat, len(ex), '  '.join(ex[:14]))
