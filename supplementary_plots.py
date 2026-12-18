# Figure S3: per-flaw detection, T vs V (n = 12 reviews per notebook-condition pair).
import csv, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = 'data/anonymized/'
ok = {r['participant_id'] for r in csv.DictReader(open(D + 'demographics.csv')) if int(list(r.values())[9]) >= 2}
cnt = {}
for r in csv.DictReader(open(D + 'sessions.csv')):
    if r['participant'] not in ok: continue
    for f in ('flaw1', 'flaw2'):
        k = (r['notebook'], f, r['condition']); a = cnt.get(k, [0, 0])
        cnt[k] = [a[0] + int(r[f + '_found']), a[1] + 1]
rows = [('imdb_reviews', 'flaw1', 'IMDB P1 · train/test preprocessing mismatch'),
        ('imdb_reviews', 'flaw2', 'IMDB P2 · Model B scored on synthetic data'),
        ('energy_consumption', 'flaw1', 'Energy P1 · random training features'),
        ('energy_consumption', 'flaw2', 'Energy P2 · Model A tested on training data')]
T, V = '#E69F00', '#0072B2'
fig, ax = plt.subplots(figsize=(7.2, 2.8))
for i, (nb, f, lab) in enumerate(rows):
    y = len(rows) - 1 - i
    (kt, nt), (kv, nv) = cnt[(nb, f, 'T')], cnt[(nb, f, 'V')]
    pt, pv = 100 * kt / nt, 100 * kv / nv
    ax.plot([pt, pv], [y, y], color='#BBBBBB', lw=2, zorder=1)
    ax.scatter(pt, y, s=70, color=T, marker='s', edgecolor='white', lw=2, zorder=2, label='Text (T)' if i == 0 else None)
    ax.scatter(pv, y, s=80, color=V, marker='o', edgecolor='white', lw=2, zorder=2, label='Visual (V)' if i == 0 else None)
    for p, k, n in ((pt, kt, nt), (pv, kv, nv)):
        ax.annotate(f'{k}/{n}', (p, y), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8, color='#333333')
ax.set_yticks(range(len(rows)), [r[2] for r in rows][::-1], fontsize=8.5)
ax.set_xlim(20, 108); ax.set_ylim(-0.6, len(rows) - 0.3)
ax.set_xlabel('Reviews that detected the flaw (%)', fontsize=9)
ax.grid(axis='x', color='#EEEEEE'); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(axis='y', length=0)
ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=8.5)
fig.tight_layout()
for ext in ('png', 'pdf'): fig.savefig(f'findings/supplementary/s3_per_flaw_detection.{ext}', dpi=200)

# Figure S7: per-participant helpfulness difference (V - T), integer values -> histogram, not a density.
r = list(csv.reader(open(D + 'post_study_survey.csv')))
diff = [int(x[9]) - int(x[10]) for x in r[1:] if x[1] in ok]
vals = range(-5, 6)
counts = [diff.count(v) for v in vals]
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.bar(vals, counts, width=0.8, color=[T if v < 0 else ('#BBBBBB' if v == 0 else V) for v in vals], edgecolor='white', lw=2)
for v, c in zip(vals, counts):
    if c: ax.annotate(str(c), (v, c), xytext=(0, 3), textcoords='offset points', ha='center', fontsize=8, color='#333333')
ax.set_xticks(list(vals)); ax.set_xlabel('Helpfulness rating, visual minus textual (1–6 scale)', fontsize=9)
ax.set_ylabel('Participants', fontsize=9); ax.set_ylim(0, max(counts) + 1.5)
ax.text(-5.2, max(counts) + 0.6, 'Text rated higher', fontsize=8, color='#555555')
ax.text(5.2, max(counts) + 0.6, 'Visual rated higher', fontsize=8, color='#555555', ha='right')
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.grid(axis='y', color='#EEEEEE'); ax.set_axisbelow(True)
fig.tight_layout()
for ext in ('png', 'pdf'): fig.savefig(f'findings/supplementary/s7_helpfulness_diff.{ext}', dpi=200)
