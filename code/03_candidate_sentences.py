"""Pass 1 of cooling-value extraction: list candidate sentences (temperature value + cooling verb)
from the abstract, conclusions and, where these give fewer than two, the body of each primary study.
Reference lists and sentences citing other studies are removed. Every candidate was then read in
context and coded by hand into data/S2_cooling_values.csv (pass 2).
Usage: python 03_candidate_sentences.py ../work/txt ../work/candidates.txt"""
import re, sys, csv
T = sys.argv[1] if len(sys.argv) > 1 else '../work/txt'
OUT = sys.argv[2] if len(sys.argv) > 2 else '../work/candidates.txt'
corpus = list(csv.DictReader(open('../data/S1_corpus_coded.csv', encoding='utf-8')))
files = {r['id']: r for r in corpus}
num = re.compile(r'(\d+(?:\.\d+)?)\s?(?:–|-|to|and)?\s?(\d+(?:\.\d+)?)?\s?(?:[°◦\x01\x0e�]\s?C\b|K\b|℃|degrees? C)')
verb = re.compile(r'(reduc|lower|decreas|cool|mitigat|drop|fell|below|less than|declin)', re.I)
cite = re.compile(r'et al\.|\[\d+|\(\d{4}\)|[A-Z][a-z]+ \(\d{4}')
def sentences(x): return re.split(r'(?<=[.!?])\s+(?=[A-Z])', x)
out = []
for r in corpus:
    if r['type'] != 'Primary study': continue
    path = f"{T}/{r['text_file']}"
    try: t = open(path, errors='ignore').read()
    except Exception: continue
    t = re.sub(r'\s+', ' ', re.sub(r'-\n', '', t))
    cut = max(t.rfind(' References '), t.rfind(' REFERENCES '))
    if cut > len(t) * 0.5: t = t[:cut]
    ab_end = min([i for i in [t.find(' Introduction '), t.find('1. Introduction')] if i > 0] or [4000])
    ci = max(t.rfind('Conclusion'), t.rfind('CONCLUSION'))
    regions = [(t[:ab_end], 'A'), (t[ci:] if ci > len(t) * 0.5 else '', 'C')]
    picks = []
    for region, tag in regions:
        for s in sentences(region):
            if num.search(s) and verb.search(s) and 8 < len(s.split()) < 60 and not cite.search(s):
                picks.append((tag, s))
    if len(picks) < 2:
        for s in sentences(t[ab_end:ci if ci > 0 else None]):
            if num.search(s) and verb.search(s) and 8 < len(s.split()) < 50 and not cite.search(s):
                picks.append(('B', s))
                if len(picks) >= 4: break
    out += [f"{r['id']}|{tag}|{s.strip()[:330]}" for tag, s in picks[:5]]
open(OUT, 'w').write('\n'.join(out)); print(len(out), 'candidate sentences')
