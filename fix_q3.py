import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import os
from collections import Counter

matplotlib.use('Agg')

df = pd.read_excel('سوق السيارات في 2026  (Responses).xlsx')
os.makedirs('charts/q3_fixed', exist_ok=True)

# ── The multi-select column ────────────────────────────────────────────────────
q3_col = df.columns[3]

# ── Arabic category names → English ───────────────────────────────────────────
category_map = {
    'موظفون':                'Employees',
    'تجار وأعمال حرة':       'Traders & freelancers',
    'الشركات والمؤسسات':     'Companies & institutions',
    'عامل باجرة يومية':      'Daily wage workers',
}

# ── Split each response by comma, strip spaces, translate, count ───────────────
counter = Counter()
for response in df[q3_col].dropna():
    parts = [p.strip() for p in str(response).split(',')]
    for part in parts:
        english = category_map.get(part, part)
        counter[english] += 1

labels = [item[0] for item in counter.most_common()]
values = [item[1] for item in counter.most_common()]
total_responses = df[q3_col].count()

print("Q3 — Individual category counts (multi-select fixed):")
print("-" * 45)
for label, value in zip(labels, values):
    pct = value / total_responses * 100
    print(f"  {label:<30} {value:>4}  ({pct:.1f}%)")
print(f"\nTotal respondents: {total_responses}")
print("(percentages exceed 100% because people could pick multiple categories)\n")

COLORS = ['#2196F3', '#4CAF50', '#FF9800', '#E91E63']
TITLE = 'Which Categories Consume EV/Hybrid Cars the Most?'
SUBTITLE = '(multi-select — respondents could choose more than one)'
FOOTNOTE = f'n = {total_responses} respondents'

# ── Chart 1: Horizontal bar ────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 4))
bars = ax.barh(labels, values, color=COLORS[:len(labels)], edgecolor='white', height=0.5)

for bar, value in zip(bars, values):
    pct = value / total_responses * 100
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
            f'{value}  ({pct:.1f}%)', va='center', ha='left', fontsize=11, color='#333333')

ax.set_title(f'{TITLE}\n{SUBTITLE}', fontsize=12, fontweight='bold', pad=12)
ax.set_xlabel('Number of Respondents Who Selected This Category', fontsize=10)
ax.set_xlim(0, max(values) * 1.4)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.text(0.99, 0.01, FOOTNOTE, ha='right', fontsize=8, color='gray', style='italic')
plt.tight_layout()
plt.savefig('charts/q3_fixed/q3_horizontal_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print('Saved: charts/q3_fixed/q3_horizontal_bar.png')

# ── Chart 2: Vertical bar ──────────────────────────────────────────────────────
import textwrap
fig, ax = plt.subplots(figsize=(8, 6))
wrapped = ['\n'.join(textwrap.wrap(l, width=14)) for l in labels]
bars = ax.bar(range(len(labels)), values, color=COLORS[:len(labels)], edgecolor='white', width=0.6)

for i, (bar, value) in enumerate(zip(bars, values)):
    pct = value / total_responses * 100
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
            f'{value}\n({pct:.1f}%)', ha='center', va='bottom', fontsize=10, color='#333333')

ax.set_xticks(range(len(labels)))
ax.set_xticklabels(wrapped, fontsize=10)
ax.set_title(f'{TITLE}\n{SUBTITLE}', fontsize=12, fontweight='bold', pad=12)
ax.set_ylabel('Number of Respondents', fontsize=10)
ax.set_ylim(0, max(values) * 1.3)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.text(0.99, 0.01, FOOTNOTE, ha='right', fontsize=8, color='gray', style='italic')
plt.tight_layout()
plt.savefig('charts/q3_fixed/q3_vertical_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print('Saved: charts/q3_fixed/q3_vertical_bar.png')

# ── Chart 3: Donut ─────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
wedges, texts, autotexts = ax.pie(
    values, labels=None, colors=COLORS[:len(labels)],
    autopct='%1.1f%%', pctdistance=0.75, startangle=90,
    wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2)
)
for at in autotexts:
    at.set_fontsize(10)
    at.set_color('white')
    at.set_fontweight('bold')

legend_labels = [f'{label}  ({val})' for label, val in zip(labels, values)]
ax.legend(wedges, legend_labels, loc='center left', bbox_to_anchor=(1, 0.5), fontsize=11, frameon=False)
ax.set_title(TITLE, fontsize=12, fontweight='bold', pad=14)
fig.text(0.99, 0.01, FOOTNOTE, ha='right', fontsize=8, color='gray', style='italic')
plt.tight_layout()
plt.savefig('charts/q3_fixed/q3_donut.png', dpi=150, bbox_inches='tight')
plt.close()
print('Saved: charts/q3_fixed/q3_donut.png')

# ── Chart 4: Stacked bar ───────────────────────────────────────────────────────
percentages = [v / total_responses * 100 for v in values]

fig, ax = plt.subplots(figsize=(9, 3.5))
left = 0
for i, (label, value, pct) in enumerate(zip(labels, values, percentages)):
    ax.barh(0, pct, left=left, color=COLORS[i % len(COLORS)],
            edgecolor='white', linewidth=1.5, height=0.5)
    if pct > 6:
        ax.text(left + pct / 2, 0, f'{pct:.1f}%',
                ha='center', va='center', fontsize=10, color='white', fontweight='bold')
    left += pct

ax.set_xlim(0, sum(percentages) * 1.02)
ax.set_ylim(-0.8, 1.2)
ax.axis('off')
ax.set_title(f'{TITLE}\n{SUBTITLE}', fontsize=12, fontweight='bold', pad=12)

legend_elements = [plt.Rectangle((0, 0), 1, 1, color=COLORS[i % len(COLORS)]) for i in range(len(labels))]
legend_labels2 = [f'{label} ({val})' for label, val in zip(labels, values)]
ax.legend(legend_elements, legend_labels2, loc='upper center',
          bbox_to_anchor=(0.5, -0.05), ncol=2, fontsize=10, frameon=False)

fig.text(0.99, 0.01, FOOTNOTE, ha='right', fontsize=8, color='gray', style='italic')
plt.tight_layout()
plt.savefig('charts/q3_fixed/q3_stacked_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print('Saved: charts/q3_fixed/q3_stacked_bar.png')

print('\nDone — all 4 Q3 charts saved to charts/q3_fixed/')