"""Rebuild the Portuguese assembly manual as a PDF with its figures.

Reads the text structure from the Docs PDF export (which lost the pictures),
puts the figures from ../up back in order, and writes HTML for Chrome to print.
"""
import html, re, sys, glob, os
import pymupdf

SRC = sys.argv[1]
OUT_HTML = sys.argv[2]
IMGS = sorted(glob.glob(os.path.join(os.path.dirname(OUT_HTML), 'up', '*.jpg')))

doc = pymupdf.open(SRC)
lines = []
for p in doc:
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).replace('​', '')
            s = l['spans'][0]
            lines.append(dict(t=t, x=round(l['bbox'][0]), y=l['bbox'][1],
                              size=round(s['size'], 1), page=p.number))

out = []
img_i = 0
section = ''
cur = None          # current open element: dict(kind, text, y, page)
table_rows = []

def esc(s):
    return html.escape(s.strip())

def flush():
    global cur
    if cur is None:
        return
    k, t = cur['kind'], re.sub(r'\s+', ' ', cur['text']).strip()
    if k == 'p':
        if t in ('Passos', 'Cuidados'):
            out.append(f'<p class="label">{esc(t)}</p>')
        else:
            out.append(f'<p>{esc(t)}</p>')
    elif k in ('ol', 'ul'):
        body = re.sub(r'^\d+\.\s*', '', t) if k == 'ol' else t
        if section in ('Antes de começar', '2. Ordem de montagem') and ':' in body:
            head, rest = body.split(':', 1)
            if len(head) <= 32:
                body_html = f'<strong>{esc(head)}:</strong> {esc(rest)}'
            else:
                body_html = esc(body)
        else:
            body_html = esc(body)
        out.append(('LI', k, body_html))
    cur = None

def close_lists(final):
    # turn consecutive ('LI', kind, html) tuples into <ol>/<ul>
    res, buf, kind = [], [], None
    for item in final:
        if isinstance(item, tuple):
            if kind and item[1] != kind:
                res.append(f'<{kind}>' + ''.join(f'<li>{h}</li>' for h in buf) + f'</{kind}>')
                buf = []
            kind = item[1]; buf.append(item[2])
        else:
            if buf:
                res.append(f'<{kind}>' + ''.join(f'<li>{h}</li>' for h in buf) + f'</{kind}>')
                buf, kind = [], None
            res.append(item)
    if buf:
        res.append(f'<{kind}>' + ''.join(f'<li>{h}</li>' for h in buf) + f'</{kind}>')
    return res

title_parts = []
i = 0
prev = None
while i < len(lines):
    L = lines[i]
    t, x, size = L['t'], L['x'], L['size']
    if size == 6.0 and t.startswith('Page '):
        i += 1; continue
    if size == 24.0:
        title_parts.append(t.strip()); i += 1; continue
    if size == 10.5:
        flush()
        out.append('<p class="byline">6 de dezembro de 2026 · Marcelo Canhamero</p>')
        i += 1; continue
    if size == 16.5:
        flush(); section = t.strip()
        out.append(f'<h2>{esc(t)}</h2>'); i += 1; prev = None; continue
    if size == 13.5:
        flush(); out.append(f'<h3>{esc(t)}</h3>'); i += 1; prev = None; continue
    if size == 9.7 and t.startswith('Image'):
        flush()
        alt = t.split('—', 1)[1].strip()
        src = IMGS[img_i]; img_i += 1
        out.append(f'<figure><img src="up/{os.path.basename(src)}" alt="{esc(alt)}"><figcaption>{esc(alt)}</figcaption></figure>')
        i += 1; prev = None; continue
    if size == 11.3:
        flush()
        # table: rows start at x=54
        rows = []
        while i < len(lines) and lines[i]['size'] == 11.3:
            Lt = lines[i]
            if Lt['x'] <= 60:
                rows.append({54: '', 90: '', 220: '', 322: ''})
            col = min((54, 90, 220, 322), key=lambda c: abs(c - Lt['x']))
            rows[-1][col] += ' ' + Lt['t']
            i += 1
        h = '<table><thead><tr>' + ''.join(f'<th>{esc(rows[0][c])}</th>' for c in (54, 90, 220, 322)) + '</tr></thead><tbody>'
        for r in rows[1:]:
            h += '<tr>' + ''.join(f'<td>{esc(r[c])}</td>' for c in (54, 90, 220, 322)) + '</tr>'
        out.append(h + '</tbody></table>')
        prev = None
        continue
    # body text, size 12
    kind = 'p' if x <= 50 else ('ol' if (x <= 60 and re.match(r'^\d+\.\s', t)) else None)
    gap = (L['y'] - prev['y']) if (prev and prev['page'] == L['page']) else None
    if kind is None:  # x≈68: bullet item or continuation of an item
        is_cont = cur is not None and cur['kind'] in ('ol', 'ul') and (
            (gap is not None and gap < 19.5) or
            (gap is None and not re.search(r'[.:;!?]$', cur['text'].strip())))
        if is_cont:
            cur['text'] += ' ' + t
        else:
            flush(); cur = dict(kind='ul', text=t)
    elif kind == 'p':
        is_cont = cur is not None and cur['kind'] == 'p' and (
            (gap is not None and gap < 19.5) or
            (gap is None and not re.search(r'[.:;!?]$', cur['text'].strip())))
        if is_cont and cur['text'].strip() not in ('Passos', 'Cuidados'):
            cur['text'] += ' ' + t
        else:
            flush(); cur = dict(kind='p', text=t)
    else:
        flush(); cur = dict(kind='ol', text=t)
    prev = L
    i += 1
flush()

assert img_i == len(IMGS) == 20, (img_i, len(IMGS))
body = '\n'.join(close_lists(out))
title = ' '.join(title_parts)

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm 18mm;
  @bottom-center { content: counter(page); } }
body { font-family: 'Noto Sans', 'Noto Sans CJK JP', sans-serif; font-size: 11pt; line-height: 1.45; color: #1d1d1b; }
h1 { font-size: 22pt; margin: 0 0 4pt; line-height: 1.2; }
h2 { font-size: 16pt; margin: 18pt 0 6pt; border-bottom: 1.5px solid #e0a800; padding-bottom: 3pt; }
h3 { font-size: 13pt; margin: 16pt 0 4pt; break-after: avoid; page-break-after: avoid; }
p { margin: 4pt 0; }
p.byline { color: #666; font-size: 9.5pt; margin-bottom: 10pt; }
p.label { font-weight: 700; margin-top: 8pt; break-after: avoid; page-break-after: avoid; }
ul, ol { margin: 3pt 0 6pt; padding-left: 20pt; }
li { margin: 2pt 0; }
figure { margin: 8pt 0; text-align: center; break-inside: avoid; page-break-inside: avoid; }
figure img { max-width: 100%; max-height: 105mm; }
figcaption { font-size: 9pt; color: #666; margin-top: 2pt; }
table { border-collapse: collapse; width: 100%; font-size: 9.8pt; margin: 6pt 0; }
th, td { border: 1px solid #ccc; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #f6f1df; }
tr { break-inside: avoid; page-break-inside: avoid; }
"""
with open(OUT_HTML, 'w') as f:
    f.write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{esc(title)}</title><style>{CSS}</style></head><body><h1>{esc(title)}</h1>\n{body}\n</body></html>')
print('ok', img_i, 'images,', len(out), 'elements')
