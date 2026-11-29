"""Move an early img="x" keyword to the end of each C(...) call (keyword-before-positional fix).
Each card segment ends with '),' (the C call's closing paren); the img keyword is inserted just before it."""
import re, sys
for p in sys.argv[1:]:
    s = open(p).read()
    parts = re.split(r'(?=\n    C\(")', s)
    out = []
    for seg in parts:
        m = re.search(r', img="(\w+)",', seg)
        if m and seg.rstrip().endswith('),'):
            seg = seg.replace(m.group(0), ',', 1)
            body = seg.rstrip()
            tail = seg[len(body):]
            seg = body[:-2] + ', img="%s"),' % m.group(1) + tail
        out.append(seg)
    open(p, 'w').write(''.join(out))
