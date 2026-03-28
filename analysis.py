import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = "data/marketing_data.csv"
DB_PATH = "project.db"
OUTPUT_DIR = "docs/charts"

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(CSV_PATH)

print("Dataset loaded successfully.")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head())

# Clean data types
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")

# Rename timestamp column before saving to SQLite
df_sql = df.rename(columns={"timestamp": "event_timestamp"})

# Write to SQLite
conn = sqlite3.connect(DB_PATH)
df_sql.to_sql("marketing_data", conn, if_exists="replace", index=False)
print("\nTable 'marketing_data' written to project.db")

summary_path = "docs/data_summary.txt"
with open(summary_path, "w") as f:
    f.write("MARKETING DATA SUMMARY\n")
    f.write("=" * 50 + "\n\n")
    f.write(f"Rows: {df.shape[0]}\n")
    f.write(f"Columns: {df.shape[1]}\n\n")
    f.write("Column Names:\n")
    for col in df.columns:
        f.write(f"- {col}\n")
    f.write("\nMissing Values:\n")
    f.write(df.isnull().sum().to_string())
    f.write("\n\nStatus Counts:\n")
    f.write(df["status"].value_counts(dropna=False).to_string())
    f.write("\n\nCampaign Counts:\n")
    f.write(df["campaign"].value_counts(dropna=False).to_string())
    f.write("\n\nPurchase Amount Summary:\n")
    f.write(df["purchase_amount"].describe().to_string())

print(f"Summary saved to {summary_path}")

def save_plot(filename):
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename))
    plt.close()

plt.figure(figsize=(8, 5))
df["campaign"].value_counts().plot(kind="bar")
plt.title("Users by Campaign")
plt.xlabel("Campaign")
plt.ylabel("Number of Users")
save_plot("users_by_campaign.png")

plt.figure(figsize=(8, 5))
df["status"].value_counts().plot(kind="bar")
plt.title("User Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")
save_plot("status_distribution.png")

plt.figure(figsize=(8, 5))
df["purchase_amount"].dropna().plot(kind="hist", bins=20)
plt.title("Purchase Amount Distribution")
plt.xlabel("Purchase Amount")
plt.ylabel("Frequency")
save_plot("purchase_amount_distribution.png")

avg_purchase_by_campaign = (
    df.groupby("campaign")["purchase_amount"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
avg_purchase_by_campaign.plot(kind="bar")
plt.title("Average Purchase Amount by Campaign")
plt.xlabel("Campaign")
plt.ylabel("Average Purchase Amount")
save_plot("avg_purchase_by_campaign.png")

total_purchase_by_campaign = (
    df.groupby("campaign")["purchase_amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
total_purchase_by_campaign.plot(kind="bar")
plt.title("Total Purchase Amount by Campaign")
plt.xlabel("Campaign")
plt.ylabel("Total Purchase Amount")
save_plot("total_purchase_by_campaign.png")

signup_trend = (
    df.dropna(subset=["signup_date"])
    .groupby(df["signup_date"].dt.date)
    .size()
)

plt.figure(figsize=(10, 5))
signup_trend.plot(kind="line")
plt.title("Signups Over Time")
plt.xlabel("Signup Date")
plt.ylabel("Number of Signups")
save_plot("signups_over_time.png")

purchase_trend = (
    df.dropna(subset=["timestamp"])
    .groupby(df["timestamp"].dt.date)["purchase_amount"]
    .sum()
)

plt.figure(figsize=(10, 5))
purchase_trend.plot(kind="line")
plt.title("Purchase Revenue Over Time")
plt.xlabel("Date")
plt.ylabel("Total Purchase Amount")
save_plot("purchase_revenue_over_time.png")

analysis_md_path = "docs/analysis.md"
with open(analysis_md_path, "w") as f:
    f.write("# Marketing Data Analysis\n\n")
    f.write("## Overview\n")
    f.write(f"This project analyzes a marketing dataset with **{df.shape[0]} rows** and **{df.shape[1]} columns**.\n\n")
    f.write("## Columns Used\n")
    for col in df.columns:
        f.write(f"- {col}\n")
    f.write("\n## Key Findings\n")
    f.write("- Campaign performance was compared using user counts, average purchase amount, and total revenue.\n")
    f.write("- User status was analyzed to understand the distribution of outcomes in the dataset.\n")
    f.write("- Signup and purchase trends were visualized over time.\n\n")
    f.write("## Charts\n\n")
    f.write("### Users by Campaign\n")
    f.write("![Users by Campaign](charts/users_by_campaign.png)\n\n")
    f.write("### Status Distribution\n")
    f.write("![Status Distribution](charts/status_distribution.png)\n\n")
    f.write("### Purchase Amount Distribution\n")
    f.write("![Purchase Amount Distribution](charts/purchase_amount_distribution.png)\n\n")
    f.write("### Average Purchase Amount by Campaign\n")
    f.write("![Average Purchase Amount by Campaign](charts/avg_purchase_by_campaign.png)\n\n")
    f.write("### Total Purchase Amount by Campaign\n")
    f.write("![Total Purchase Amount by Campaign](charts/total_purchase_by_campaign.png)\n\n")
    f.write("### Signups Over Time\n")
    f.write("![Signups Over Time](charts/signups_over_time.png)\n\n")
    f.write("### Purchase Revenue Over Time\n")
    f.write("![Purchase Revenue Over Time](charts/purchase_revenue_over_time.png)\n\n")

print(f"Updated {analysis_md_path}")
print(f"Charts saved in: {OUTPUT_DIR}")

conn.close()
print("Done.")