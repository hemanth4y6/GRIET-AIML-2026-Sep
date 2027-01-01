#Part A

import pandas as pd 

#Part B

df = pd.read_csv('digital_behaviour.csv')

#Part C

print(df.head())
print(df.tail())
print(df.shape)
print((list(df.columns)))
#df.
print(df.describe())

#Part D

df['instagram_minutes']
df['date','instagram_minutes']

#Part E

total=df['instagram_minutes'].sum()
avg=round(df['study_minutes'].mean(),2)
heaviest_day=df['youtube_minutes'].max()

#Part F 

df[df['instagram_minutes']>100] 
df[df['study_minutes']>180] 
df[df['study_minutes']<df['instagram_minutes']] 

#Part G

df.sort_values('instagram_minutes', ascending=False).head(5)  
df.sort_values('study_minutes', ascending=False).head() 
#top 5 insta days

#Part H 

df['total_screentime'] = (df['instagram_minutes']+df['study_minutes']+df['youtube_minutes']) 
df['scren_hrs'] = (df['total_screentime']/60).round(2) 
df['digital_balance']=(df['study_minutes']/df['total_screentime']).round(2) 

#Part I

df['day_type']='normal'
df.loc[df['total_screentime']>300,"day_type"]="Heavy"

##Part J 

app_total=app_totals={"Instagram":df["instagram_minutes"].sum(),
"Study":df['study_minutes'].sum(),"Youtube":df['youtube_minutes'].sum()} 

biggest_app = max(app_totals, key=app_totals.get) 

heavy_day=df.loc[df['total_screentime'],idxmax()] 

#Best_studyday
#if( df['total_screentime'-'study_minutes'] < df['total_screentime'-'instagram_minutes'] ) 
    #Best_studyday=df['day_type'] 

study_onheavyday=df['heaviest_day'] 

#avg_digbal=df['digital_balance'].mean() 
for app, mins in app_totals.items():
    print(f"  {app:<10} {mins:>6} min  ({round(mins/60,1)} hrs)") 


