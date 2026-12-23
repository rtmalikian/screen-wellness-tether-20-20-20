"""Build Figures 1-3 for the Week 9 manuscript (revision 2) from the deposited data.

Figure 1: author record outcome counts, Week 8 vs Week 9 (from the two
CSV datasets; the Week 8 CSV is the copy deposited in this folder,
week8_pr_dataset.csv, SHA-256
a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0).
Figure 2: the ten new pull requests and the four status changes since
Week 8 (from the Week 9 CSV and the deposited Week 8 CSV, matched on
repository + number with the owner prefix stripped). Values are computed
from the data, not typed as literals.
Figure 3: published pooled effect sizes behind Tether's features, split
into three per-outcome panels with an explicit non-comparability banner
(literature data, sources named in the caption and the reference list;
not new analysis). Gale's glucose and insulin iAUC reductions are
sign-flipped for display: every bar points the way a larger number
means a better outcome for the user. Gale uses the full-text glucose
interval (-0.43 to -0.16), flipped to 0.16-0.43. Papakonstantinou's bars
are the Bayesian model-averaged estimate (d = 0.14, 95% CrI 0.09-0.19)
and the publication-bias-adjusted estimate (d = 0.01, 95% CrI 0.00-0.09).
Loop-2 re-render (9 Dec 2026, Gate 5 round 1): title and banner given
separate lines with explicit top anchoring, per-panel x-limits so bar
lengths are not comparable across panels, annotation text kept inside
the canvas, I-squared values at one decimal, Krukowski I-squared added,
and the sign-flip footnote printed inside the figure.

All GitHub figure inputs are read from week9_pr_dataset.csv and the
search JSON snapshots in this folder. The script asserts the CSV row
counts and outcome counts against the three author-search pages, the
dataset SHA-256 against the extraction summary, the Table 1 derived
percentages, the three most active repositories, and the new-row and
status-change breakdowns, so a data correction cannot silently leave
the figures or the tables stale. It also asserts the Tether repository
counts named in section 3.2 (stars, watchers, forks, open issues,
commits, pull requests) against the deposited Tether snapshots.
"""
import csv
import hashlib
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = '/home/hatch/workspace/publications/weekly-series/week9-screen-wellness-tether'
OUT = os.path.join(HERE, 'figures')
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})

