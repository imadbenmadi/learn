import os
"""Build one Under the Hood book from a source folder.

Folder layout:
  meta.py           TITLE, NUM, LEAD, NAV [(href, label)], CONTENTS [(href, label, desc)], NOTE (html), FOOTER, LABELS {lab: label}
  figs.py           assigns R['KEY'] = svg-content for every {{KEY}} used
  ch*.html          chapter sections, concatenated in sorted order
  lab/*.out         real outputs, inserted where {{F:name}} appears
Usage: python3 bookbuild.py <folder>  -> writes <folder>/index.html
"""
import html as H, pathlib, re, sys, runpy
sys.path.insert(0, '/home/claude/books')
from figlib import *  # noqa: F401,F403  (used by figs.py)

src = pathlib.Path(sys.argv[1]); T_ = pathlib.Path('/home/claude/books')
meta = runpy.run_path(str(src / 'meta.py'))
head = (T_ / 'template_head.html').read_text().replace('{{TITLE}}', meta['TITLE'])
parts = [head, '<body>\n', (T_ / 'template_defs.html').read_text()]
parts.append('<nav class="toc" aria-label="Parts"><div class="scroll">' +
             ''.join(f'<a href="{h}">{l}</a>' for h, l in meta['NAV']) + '</div></nav>\n')
parts.append(f'''<header class="cover"><div class="wrap">
  <div class="kick">Under the Hood · Book {meta['NUM']}</div>
  <h1>{meta['TITLE']}</h1>
  <p class="lead">{meta['LEAD']}</p>
  {meta.get('COVER_FIG', '')}
</div>
<div class="wrap" id="contents">
  <h3 style="margin-top:20px">Contents</h3>
  <ol class="contents">''' + ''.join(f'<li><a href="{h}">{l}</a><span>{d}</span></li>' for h, l, d in meta['CONTENTS']) +
  f'''</ol>
  <div class="note"><b>About this book</b><p>{meta['NOTE']}</p></div>
</div></header>\n''')
for f in sorted(src.glob('ch*.html')):
    parts.append(f.read_text())
parts.append(f'<footer class="wrap" style="padding:40px 0 60px;color:var(--mut);font-size:13px">{meta["FOOTER"]}</footer>\n')
parts.append((T_ / 'template_tail.html').read_text())
doc = ''.join(parts)

for name, label in meta.get('LABELS', {}).items():
    ph = '{{F:' + name + '}}'
    if os.environ.get('PARTIAL') and doc.count(ph) == 0: continue
    assert doc.count(ph) == 1, f'lab placeholder {name}: {doc.count(ph)}'
    out = (src / 'lab' / f'{name}.out').read_text().rstrip()
    doc = doc.replace(ph, f'<pre class="lab" data-label="{H.escape(label)}"><code>{H.escape(out)}</code></pre>')
R = {}
if (src / 'figs.py').exists():
    g = dict(globals()); g['R'] = R
    exec((src / 'figs.py').read_text(), g)
for k, v in R.items():
    ph = '{{' + k + '}}'
    if os.environ.get('PARTIAL') and doc.count(ph) == 0: continue
    assert doc.count(ph) == 1, f'figure placeholder {k}: {doc.count(ph)}'
    doc = doc.replace(ph, v)
left = sorted(set(re.findall(r'\{\{[A-Za-z0-9_:]+\}\}', doc)))
assert not left, left
# figure numbering sanity: every chapter's figures numbered in order
(src / 'index.html').write_text(doc)
words = len(re.sub(r'<[^>]+>', ' ', doc[len(head):]).split())
print('built', src / 'index.html', f'{len(doc)/1e6:.2f} MB', f'~{words:,} words')
