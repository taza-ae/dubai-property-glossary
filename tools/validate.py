#!/usr/bin/env python3
"""Check data/glossary.csv: required fields, unique ids, related ids, Arabic script, links.

    python3 tools/validate.py                  # structure only, no network
    python3 tools/validate.py --check-sources  # also fetch each HTML source and look for the Arabic term in it

The source check ignores only short vowel marks (tashkeel), tatweel and runs of spaces, so letters, hamza forms,
alif maqsura and ta marbuta must match exactly. PDF sources and open-data files are listed for a manual check.
"""
import csv, html, re, sys, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'glossary.csv'), encoding='utf-8')))
REQUIRED = ['id', 'term_en', 'term_ar', 'transliteration', 'category', 'definition_en', 'source_ar', 'source_ar_url']
ARABIC = re.compile('[ء-ي]')
TASH = re.compile('[ً-ْٰـ‌-‏]')

def norm(s):
    return re.sub(r'\s+', ' ', TASH.sub('', s)).strip()

errors = []
ids = [r['id'] for r in ROWS]
if len(ids) != len(set(ids)):
    errors.append('duplicate ids: ' + ', '.join(sorted({i for i in ids if ids.count(i) > 1})))
known = set(ids)
for r in ROWS:
    for f in REQUIRED:
        if not r[f].strip():
            errors.append(f'{r["id"]}: empty {f}')
    if not ARABIC.search(r['term_ar']):
        errors.append(f'{r["id"]}: term_ar has no Arabic letters')
    for x in filter(None, r['related'].split(';')):
        if x not in known:
            errors.append(f'{r["id"]}: related id {x} does not exist')
    for f in ('source_ar_url', 'taza_url'):
        if r[f] and not r[f].startswith('https://'):
            errors.append(f'{r["id"]}: {f} is not an https link')

if '--check-sources' in sys.argv:
    pages, manual = {}, []
    for r in ROWS:
        u = r['source_ar_url']
        if u.lower().endswith('.pdf') or 'data.dubai' in u:
            manual.append((r['id'], u)); continue
        if u not in pages:
            try:
                req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (glossary source check)'})
                raw = urllib.request.urlopen(req, timeout=60).read()
                m = re.search(rb'charset=["\']?([\w-]+)', raw[:3000])
                txt = raw.decode(m.group(1).decode() if m else 'utf-8', errors='replace')
                txt = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', txt)
                txt = re.sub(r'(?i)<br\s*/?>|</(p|div|td|tr|li|h\d)>', ' ', txt)
                txt = re.sub(r'<[^>]+>', '', txt)
                pages[u] = norm(html.unescape(txt).replace('\xa0', ' '))
            except Exception as e:
                errors.append(f'{r["id"]}: cannot fetch {u}: {e}'); pages[u] = None
        if pages[u] is not None and norm(r['term_ar']) not in pages[u]:
            errors.append(f'{r["id"]}: "{r["term_ar"]}" not found in {u}')
    print(f'{len(pages)} pages fetched; {len(manual)} rows point to a PDF or an open-data file (check by hand)')

print(f'{len(ROWS)} terms checked, {len(errors)} problems')
for e in errors:
    print('  ' + e)
sys.exit(1 if errors else 0)
