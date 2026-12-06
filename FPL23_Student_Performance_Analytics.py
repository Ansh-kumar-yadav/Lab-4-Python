
import pandas as pd

n = int(input())

data = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    data.append([
        name,
        int(m1),
        int(m2),
        int(m3),
        float(attendance)
    ])

df = pd.DataFrame(
    data,
    columns=["Name", "Subject1", "Subject2", "Subject3", "Attendance"]
)

# Calculate each student's average
df["Average"] = df[["Subject1", "Subject2", "Subject3"]].mean(axis=1)

# Check Pass or Fail
df["Result"] = (
    (df[["Subject1", "Subject2", "Subject3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Display student averages
print("Student Averages:")
for _, row in df.iterrows():
    print(f"{row['Name']}: {row['Average']:.2f}")

# Class average
print(f"Class Average: {df['Average'].mean():.2f}")

# Topper (idxmax selects the first student in a tie)
topper_index = df["Average"].idxmax()
print("Topper:", df.loc[topper_index, "Name"])
print(f"Highest Average: {df.loc[topper_index, 'Average']:.2f}")

# Number of students who pass
print("Students Passed:", (df["Result"] == "Pass").sum())

# Students who fail, in input order
failed = df.loc[df["Result"] == "Fail", "Name"].tolist()

print("Failed Students:", ", ".join(failed) if failed else "None")

# Save report
df.to_csv("student_report.csv", index=False)
