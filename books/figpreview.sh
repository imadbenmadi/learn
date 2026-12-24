#!/bin/bash
# usage: figpreview.sh <bookdir> [first_fig_index] -> /tmp/figs-<n>.png montage pages
d=$1; n=$(basename $d)
python3 - "$d" <<'PY'
import re,sys
d=sys.argv[1]; s=open(f'/home/claude/books/{d}/index.html').read()
head=s[:s.index('<body')]; import re as _r; defs=_r.search(r'<svg[^>]*>\s*<defs>.*?</defs>\s*</svg>',s,_r.S); head+= ''; figs=re.findall(r'<figure>.*?</figure>',s,re.S)
out=head+'<body>'+(defs.group(0) if defs else '')+'<div class="wrap" style="max-width:820px">'+''.join(f'<div style="break-inside:avoid;border-bottom:1px solid #ccc;margin:6px 0">{f}</div>' for f in figs)+'</div></body></html>'
open('/tmp/figprev.html','w').write(out); print(len(figs),'figures')
PY
rm -f /tmp/fp-*.png
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=/tmp/figprev.pdf file:///tmp/figprev.html 2>/dev/null
pdftoppm -r 70 -png /tmp/figprev.pdf /tmp/fp
ls /tmp/fp-*.png
