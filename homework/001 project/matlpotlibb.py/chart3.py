from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use('Agg')
import matplotlib.pyplot as plt

project_dir = Path(__file__).resolve().parent.parent
df = pd.read_csv(project_dir / 'digital_behaviour.csv')

df['Total_Screen_Time'] = (
    df['Instagram_Minutes'] +
    df['YouTube_Minutes'] +
    df['WhatsApp_Minutes'] +
    df['LinkedIn_Minutes']
)

df['Day_label'] = [f'{i+1}' for i in range(len(df))]

plt.figure(figsize=(10, 6))

plt.plot(df['Day_label'], df['Study_Minutes'], label='Study Minutes')
plt.plot(df['Day_label'], df['Total_Screen_Time'], label='Total Screen Time')

plt.title('Study vs Screen Time')
plt.xlabel('Days')
plt.ylabel('Minutes')

plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

charts_dir = project_dir / 'charts'
charts_dir.mkdir(parents=True, exist_ok=True)

plt.savefig(charts_dir / 'study_vs_screen_time.png')

plt.close()