# ---- Dataset checksums ----
def sha256(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()

assert sha256(os.path.join(HERE, 'week9_pr_dataset.csv')) == \
    '87a857f0a3acbfe3d1641d2a33cac00fb8692b74d67edec84f0a8aeace260e94'
assert sha256(os.path.join(HERE, 'week8_pr_dataset.csv')) == \
    'a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0'

rows = []
with open(os.path.join(HERE, 'week9_pr_dataset.csv'), newline='') as fh:
    for row in csv.DictReader(fh):
        rows.append(row)
assert len(rows) == 275, len(rows)

# ---- Full-record outcome counts, recomputed from the search pages ----
merged = closed = open_ = 0
repos = set()
for p in ['search_all_p1.json', 'search_all_p2.json', 'search_all_p3.json']:
    data = json.load(open(os.path.join(HERE, p)))
    assert data['total_count'] == 275, (p, data['total_count'])
    for it in data['items']:
        repos.add(it['repository_url'].split('/')[-1])
        if it['state'] == 'open':
            open_ += 1
        elif it.get('pull_request', {}).get('merged_at'):
            merged += 1
        else:
            closed += 1
assert (merged, closed, open_) == (95, 72, 108), (merged, closed, open_)
assert len(repos) == 106, len(repos)
assert len({r['number'] + r['repository'] for r in rows}) == 275

# ---- Table 1 derived percentages, recomputed ----
assert round(100 * merged / 275, 1) == 34.5
assert round(100 * merged / (merged + closed), 1) == 56.9

# ---- Week 8 comparison counts, recomputed from the deposited Week 8 CSV ----
w8 = list(csv.DictReader(open(os.path.join(HERE, 'week8_pr_dataset.csv'))))
assert len(w8) == 265, len(w8)
w8_merged = sum(1 for r in w8 if r['merged'] == 'True')
w8_closed = sum(1 for r in w8 if r['merged'] != 'True' and r['state'] == 'closed')
w8_open = sum(1 for r in w8 if r['state'] == 'open')
assert (w8_merged, w8_closed, w8_open) == (88, 70, 107), (w8_merged, w8_closed, w8_open)
assert round(100 * w8_merged / 265, 1) == 33.2
assert round(100 * w8_merged / (w8_merged + w8_closed), 1) == 55.7

# ---- Most active repositories (named in section 3.1) ----
from collections import Counter
repo_counts = Counter(r['repository'] for r in rows)
assert repo_counts.most_common(1) == [('chroma', 11)]
assert set(repo_counts.most_common(3)) == {('chroma', 11), ('anything-llm', 9), ('MONAI', 9)}, \
    repo_counts.most_common(3)

# ---- Tether repository counts, as named in section 3.2 ----
tether_repo = json.load(open(os.path.join(HERE, 'repo_tether.json')))
assert (tether_repo['stargazers_count'], tether_repo['watchers_count'],
        tether_repo['subscribers_count'], tether_repo['forks_count'],
        tether_repo['open_issues_count']) == (0, 0, 0, 0, 14), tether_repo
tether_issues = json.load(open(os.path.join(HERE, 'issues_tether.json')))
assert tether_issues['total_count'] == 14 and len(tether_issues['items']) == 14
tether_commits = json.load(open(os.path.join(HERE, 'commits_tether.json')))
assert len(tether_commits) == 6, len(tether_commits)
tether_prs = json.load(open(os.path.join(HERE, 'prs_tether.json')))
assert tether_prs['total_count'] == 0 and len(tether_prs['items']) == 0

# ---- New rows and status changes since Week 8 ----
def norm(s):
    return s.rsplit('/', 1)[-1]

w8_keys = {(norm(r['repo']), r['pr_number']) for r in w8}
new_rows = [r for r in rows if (r['repository'], r['number']) not in w8_keys]
assert len(new_rows) == 10, len(new_rows)
new_merged = sum(1 for r in new_rows if r['merged'] == 'True')
new_closed = sum(1 for r in new_rows if r['merged'] != 'True' and r['state'] == 'closed')
new_open = sum(1 for r in new_rows if r['state'] == 'open')
assert (new_merged, new_closed, new_open) == (4, 1, 5), (new_merged, new_closed, new_open)
w9_by_key = {(r['repository'], r['number']): r for r in rows}
to_merged = to_closed = 0
for r in w8:
    s = w9_by_key.get((norm(r['repo']), r['pr_number']))
    if s and (s['state'] != r['state'] or s['merged'] != r['merged']):
        if s['merged'] == 'True':
            to_merged += 1
        else:
            to_closed += 1
assert (to_merged, to_closed) == (3, 1), (to_merged, to_closed)

# ---- Figure 1: Week 8 vs Week 9 outcome counts ----
labels = ['Merged', 'Closed\nunmerged', 'Open']
w8_counts = [w8_merged, w8_closed, w8_open]
w9_counts = [merged, closed, open_]
x = np.arange(len(labels))
width = 0.36
fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.bar(x - width / 2, w8_counts, width, label='Week 8 (2 Dec 2026, n=265)')
ax.bar(x + width / 2, w9_counts, width, label='Week 9 (9 Dec 2026, n=275)')
for i, v in enumerate(w8_counts):
    ax.text(i - width / 2, v + 2, str(v), ha='center', fontsize=10)
for i, v in enumerate(w9_counts):
    ax.text(i + width / 2, v + 2, str(v), ha='center', fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel('Pull requests')
ax.set_title('Author record by outcome: Week 8 vs Week 9')
ax.set_ylim(0, 125)
ax.legend(fontsize=10)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'figure1-pr-outcomes-week8-week9.png'), dpi=200)
plt.close(fig)

# ---- Figure 2: new rows and status changes (values computed above) ----
fig, ax = plt.subplots(figsize=(7.5, 4.2))
cats = ['New, merged', 'New, open', 'New, closed\nunmerged',
        'Status change:\nopen to merged', 'Status change:\nopen to closed']
vals = [new_merged, new_open, new_closed, to_merged, to_closed]
colors = ['#2e7d32', '#1565c0', '#ef6c00', '#66bb6a', '#ffa726']
bars = ax.bar(cats, vals, color=colors)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.15, str(v), ha='center', fontsize=11)
ax.set_ylabel('Pull requests')
ax.set_title('Movement in the author record, 2 to 9 December 2026 (10 new, 4 status changes)')
ax.set_ylim(0, 6)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'figure2-week9-movement.png'), dpi=200)
plt.close(fig)

