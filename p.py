import pandas as pd

# CSV file load karna
df = pd.read_csv("StudentsPerformance.csv")

# First 5 rows dekhna   
print("First 5 Rows:")
print(df.head())

# Dataset ki basic information
print("\nDataset Info:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:")
print(df.duplicated().sum())

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.hist(df['math score'], bins=10)
plt.title("Distribution of Math Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.show()

gender_scores = df.groupby('gender')[['math score','reading score','writing score']].mean()

gender_scores.plot(kind='bar')
plt.title("Average Scores by Gender")
plt.ylabel("Average Score")
plt.show()

import seaborn as sns

plt.figure(figsize=(6,4))
sns.heatmap(df[['math score','reading score','writing score']].corr(),
            annot=True)

plt.title("Correlation Heatmap")
plt.show()






























