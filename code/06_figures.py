"""Reproduce the data figures of the review (Figs 1, 4, 5, 6, 8, 9, 10, 11, 12, 14) from data/.
Usage: python 06_figures.py   (writes PNGs to ../figures/repro/)"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
D = Path(__file__).resolve().parent.parent / 'data'; OUT = Path(__file__).resolve().parent.parent / 'figures' / 'repro'; OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7, 'legend.fontsize': 7,
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight', 'legend.frameon': False})
corp = pd.read_csv(D / 'S1_corpus_coded.csv'); cv = pd.read_csv(D / 'S2_cooling_values.csv'); cov = pd.read_csv(D / 'review_coverage.csv')
rng = np.random.default_rng(1)
SOL = ['TRE', 'PRK', 'GRW', 'BLU', 'NBS', 'CRW', 'CPV', 'RAD', 'MSP']
SCOL = {'TRE': '#1B5E20', 'PRK': '#388E3C', 'GRW': '#66BB6A', 'BLU': '#29B6F6', 'NBS': '#7CB342', 'CRW': '#B71C1C', 'CPV': '#E57373', 'RAD': '#FB8C00', 'MSP': '#8E6BB0'}
SNAME = {'TRE': 'Trees', 'PRK': 'Parks', 'GRW': 'Green roofs/walls', 'BLU': 'Blue spaces', 'NBS': 'Integrated NBS', 'CRW': 'Cool roofs/walls', 'CPV': 'Cool pavements', 'RAD': 'Radiative/advanced', 'MSP': 'Mist/shade/PV'}
def letter(ax, l, dx=-0.15): ax.text(dx, 1.03, l, transform=ax.transAxes, fontweight='bold', fontsize=10)
def strip(ax, df, cats, colmap, names, xlabel, xlim):
    for i, c in enumerate(cats):
        v = df[df.key == c].value.values
        if len(v): ax.scatter(v, i + rng.uniform(-.18, .18, len(v)), s=12, color=colmap[c], alpha=.8, lw=0); ax.plot([np.median(v)] * 2, [i - .3, i + .3], 'k', lw=1.4)
    ax.set_yticks(range(len(cats))); ax.set_yticklabels([f"{names[c]} (n={int((df.key == c).sum())})" for c in cats]); ax.set_ylim(len(cats) - .5, -.5)
    ax.set_xscale('log'); ax.set_xticks([.1, .3, 1, 3, 10, 30]); ax.set_xticklabels(['0.1', '0.3', '1', '3', '10', '30']); ax.set_xlim(*xlim); ax.set_xlabel(xlabel)
air = cv[(cv.metric == 'Ta') & (cv.value > 0)]; surf = cv[cv.metric.isin(['Ts', 'LST'])]
# Fig 1 review coverage
T = [c for c in cov.columns if c not in ('id', 'cite', 'year')]
M = np.vstack([cov[T].values, np.full(len(T), 2)])
fig, ax = plt.subplots(figsize=(7.2, 5.6)); ax.imshow(M, cmap=ListedColormap(['#EEEEEE', '#9EC3E6', '#2F6DB5']), vmin=0, vmax=2, aspect='auto')
ax.set_yticks(range(len(M))); ax.set_yticklabels(list(cov.cite) + ['Present review']); ax.set_xticks(range(len(T))); ax.set_xticklabels(T, rotation=55, ha='left'); ax.xaxis.tick_top()
fig.savefig(OUT / 'Fig01_review_coverage.png'); plt.close(fig)
# Fig 4 temporal + journals
cp = corp.dropna(subset=['year']).copy(); cp['y2'] = cp.year.astype(int).clip(lower=2014)
tab = pd.crosstab(cp.y2, cp.family)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw={'width_ratios': [1.6, 1]})
tab.plot(kind='bar', stacked=True, ax=a, width=.75, colormap='tab20', legend=False); a.set_xlabel('Publication year'); a.set_ylabel('Documents')
jt = cp.journal.value_counts().head(10)[::-1]; b.barh(jt.index, jt.values, color='#5B7FA6'); b.set_xlabel('Documents'); letter(a, 'a'); letter(b, 'b', -1.2)
fig.tight_layout(); fig.savefig(OUT / 'Fig04_temporal_journals.png'); plt.close(fig)
# Fig 5 regions + climate
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.6))
pd.crosstab(corp.region, corp.type).sort_values('Primary study').plot(kind='barh', stacked=True, ax=a); a.set_xlabel('Documents')
p = corp[corp.type == 'Primary study']; pd.crosstab(p.family, p.koppen).plot(kind='barh', stacked=True, ax=b); b.set_xlabel('Primary studies')
fig.tight_layout(); fig.savefig(OUT / 'Fig05_regions_climate.png'); plt.close(fig)
# Fig 8 by solution
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 4.0))
strip(a, air.assign(key=air.sol), SOL, SCOL, SNAME, 'Max. air-temperature reduction (°C, log)', (.08, 10)); a.set_title('Air temperature')
strip(b, surf.assign(key=surf.sol), SOL, SCOL, SNAME, 'Max. surface/LST reduction (°C, log)', (.5, 50)); b.set_title('Surface or land-surface temperature')
fig.tight_layout(); fig.savefig(OUT / 'Fig08_cooling_by_solution.png'); plt.close(fig)
# Fig 9 metric + within-study pairs
MO = ['Ta', 'LST', 'Ts', 'MRT', 'PET', 'UTCI']; MC = dict(zip(MO, ['#2F6DB5', '#7B8FA6', '#5D6D7E', '#D9541E', '#E3A33B', '#B8860B']))
pos = cv[(cv.value > 0) & cv.metric.isin(MO)]
pp = pd.read_csv(D / 'within_study_pairs.csv')
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw={'width_ratios': [1.35, 1]})
strip(a, pos.assign(key=pos.metric), MO, MC, dict(zip(MO, MO)), 'Max. reduction (°C, log)', (.1, 50))
for _, r in pp.iterrows(): b.plot([0, 1], [r.surf, r.air], color=SCOL[r.sol], marker='o', ms=3, lw=1)
b.set_yscale('log'); b.set_xticks([0, 1]); b.set_xticklabels(['Surface/LST', 'Air']); b.set_xlim(-.3, 1.3); b.set_ylabel('Reduction (°C, log)')
print('within-study median surface/air ratio:', round((pp.surf / pp.air).median(), 1))
fig.tight_layout(); fig.savefig(OUT / 'Fig09_metric_bias.png'); plt.close(fig)
# Fig 10 method, scale, climate
fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.4)); K = ['A', 'B', 'C', 'D']; KC = dict(zip(K, ['#1B9E77', '#E6AB02', '#7570B3', '#2C7FB8']))
strip(ax[0, 0], air.assign(key=air.method), ['F', 'S'], {'F': '#2A9D8F', 'S': '#5D6D7E'}, {'F': 'Field', 'S': 'Simulation'}, 'Air (°C, log)', (.08, 10))
strip(ax[0, 1], air.assign(key=air.scale), ['C', 'N', 'U'], {'C': '#6A994E', 'N': '#386641', 'U': '#BC4749'}, {'C': 'Street', 'N': 'Neighbourhood', 'U': 'City'}, 'Air (°C, log)', (.08, 10))
strip(ax[1, 0], air[air.koppen.isin(K)].assign(key=lambda d: d.koppen), K, KC, dict(zip(K, K)), 'Air (°C, log)', (.08, 10))
strip(ax[1, 1], surf[surf.koppen.isin(K)].assign(key=lambda d: d.koppen), K, KC, dict(zip(K, K)), 'Surface/LST (°C, log)', (.5, 50))
fig.tight_layout(); fig.savefig(OUT / 'Fig10_method_scale_climate.png'); plt.close(fig)
# Fig 11 people-centred metrics
pc = cv[cv.metric.isin(['MRT', 'PET', 'UTCI'])]; order = [s for s in SOL if s in set(pc.sol)]
fig, ax = plt.subplots(figsize=(7.2, 3.4))
for i, s in enumerate(order):
    for m, mk, dy in [('MRT', 'o', -.2), ('PET', 's', 0), ('UTCI', '^', .2)]:
        v = pc[(pc.sol == s) & (pc.metric == m)].value.values; ax.scatter(v, np.full(len(v), i + dy), marker=mk, color=SCOL[s], edgecolor='k', lw=.3)
ax.axvline(0, color='grey', lw=.8); ax.axvspan(-8, 0, color='#F4CCCC', alpha=.5); ax.set_yticks(range(len(order))); ax.set_yticklabels([SNAME[s] for s in order]); ax.set_ylim(len(order) - .5, -.5)
ax.set_xlabel('Reported change (°C; positive = cooler)'); fig.tight_layout(); fig.savefig(OUT / 'Fig11_comfort_metrics.png'); plt.close(fig)
# Fig 12 suitability matrix
sm = pd.read_csv(D / 'suitability_matrix.csv', index_col=0)
fig, ax = plt.subplots(figsize=(7.2, 3.9)); ax.imshow(sm.values, cmap=ListedColormap(['#F4CCCC', '#FFF2CC', '#B6D7A8']), vmin=1, vmax=3, aspect='auto')
for (i, j), v in np.ndenumerate(sm.values): ax.text(j, i, {1: 'Low', 2: 'Med', 3: 'High'}[v], ha='center', va='center', fontsize=7)
ax.set_yticks(range(len(sm))); ax.set_yticklabels(sm.index); ax.set_xticks(range(sm.shape[1])); ax.set_xticklabels([c.replace('_', '\n') for c in sm.columns], fontsize=6); ax.xaxis.tick_top()
fig.savefig(OUT / 'Fig12_suitability_matrix.png'); plt.close(fig)
# Fig 14 evidence gaps
cnt = pd.crosstab(cv.sol, cv.metric).reindex(index=SOL, columns=MO, fill_value=0)
fld = cv[cv.method == 'F'].groupby('sol').size().reindex(SOL, fill_value=0); tot = cv.groupby('sol').size().reindex(SOL, fill_value=0)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw={'width_ratios': [1.6, 1]})
for i, s in enumerate(SOL):
    for j, m in enumerate(MO):
        n = cnt.loc[s, m]
        if n: a.scatter(j, i, s=40 + n * 28, color=SCOL[s], edgecolor='k', lw=.3); a.text(j, i, n, ha='center', va='center', fontsize=7)
        else: a.text(j, i, '×', ha='center', va='center', color='#B71C1C')
a.set_xticks(range(len(MO))); a.set_xticklabels(MO); a.set_yticks(range(len(SOL))); a.set_yticklabels([SNAME[s] for s in SOL]); a.set_ylim(len(SOL) - .5, -.6)
b.barh(range(len(SOL)), tot, color='#D0D0D0'); b.barh(range(len(SOL)), fld, color='#2A9D8F'); b.set_yticks([]); b.set_ylim(len(SOL) - .5, -.6); b.set_xlabel('Cooling values (field in green)')
fig.tight_layout(); fig.savefig(OUT / 'Fig14_evidence_gaps.png'); plt.close(fig)
print('values:', len(cv), 'studies:', cv.id.nunique(), '| median Ta', air.value.median(), '| median Ts', cv[cv.metric == 'Ts'].value.median())
print('figures written to', OUT)
