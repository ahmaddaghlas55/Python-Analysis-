import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

matplotlib.use('Agg')

df = pd.read_excel('سوق السيارات في 2026  (Responses).xlsx')

exp_col = df.columns[1]

# Exact strings from your file
experience_order = ['1-10 سنوات', '11-20 سنة', '21-30 سنة', 'اكثر من 30 سنة']
experience_labels = {
    '1-10 سنوات':     '1–10 yrs',
    '11-20 سنة':      '11–20 yrs',
    '21-30 سنة':      '21–30 yrs',
    'اكثر من 30 سنة': '30+ yrs',
}

targets = [
    (
        2, 'demand_drop',
        'Did EV/Hybrid Spread Reduce Demand for Fuel Cars?',
        {
            'انخفاض كبير جدا': 'Large drop',
            'انخفاض متوسط':    'Moderate drop',
            'لم يتأثر':        'No effect',
            'نعم، كبير جداً':  'Yes, very large',
        }
    ),
    (
        6, 'profits_higher',
        'Are EV/Hybrid Profits Higher Than Fuel Cars?',
        {
            'أعلى':           'Higher',
            'متساوية تقريبا': 'Roughly equal',
            'أقل':            'Lower',
        }
    ),
    (
        17, 'fuel_trade_worthwhile',
        'Is Fuel Car Trading Still Worth It?',
        {
            'نعم':        'Yes',
            'لا':         'No',
            'إلى حد ما': 'Somewhat',
        }
    ),
    (
        18, 'fuel_market_ending',
        'Will the Fuel Car Market End in the Next 10 Years?',
        {
            'نعم':                   'Yes, will end',
            'لا':                    'No, will not end',
            'سيتراجع لكن لن ينتهي': 'Will decline, not end',
        }
    ),
]

os.makedirs('charts/crosstab', exist_ok=True)

for col_idx, name, title, answer_map in targets:
    target_col = df.columns[col_idx]

    ct = pd.crosstab(df[exp_col], df[target_col], normalize='index') * 100

    # Reorder rows to experience progression
    existing_rows = [r for r in experience_order if r in ct.index]
    ct = ct.reindex(existing_rows)
    ct.index = [experience_labels[r] for r in ct.index]

    # Translate answer columns
    ct.columns = [answer_map.get(c, c) for c in ct.columns]

    fig, ax = plt.subplots(figsize=(10, 4))
    im = ax.imshow(ct.values, aspect='auto', cmap='YlOrRd', vmin=0, vmax=100)

    ax.set_xticks(range(len(ct.columns)))
    ax.set_xticklabels(ct.columns, fontsize=10)
    ax.set_yticks(range(len(ct.index)))
    ax.set_yticklabels(ct.index, fontsize=11)

    for i in range(len(ct.index)):
        for j in range(len(ct.columns)):
            val = ct.values[i, j]
            color = 'white' if val > 60 else 'black'
            ax.text(j, i, f'{val:.1f}%', ha='center', va='center',
                    fontsize=10, color=color, fontweight='bold')

    plt.colorbar(im, ax=ax, label='% within experience group')
    ax.set_title(title, fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('Answer', fontsize=10)
    ax.set_ylabel('Experience', fontsize=10)

    plt.tight_layout()
    path = f'charts/crosstab/{name}_heatmap.png'
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f'Saved: {path}')

print('\nDone. 4 heatmaps saved to charts/crosstab/')