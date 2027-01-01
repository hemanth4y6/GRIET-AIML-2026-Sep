import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts without needing a window
import matplotlib.pyplot as plt

ATTENDANCE_CUTOFF = 75
PASS_MARK = 40

df = pd.read_csv("student_records.csv")

assert df.shape == (40, 9), f"Unexpected table size: {df.shape}"
assert df["RollNo"].is_unique, "Duplicate student identifiers"

print("M01 shape:", df.shape)
print("M01 columns:", list(df.columns))

#C1

eligible=df[
    (df["Attendance"]<ATTENDANCE_CUTOFF)&
    (df["Marks"]>=60)&(df["Backlogs"]==0)
    ]

eligible=eligible.sort_values("Marks",ascending=False)
print(eligible.to_string(index=False))

#c2

df["Status"] = np.select(
    [df["Marks"] >= 75, df["Marks"] >= 40],
    ["Distinction", "Pass"],
    default="Fail"
)

#c3




 