import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# Use non-interactive backend (important for WSL)
matplotlib.use('Agg')

# ── Load data ──────────────────────────────────────────────────────────────────
df = pd.read_excel('سوق السيارات في 2026  (Responses).xlsx')
print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")

# ── Output folder ──────────────────────────────────────────────────────────────
os.makedirs('charts', exist_ok=True)

# ── Column references ──────────────────────────────────────────────────────────
columns = {
    'experience':                 df.columns[1],
    'demand_drop':                df.columns[2],
    'consumer_categories':        df.columns[3],
    'regions':                    df.columns[4],
    'prices_high':                df.columns[5],
    'profits_higher':             df.columns[6],
    'fuel_prices_dropped':        df.columns[7],
    'payment_method':             df.columns[8],
    'easier_to_supply':           df.columns[9],
    'easier_to_inspect':          df.columns[10],
    'more_expensive_maintenance': df.columns[11],
    'needs_more_daily_checkup':   df.columns[12],
    'problems_ev':                df.columns[13],
    'problems_fuel':              df.columns[14],
    'customer_satisfaction_ev':   df.columns[15],
    'ev_safer':                   df.columns[16],
    'fuel_trade_worthwhile':      df.columns[17],
    'fuel_market_ending':         df.columns[18],
}

# ── Arabic → English mappings ──────────────────────────────────────────────────
translations = {
    'experience': {
        '1-10 سنوات':       '1-10 years',
        '11-20 سنة':        '11-20 years',
        '21-30 سنة':        '21-30 years',
        'اكثر من 30 سنة':   '30+ years',
    },
    'demand_drop': {
        'انخفاض متوسط':     'Moderate drop',
        'انخفاض كبير جدا':  'Large drop',
        'لم يتأثر':         'No effect',
        'نعم، كبير جداً':   'Yes, very large drop',
    },
    'consumer_categories': {
        'موظفون':                                                        'Employees',
        'تجار وأعمال حرة':                                              'Traders & freelancers',
        'الشركات والمؤسسات':                                            'Companies & institutions',
        'عامل باجرة يومية':                                             'Daily wage workers',
        'موظفون, الشركات والمؤسسات':                                    'Employees, Companies',
        'تجار وأعمال حرة, الشركات والمؤسسات':                          'Traders, Companies',
        'موظفون, تجار وأعمال حرة':                                      'Employees, Traders',
        'موظفون, عامل باجرة يومية, تجار وأعمال حرة, الشركات والمؤسسات':'All categories',
        'موظفون, عامل باجرة يومية, الشركات والمؤسسات':                 'Employees, Daily workers, Companies',
        'عامل باجرة يومية, تجار وأعمال حرة, الشركات والمؤسسات':       'Daily workers, Traders, Companies',
        'موظفون, تجار وأعمال حرة, الشركات والمؤسسات':                  'Employees, Traders, Companies',
    },
    'regions': {
        'المدن':                'Cities',
        'القرى':                'Villages',
        'لا يوجد تركّز واضح':  'No clear concentration',
    },
    'prices_high': {
        'نعم':          'Yes',
        'لا':           'No',
        'إلى حد ما':   'Somewhat',
    },
    'profits_higher': {
        'أعلى':             'Higher',
        'متساوية تقريبا':   'Roughly equal',
        'أقل':              'Lower',
    },
    'fuel_prices_dropped': {
        'نعم':          'Yes',
        'لا':           'No',
        'غير متأكد':    'Not sure',
    },
    'payment_method': {
        'تقسيط مع دفعة مقدمة مسبقا':  'Installments with down payment',
        'عن طريق مؤسسات أو بنوك':     'Through banks/institutions',
        'تقسيط بالكامل':               'Full installments',
        'نقدا':                        'Cash',
    },
    'easier_to_supply': {
        'سيارات الوقود':                'Fuel cars',
        'السيارات الكهربائية والهجينة': 'EV/Hybrid',
        'متقاربة':                      'Similar',
    },
    'easier_to_inspect': {
        'سيارات الوقود':                'Fuel cars',
        'السيارات الكهربائية والهجينة': 'EV/Hybrid',
        'متقاربة':                      'Similar',
    },
    'more_expensive_maintenance': {
        'سيارات الوقود':                'Fuel cars',
        'السيارات الكهربائية والهجينة': 'EV/Hybrid',
        'متقاربة':                      'Similar',
    },
    'needs_more_daily_checkup': {
        'سيارات الوقود':                'Fuel cars',
        'السيارات الكهربائية والهجينة': 'EV/Hybrid',
        'متقاربة':                      'Similar',
    },
    'problems_ev': {
        'أبداً':            'Never',
        'بدرجة قليلة':     'Rarely',
        'بدرجة متوسطة':    'Sometimes',
        'بدرجة كبيرة':     'Often',
    },
    'problems_fuel': {
        'أبداً':            'Never',
        'بدرجة قليلة':     'Rarely',
        'بدرجة متوسطة':    'Sometimes',
        'بدرجة كبيرة':     'Often',
    },
    'customer_satisfaction_ev': {
        'أبداً':            'Never',
        'بدرجة قليلة':     'Rarely',
        'بدرجة متوسطة':    'Sometimes',
        'بدرجة كبيرة':     'Often',
    },
    'ev_safer': {
        'أبداً':            'Not at all',
        'بدرجة قليلة':     'Slightly',
        'بدرجة متوسطة':    'Moderately',
        'بدرجة كبيرة':     'Highly',
    },
    'fuel_trade_worthwhile': {
        'نعم':          'Yes',
        'لا':           'No',
        'إلى حد ما':   'Somewhat',
    },
    'fuel_market_ending': {
        'نعم':                      'Yes, will end',
        'لا':                       'No, will not end',
        'سيتراجع لكن لن ينتهي':    'Will decline but not end',
    },
}

