import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

#Part A

apps=["Video","Chat","Study","Games"]
df = pd.read_csv("day02_usage.csv")

usage=df[apps].to_numpy()
days=df["Day"].to_numpy()
per_day=usage.sum(axis=1) 
shares= usage/per_day[:,None]*100 
#(30,4)/(30,)

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11,8)) 

for i,app in enumerate(apps):
    ax1.plot(days, usage[:,i],marker="o",markersize=3,linewidth=1.6,label=app)

fig.savefig("step_06_output.png")

#Part B



ax1.set_title("Daily Usage of Apps")
ax1.set_xlabel("Day")
ax1.set_ylabel("Usage (minutes)")
ax1.legend(frameon=False)
ax1.grid(alpha=0.3)

fig.savefig("step_06_output.png")




