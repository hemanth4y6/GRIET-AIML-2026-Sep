import matplotlib
import pandas as pd
matplotlib.use('Agg')
import matplotlib.pyplot as plt

df = pd.read_csv('digital_behaviour.csv')
df['Total_Screen_Time'] = df['Instagram_Minutes'] + df['YouTube_Minutes']

df['Day_label'] = [f'{i+1}' for i in range(len(df))]

plt.figure(figsize=(12,6))

plt.bar(df['Day_label'], df['Total_Screen_Time'], color='skyblue')

plt.title('Total_Screen_Time')
plt.xlabel('Days')
plt.ylabel('Screen_Time(minutes)')

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('charts/Total_Screen_Time.png')

plt.close()
plt.show() 