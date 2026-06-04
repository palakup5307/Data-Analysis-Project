import pandas as pd
df=pd.read_csv("StudentsPerformance.xls")
print(df.shape)
print(df.columns)
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nData Types:")
print(df.dtypes)
df["Total"]=(
    df["math score"]+df["reading score"]+df["writing score"]
)
print(df[["math score","reading score","writing score","Total"]].head())

# Average Total Score
print("Average Total Score:")
print(df["Total"].mean())

# Gender-wise Performance
print("\nAverage Score by Gender:")
print(df.groupby("gender")["Total"].mean())

# Test Preparation Impact
print("\nAverage Score by Test Preparation:")
print(df.groupby("test preparation course")["Total"].mean())

# Top 10 Students
print("\nTop 10 Students:")
print(df.sort_values("Total", ascending=False).head(10))


import matplotlib.pyplot as plt

df.groupby("gender")["Total"].mean().plot(kind="bar")

plt.title("Average Total Score by Gender")
plt.ylabel("Average Score")
plt.savefig("gender_analysis.png")
plt.show()