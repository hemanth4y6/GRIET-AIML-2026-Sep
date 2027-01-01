import csv
App="Instagram"
Instagram_Minutes = [95,120,80,140,60,170,110]

sum(Instagram_Minutes)
avg = sum(Instagram_Minutes) / len(Instagram_Minutes)

print(avg)
maximum = Instagram_Minutes[0]
for n in Instagram_Minutes:
    if n > maximum:
        maximum = n

print(maximum)

minutes = []
with open("Instagram_data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        minutes.append(int(row["Minutes"]))
minutes = minutes[0:7]

s=input()
print(s[1::2]+s[0::2])

highest = max(minutes)

lowest = min(minutes)

temp = 0
for value in minutes:
    if value > avg:
        temp += 1

print(f"Average: {avg}, Highest: {highest}, Lowest: {lowest}, Total: {minutes}, Above Average: {temp}")


