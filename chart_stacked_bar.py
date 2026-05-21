import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import os

matplotlib.use('Agg')

df = pd.read_excel('سوق السيارات في 2026  (Responses).xlsx')
os.makedirs('charts/stacked_bar', exist_ok=True)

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

translations = {
    'experience': {'1-10 سنوات':'1-10 years','11-20 سنة':'11-20 years','21-30 سنة':'21-30 years','اكثر من 30 سنة':'30+ years'},
    'demand_drop': {'انخفاض متوسط':'Moderate drop','انخفاض كبير جدا':'Large drop','لم يتأثر':'No effect','نعم، كبير جداً':'Yes, very large drop'},
    'consumer_categories': {'موظفون':'Employees','تجار وأعمال حرة':'Traders & freelancers','الشركات والمؤسسات':'Companies & institutions','عامل باجرة يومية':'Daily wage workers','موظفون, الشركات والمؤسسات':'Employees, Companies','تجار وأعمال حرة, الشركات والمؤسسات':'Traders, Companies','موظفون, تجار وأعمال حرة':'Employees, Traders','موظفون, عامل باجرة يومية, تجار وأعمال حرة, الشركات والمؤسسات':'All categories','موظفون, عامل باجرة يومية, الشركات والمؤسسات':'Employees, Daily workers, Companies','عامل باجرة يومية, تجار وأعمال حرة, الشركات والمؤسسات':'Daily workers, Traders, Companies','موظفون, تجار وأعمال حرة, الشركات والمؤسسات':'Employees, Traders, Companies'},
    'regions': {'المدن':'Cities','القرى':'Villages','لا يوجد تركّز واضح':'No clear concentration'},
    'prices_high': {'نعم':'Yes','لا':'No','إلى حد ما':'Somewhat'},
    'profits_higher': {'أعلى':'Higher','متساوية تقريبا':'Roughly equal','أقل':'Lower'},
    'fuel_prices_dropped': {'نعم':'Yes','لا':'No','غير متأكد':'Not sure'},
    'payment_method': {'تقسيط مع دفعة مقدمة مسبقا':'Installments with down payment','عن طريق مؤسسات أو بنوك':'Through banks/institutions','تقسيط بالكامل':'Full installments','نقدا':'Cash'},
    'easier_to_supply': {'سيارات الوقود':'Fuel cars','السيارات الكهربائية والهجينة':'EV/Hybrid','متقاربة':'Similar'},
    'easier_to_inspect': {'سيارات الوقود':'Fuel cars','السيارات الكهربائية والهجينة':'EV/Hybrid','متقاربة':'Similar'},
    'more_expensive_maintenance': {'سيارات الوقود':'Fuel cars','السيارات الكهربائية والهجينة':'EV/Hybrid','متقاربة':'Similar'},
    'needs_more_daily_checkup': {'سيارات الوقود':'Fuel cars','السيارات الكهربائية والهجينة':'EV/Hybrid','متقاربة':'Similar'},
    'problems_ev': {'أبداً':'Never','بدرجة قليلة':'Rarely','بدرجة متوسطة':'Sometimes','بدرجة كبيرة':'Often'},
    'problems_fuel': {'أبداً':'Never','بدرجة قليلة':'Rarely','بدرجة متوسطة':'Sometimes','بدرجة كبيرة':'Often'},
    'customer_satisfaction_ev': {'أبداً':'Never','بدرجة قليلة':'Rarely','بدرجة متوسطة':'Sometimes','بدرجة كبيرة':'Often'},
    'ev_safer': {'أبداً':'Not at all','بدرجة قليلة':'Slightly','بدرجة متوسطة':'Moderately','بدرجة كبيرة':'Highly'},
    'fuel_trade_worthwhile': {'نعم':'Yes','لا':'No','إلى حد ما':'Somewhat'},
    'fuel_market_ending': {'نعم':'Yes, will end','لا':'No, will not end','سيتراجع لكن لن ينتهي':'Will decline but not end'},
}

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

COLORS = ['#2196F3','#4CAF50','#FF9800','#E91E63','#9C27B0','#00BCD4','#FF5722','#607D8B','#8BC34A','#FFC107','#795548']

for key, col in columns.items():
    translated = df[col].map(translations[key])
    counts = translated.value_counts()
    total = counts.sum()
    options = counts.index.tolist()
    values = counts.values
    percentages = values / total * 100

    fig, ax = plt.subplots(figsize=(8, 3.5))

    left = 0
    for i, (option, value, pct) in enumerate(zip(options, values, percentages)):
        bar = ax.barh(0, pct, left=left, color=COLORS[i % len(COLORS)],
                      edgecolor='white', linewidth=1.5, height=0.5)
        if pct > 6:
            ax.text(left + pct / 2, 0, f'{pct:.1f}%',
                    ha='center', va='center', fontsize=9, color='white', fontweight='bold')
        left += pct

    ax.set_xlim(0, 100)
    ax.set_ylim(-0.8, 1.2)
    ax.axis('off')
    ax.set_title(titles[key], fontsize=13, fontweight='bold', pad=14)

    # Legend below the bar
    legend_elements = [plt.Rectangle((0, 0), 1, 1, color=COLORS[i % len(COLORS)])
                       for i in range(len(options))]
    legend_labels = [f'{opt} ({val})' for opt, val in zip(options, values)]
    ax.legend(legend_elements, legend_labels, loc='upper center',
              bbox_to_anchor=(0.5, -0.05), ncol=2, fontsize=9, frameon=False)

    fig.text(0.99, 0.01, f'n = {total}', ha='right', fontsize=8, color='gray', style='italic')

    plt.tight_layout()
    plt.savefig(f'charts/stacked_bar/{key}.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f'Saved: charts/stacked_bar/{key}.png')

print('\nDone — stacked bar charts saved.')