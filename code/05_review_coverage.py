"""Topic coverage of 17 earlier reviews (Fig. 1): substantive if >=1 topic term per 1,000 words of
full text (references removed), partial if 0.3-1. Usage: python 05_review_coverage.py ../work/txt"""
import json,re
import csv,sys
T=sys.argv[1] if len(sys.argv)>1 else '../work/txt'
inv={int(r['id']):r for r in csv.DictReader(open('../data/S1_corpus_coded.csv',encoding='utf-8'))}
ids=[50,107,271,108,273,276,105,109,111,113,116,104,110,186,179,188,221]
TOP={'Trees':r'\btrees?\b|tree canopy|urban forest','Parks':r'\bparks?\b|green space|greenspace','Green roofs/walls':r'green roofs?|green walls?|vertical green|living wall','Blue spaces':r'water bod(y|ies)|blue spaces?|blue infrastructure|lakes?\b|rivers?\b','Cool roofs/walls':r'cool roofs?|white roofs?|reflective roofs?|cool walls?','Cool pavements':r'cool pavements?|permeable pavements?|reflective pavements?|(?<!im)pervious pave','Radiative/advanced':r'radiative cooling|retro-?reflective|thermochromic|super ?cool|phase change','Mist/shade/PV':r'mist(ing)?\b|shade structures?|photovoltaic|PV canop','Comfort metrics':r'\bMRT\b|mean radiant|\bPET\b|\bUTCI\b|thermal comfort','Cost':r'\bcosts?\b|cost-benefit|cost-effective|\bUSD\b|\$\d','Real-world programmes':r'programme|program\b|pilot|implemented in|policy','Trade-offs':r'trade-?offs?|penalt|glare|disbenefit|unintended|adverse','Equity':r'equit|vulnerab|justice|low-income|disadvantag'}
rows=[]
for i in ids:
    o=inv[i]; t=open(T+'/'+o['text_file'],errors='ignore').read(); t=re.sub(r'-\n','',t);t=re.sub(r'\s+',' ',t)
    cut=max(t.rfind(' References '),t.rfind(' REFERENCES '))
    if cut>len(t)*0.5: t=t[:cut]
    w=len(t.split())
    r={'cite':o['cite'],'id':i,'year':o['year']}
    for k,p in TOP.items():
        d=len(re.findall(p,t,re.I))/w*1000
        r[k]=2 if d>=1.0 else (1 if d>=0.3 else 0)
    rows.append(r)
import pandas as pd
pd.DataFrame(rows).to_csv('../work/review_coverage.csv',index=False)
for r in rows: print(r['cite'][:24].ljust(25),' '.join(str(r[k]) for k in TOP), sum(r[k]==2 for k in TOP))
