import csv
from pathlib import Path
import numpy as np

csv_path = Path(__file__).resolve().parent / "digital_behaviour.csv"

insta_minutes = []
study_minutes = []

with open(csv_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        insta_minutes.append(int(row["Instagram_Minutes"]))
        study_minutes.append(int(row["Study_Minutes"]))

insta_minutes = insta_minutes[:7]
study_minutes = study_minutes[:7]

instagram = np.array(insta_minutes)
study = np.array(study_minutes)

print(instagram, study)

total = instagram.sum()
avg = instagram.mean()
maxi = instagram.max()
mini = instagram.min()
days = len(instagram)

print(f"total {total}, average {avg}, maximum {maxi}, minimum {mini}, days {days}")
print(instagram[0], instagram[-1], instagram[2])
print(instagram[:3], instagram[-2:], instagram[1:4])
print(instagram[::2])

stotal = study.sum()
savg = study.mean()
smaxi = study.max()
smini = study.min()
sdays = len(study)

print(f"total {stotal}, average {savg}, maximum {smaxi}, minimum {smini}, days {sdays}")
print(study[0], study[-1], study[2])
print(study[:3], study[-2:], study[1:4])
print(study[::2])

ins_hours=instagram / 60
ins_hours.round(2)
print(ins_hours)

diff=study-instagram
print(diff)

#Part G
"""
greater=[val for val in diff if val>100] #list comprehension to find all values greater than 100
print(greater)                           #pyhton
"""

greater=instagram>100     #numpy array to find all values greater than 100
print(greater)            #numpy

greater=instagram[instagram>100]
"""
count=(instagram>100)
count=count.sum()
"""
count=(instagram>100).sum()

value = instagram[instagram > avg]

#Part H



