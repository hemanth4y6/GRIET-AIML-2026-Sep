import pandas as pd 
df = pd.read_csv('day02_usage.csv')

Chat = df['Chat'].to_numpy() 
Vedio = df['Vedio'].to_numpy() 
Study = df['Study'].to_numpy() 
Games = df['Games'].to_numpy() 

print(len(Chat)) 
print(len(Vedio)) 
print(len(Study)) 
print(len(Games)) 

print(Chat.sum())
print(Vedio.sum())
print(Study.sum())
print(Games.sum())

print(round(Chat.mean(),1)) 
print(round(Vedio.mean(),1))
print(round(Study.mean(),1))
print(round(Games.mean(),1))

diff=Study-Games    


