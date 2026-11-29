"""Move an early img="x" keyword to the end of each C(...) call (keyword-before-positional fix)."""
import re, sys
for p in sys.argv[1:]:
    s = open(p).read()
    parts = re.split(r'(?=\n    C\(")', s)
    out = []
    for seg in parts:
        m = re.search(r', img="(\w+)",', seg)
        if m:
            seg = seg.replace(m.group(0), ',', 1)
            i = seg.rstrip().rfind('}),')
            seg = seg[:i] + '}, img="%s"),' % m.group(1) + seg[i + 3:]
        out.append(seg)
    open(p, 'w').write(''.join(out))
