"""Match each extracted text to the screening list (data/S0_screening_list.csv), find its DOI
and retrieve bibliographic metadata from the Crossref REST API.
Usage: python 02_metadata_crossref.py ../work/txt ../work/digest.json"""
import os, re, sys, json, csv, time, urllib.request, urllib.parse
T = sys.argv[1] if len(sys.argv) > 1 else '../work/txt'
OUT = sys.argv[2] if len(sys.argv) > 2 else '../work/digest.json'
rows = list(csv.DictReader(open('../data/S0_screening_list.csv', encoding='utf-8')))
byno = {r['No.']: r for r in rows}
def crossref(doi):
    for attempt in range(4):
        try:
            j = json.load(urllib.request.urlopen('https://api.crossref.org/works/' + urllib.parse.quote(doi), timeout=30))['message']
            return dict(title=(j.get('title') or [''])[0], authors=[(a.get('family', ''), a.get('given', '')) for a in j.get('author', [])],
                        year=(j.get('issued', {}).get('date-parts') or [[None]])[0][0], journal=(j.get('container-title') or [''])[0],
                        volume=j.get('volume', ''), issue=j.get('issue', ''), page=j.get('page', '') or j.get('article-number', ''))
        except Exception:
            time.sleep(3 * (attempt + 1))
    return None
out = []
for fn in sorted(os.listdir(T)):
    t = re.sub(r'\s+', ' ', re.sub(r'-\n', '', open(os.path.join(T, fn), errors='ignore').read()))
    m = re.search(r'\b(10\.\d{4,9}/[^\s"<>,;]+)', t)
    doi_text = m.group(1).rstrip('.)') if m else ''
    meta = byno.get(str(int(fn[1:4]))) if re.match(r'S\d{3}_', fn) else None   # files named Sxxx_...
    if meta is None and doi_text:
        meta = next((r for r in rows if doi_text.lower() in (r['Link (DOI or URL)'] or '').lower()), None)
    m2 = re.search(r'(10\.\d{4,9}/\S+)', (meta or {}).get('Link (DOI or URL)', '') or '')
    doi = m2.group(1) if m2 else doi_text
    out.append(dict(file=fn, doi=doi, no=(meta or {}).get('No.', ''), group=(meta or {}).get('Group', ''),
                    title=(meta or {}).get('Title', ''), crossref=crossref(doi) if doi else None))
    time.sleep(0.6)
json.dump(out, open(OUT, 'w'), indent=0)
print(len(out), 'documents;', sum(1 for o in out if o['crossref']), 'with Crossref metadata')
