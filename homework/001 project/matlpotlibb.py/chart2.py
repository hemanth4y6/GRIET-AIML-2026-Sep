from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use('Agg')
import matplotlib.pyplot as plt

project_dir = Path(__file__).resolve().parent.parent
df = pd.read_csv(project_dir / 'digital_behaviour.csv')

apps = ['Instagram', 'YouTube', 'WhatsApp', 'LinkedIn']

total_minutes = [
    df['Instagram_Minutes'].sum(),
    df['YouTube_Minutes'].sum(),
    df['WhatsApp_Minutes'].sum(),
    df['LinkedIn_Minutes'].sum()
]

plt.figure(figsize=(10, 6))

plt.bar(apps, total_minutes, color='skyblue')

plt.title('Total Time by App')
plt.xlabel('Apps')
plt.ylabel('Total Time (minutes)')

plt.tight_layout()

charts_dir = project_dir / 'charts'
charts_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(charts_dir / 'Total_Time_by_App.png')

plt.close()
plt.show()