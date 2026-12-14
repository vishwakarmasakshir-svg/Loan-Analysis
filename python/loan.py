import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "dataset" / "loan_data.csv"
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA)
df = df.drop_duplicates()
df = df.dropna(subset=[
    "Annual_Income",
    "Loan_Amount",
    "Credit_Score",
    "Loan_Status"
])
total = len(df)
approved = (
    df["Loan_Status"] == "Approved"
).sum()
rejected = (
    df["Loan_Status"] == "Rejected"
).sum()
approval_rate = (approved / total) * 100
print("BANKING LOAN ANALYSIS")
print("---------------------")
print("Total Applications:", total)
print("Approved Loans:", approved)
print("Rejected Loans:", rejected)
print("Approval Rate:", round(
    approval_rate, 2
), "%")
print("Average Loan Amount:",
      df["Loan_Amount"].mean())
print("Average Credit Score:",
      df["Credit_Score"].mean())
summary = pd.DataFrame({
    "Metric": [
        "Total Applications",
        "Approved Loans",
        "Rejected Loans",
        "Approval Rate"
    ],
    "Value": [
        total,
        approved,
        rejected,
        round(approval_rate, 2)
    ]
})
summary.to_csv(
    OUTPUT / "loan_summary.csv",
    index=False
)
df["Loan_Status"].value_counts().reindex(
    ["Approved", "Rejected"]
).plot(kind="bar")
plt.title("Loan Approval Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Applications")
plt.tight_layout()
plt.savefig(OUTPUT / "loan_approval.png")
plt.close()
df.boxplot(
    column="Loan_Amount",
    by="Loan_Status"
)
plt.title("Loan Amount Analysis")
plt.suptitle("")
plt.xlabel("Loan Status")
plt.ylabel("Loan Amount")
plt.tight_layout()
plt.savefig(OUTPUT / "loan_amount.png")
plt.close()
df.boxplot(
    column="Credit_Score",
    by="Loan_Status"
)
plt.title("Credit Score Analysis")
plt.suptitle("")
plt.xlabel("Loan Status")
plt.ylabel("Credit Score")
plt.tight_layout()
plt.savefig(OUTPUT / "credit_score.png")
plt.close()
print("Analysis Completed Successfully!")