# ---- Figure 3: published pooled effects, three per-outcome panels ----
# (label, point, lower, upper, interval kind, I-squared note)
# Gale's glucose and insulin iAUC reductions are sign-flipped for display.
# Panels use separate x-scales on purpose: bar lengths must not invite
# ranking across panels. The sign-flip footnote is printed in the figure.
panel_a = [  # Albulescu 2022, micro-breaks (d)
    ('Vigour', 0.36, 0.16, 0.55, '95% CI', 'I² 41.2%'),
    ('Fatigue', 0.35, 0.19, 0.50, '95% CI', 'I² 0.0%'),
    ('Performance', 0.16, -0.04, 0.37, '95% CI', 'I² 59.5%'),
    ('Performance, trim-and-fill adjusted', 0.22, 0.02, 0.43, '95% CI', ''),
]
panel_b = [  # Gale 2026, activity breaks (SMD, sign-flipped)
    ('Glucose iAUC*', 0.30, 0.16, 0.43, '95% CI', 'I² 80.1%'),
    ('Insulin iAUC*', 0.30, 0.14, 0.46, '95% CI', 'I² 87.2%'),
]
panel_c = [  # Feedback and social norms
    ('Feedback on self-monitoring\n(Krukowski 2024)', 0.29, 0.16, 0.43, '95% CI', 'I² 9.1%'),
    ('Social norms, Bayesian\nmodel-averaged (Papakonstantinou 2025)', 0.14, 0.09, 0.19, '95% CrI', ''),
    ('Social norms, bias-adjusted\n(Papakonstantinou 2025)', 0.01, 0.00, 0.09, '95% CrI', ''),
]

fig, axes = plt.subplots(3, 1, figsize=(8.2, 9.6), sharex=False)
fig.suptitle('Published pooled effects behind Tether features (not new analysis)',
             fontsize=12, y=0.995, va='top')
fig.text(0.5, 0.958,
         'EFFECTS ARE NOT COMPARABLE ACROSS PANELS: different outcomes, '
         'populations and measures.',
         ha='center', va='top', fontsize=10, fontweight='bold', color='#b71c1c')
titles = [
    'A. Micro-breaks (Albulescu 2022, d)',
    'B. Activity breaks (Gale 2026, SMD*)',
    'C. Feedback and social norms (d)',
]
xlims = [(-0.15, 1.20), (-0.15, 1.05), (-0.15, 1.05)]
for ax, panel, title, xlim in zip(axes, [panel_a, panel_b, panel_c], titles, xlims):
    names = [e[0] for e in panel]
    pts = [e[1] for e in panel]
    los = [e[1] - e[2] for e in panel]
    his = [e[3] - e[1] for e in panel]
    y = np.arange(len(names))
    ax.errorbar(pts, y, xerr=[los, his], fmt='o', color='#1a237e',
                ecolor='#1a237e', capsize=4, markersize=6)
    ax.axvline(0, color='#b71c1c', linewidth=1.2)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=9.5)
    ax.invert_yaxis()
    ax.set_title(title, loc='left', fontsize=11)
    ax.set_xlim(*xlim)
    ax.spines[['top', 'right']].set_visible(False)
    for i, e in enumerate(panel):
        tag = e[4] + ('; ' + e[5] if e[5] else '')
        ax.text(e[3] + 0.02, i, '%.2f [%.2f–%.2f]  %s' % (e[1], e[2], e[3], tag),
                va='center', fontsize=8)
axes[0].tick_params(labelbottom=False)
axes[1].tick_params(labelbottom=False)
axes[-1].set_xlabel('Standardised effect (d or SMD), larger = better for the user')
fig.text(0.01, 0.005,
         '* Gale values are reductions in glucose and insulin iAUC, shown sign-flipped '
         'so larger is better (un-flipped SMD −0.30 for both).',
         ha='left', va='bottom', fontsize=8.5)
fig.tight_layout(rect=[0, 0.03, 1, 0.93])
fig.savefig(os.path.join(OUT, 'figure3-published-pooled-effects.png'), dpi=200)
plt.close(fig)

print('Figures built: 1, 2, 3')
print('Week 9 counts: merged %d, closed %d, open %d, repos %d' % (merged, closed, open_, len(repos)))
print('New rows: %d (merged %d, open %d, closed %d); status changes: %d (to merged %d, to closed %d)'
      % (len(new_rows), new_merged, new_open, new_closed, to_merged + to_closed, to_merged, to_closed))
print('Top repos:', repo_counts.most_common(3))
