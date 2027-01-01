import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Read the dataset

df = pd.read_csv('placement_readiness.csv')

python = df['Python_Score']
sql = df['SQL_Score']
aptitude = df['Aptitude_Score']
communication = df['Communication_Score']
projects = df['Projects_Completed']
mocks = df['Mock_Interviews_Attended']

# Part 1
python_avg = python.mean()
high_aptitude = aptitude.max()
low_aptitude = aptitude.min()
commu_70 = communication[communication > 70].count()

best_skill = np.maximum.reduce(
    [python, sql, aptitude, communication]
)
worst_skill = np.minimum.reduce(
    [python, sql, aptitude, communication]
)
gap = best_skill - worst_skill
print('Skill gap between highest and lowest score per student:')
print(gap)

# Part 2
print('\nFirst 5 rows of the dataset:')
print(df.head())
print('\nDataset shape:')
print(df.shape)
print('\nDataset summary:')
print(df.describe())
print('\nColumns:')
print(df.columns)

python_75 = df[df['Python_Score'] > 75]
aptitude_sorted = df.sort_values(by='Aptitude_Score', ascending=False)

print('\nTop 10 students by Python score:')
print(df.sort_values('Python_Score', ascending=False).head(10))

print('\nStudents with Python score > 75 and Communication score < 60:')
print(df[(df['Python_Score'] > 75) & (df['Communication_Score'] < 60)])

# Part 3

total_score = (
    df['Python_Score'] + df['SQL_Score'] +
    df['Aptitude_Score'] + df['Communication_Score']
)
average_score = total_score.mean()
weakest_score = df[
    ['Python_Score', 'SQL_Score', 'Aptitude_Score', 'Communication_Score']
].min(axis=1)

df['Readiness_Score'] = (
    total_score +
    df['Projects_Completed'] * 2 +
    df['Mock_Interviews_Attended']
)

print('\nAverage total score:')
print(average_score)
print('\nWeakest score per student:')
print(weakest_score.head())

# Part 4

df['Readiness_Band'] = pd.cut(
    df['Readiness_Score'],
    bins=[0, 150, 250, 350, 500],
    labels=['Low', 'Moderate', 'Good', 'Excellent'],
    right=False
)
print('\nReadiness bands:')
print(df[['Student_ID', 'Readiness_Score', 'Readiness_Band']].head())

# Part 5
charts_dir = 'hcharts'
os.makedirs(charts_dir, exist_ok=True)

# Chart 1 - Average score by skill
skills = ['Python', 'SQL', 'Aptitude', 'Communication']
average_scores = [
    df['Python_Score'].mean(),
    df['SQL_Score'].mean(),
    df['Aptitude_Score'].mean(),
    df['Communication_Score'].mean()
]

plt.figure(figsize=(10, 6))
plt.bar(skills, average_scores, color='skyblue')
plt.title('Average Score by Skill')
plt.xlabel('Skills')
plt.ylabel('Average Score')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'Average_Score_by_Skill.png'))
plt.close()

print('\nChart saved successfully to:', os.path.join(charts_dir, 'Average_Score_by_Skill.png'))
