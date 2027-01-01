import numpy as np
import pandas as pd
df=pd.read_csv('day02.csv')

#Part A
apps = df[['Chat', 'Video', 'Study', 'Games']].to_numpy()
apps.shape 

#Part B

sum_apps = np.sum(apps, axis=1)
sum_apps = np.sum(apps, axis=0)

max_apps = np.max(apps, axis=1)
max_apps = np.max(apps, axis=0)

min_apps = np.min(apps, axis=1)
min_apps = np.min(apps, axis=0)

mean_apps = np.mean(apps, axis=1)
mean_apps = np.mean(apps, axis=0)

#Part C

winingapp = apps.argmax(axis=1) 

app,count=np.unique(winingapp, return_counts=True) 

winners=names[apps.argmax(axis=1)]

unique,counts=np.unique(winners, return_counts=True)
d=dict(zip(unique,counts)).items()

print(*d, sep='\n')

#Part D

per_day = apps.sum(axis=1)
shares=apps/per_day[:,None]*100

print(np.round(shares.mean(axis=0),1))

print(per_day.shape) 
print(per_day[:,None].shape)

per_app_max=data.max(axis=0)

scale=data/per_app_max

#Part E

weekend_mask=(df['Day']%6==0)|(df['Day']%7==0)

np.round(data[weekend_mask].mean(axis=0),1)

np.round(data[~weekend_mask].mean(axis=0),1)

#Part F