# ── Human-readable question titles for chart headings ─────────────────────────
titles = {
    'experience':                 'Years of Experience in Car Trading',
    'demand_drop':                'Did EV/Hybrid Spread Reduce Demand for Fuel Cars?',
    'consumer_categories':        'Which Categories Consume EV/Hybrid Cars the Most?',
    'regions':                    'Where is EV/Hybrid Consumption Concentrated?',
    'prices_high':                'Are EV/Hybrid Prices High Relative to Their Value?',
    'profits_higher':             'Are EV/Hybrid Profits Higher Than Fuel Cars?',
    'fuel_prices_dropped':        'Did EV/Hybrid Spread Cause Fuel Car Prices to Drop?',
    'payment_method':             'Most Common Payment Method for EV/Hybrid Cars',
    'easier_to_supply':           'Which is Easier to Source and Supply to Customers?',
    'easier_to_inspect':          'Which is Easier to Inspect When Buying/Selling?',
    'more_expensive_maintenance': 'Which is More Expensive to Maintain?',
    'needs_more_daily_checkup':   'Which Requires More Daily Inspection?',
    'problems_ev':                'Post-Sale Problems with EV/Hybrid Customers',
    'problems_fuel':              'Post-Sale Problems with Fuel Car Customers',
    'customer_satisfaction_ev':   'Customer Satisfaction After Buying EV/Hybrid',
    'ev_safer':                   'Do EV/Hybrid Cars Provide Higher Safety for Consumers?',
    'fuel_trade_worthwhile':      'Is Fuel Car Trading Still Worth It?',
    'fuel_market_ending':         'Will the Fuel Car Market End in the Next 10 Years?',
}

# ── Chart colors ───────────────────────────────────────────────────────────────
COLORS = ['#2196F3', '#4CAF50', '#FF9800', '#E91E63',
          '#9C27B0', '#00BCD4', '#FF5722', '#607D8B']

# ── Generate one PNG per question ─────────────────────────────────────────────
for key, col in columns.items():
    translated = df[col].map(translations[key])
    counts = translated.value_counts()
    total = counts.sum()

    fig, ax = plt.subplots(figsize=(9, 5))

    bars = ax.barh(
        counts.index.tolist(),
        counts.values,
        color=COLORS[:len(counts)],
        edgecolor='white',
        height=0.6,
    )

    # Add count + percentage labels on each bar
    for bar, value in zip(bars, counts.values):
        pct = value / total * 100
        ax.text(
            bar.get_width() + 0.5,
            bar.get_y() + bar.get_height() / 2,
            f'{value}  ({pct:.1f}%)',
            va='center', ha='left', fontsize=10, color='#333333'
        )

    ax.set_title(titles[key], fontsize=13, fontweight='bold', pad=14)
    ax.set_xlabel('Number of Responses', fontsize=10)
    ax.set_xlim(0, counts.max() * 1.35)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.tick_params(axis='y', labelsize=10)
    ax.tick_params(axis='x', labelsize=9)

    # Footer with total responses
    fig.text(0.99, 0.01, f'n = {total}', ha='right',
             fontsize=8, color='gray', style='italic')

    plt.tight_layout()
    filename = f'charts/{key}.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    print(f'Saved: {filename}')

print('\nDone! All charts saved to the charts/ folder.')