from pathlib import Path
import matplotlib
import pandas as pd
matplotlib.use('Agg')
import matplotlib.pyplot as plt

project_dir = Path(__file__).resolve().parent.parent
df = pd.read_csv(project_dir / 'digital_behaviour.csv')

instagram = df['Instagram_Minutes'].sum()
youtube = df['YouTube_Minutes'].sum()
whatsapp = df['WhatsApp_Minutes'].sum()
linkedin = df['LinkedIn_Minutes'].sum()

apps = ['Instagram', 'YouTube', 'WhatsApp', 'LinkedIn']
total_minutes = [instagram, youtube, whatsapp, linkedin]

df['Day_label'] = [f'{i+1}' for i in range(len(df))]

plt.figure(figsize=(8,8))

plt.pie(total_minutes,labels=apps,autopct='%1.1f%%',startangle=90) 

plt.title('Total app time')

plt.tight_layout()

charts_dir = project_dir / 'charts'
charts_dir.mkdir(parents=True, exist_ok=True)

plt.savefig(charts_dir /'total_app_time.png')

plt.close()