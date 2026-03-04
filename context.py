import pandas as pd

# -------------------------------
# Load datasets
# -------------------------------

transactions = pd.read_csv("transactions.csv")
flagged = pd.read_csv("flagged_transactions.csv")

# -------------------------------
# Calculate user's average transaction amount
# -------------------------------

avg_spending = transactions.groupby("account_id")["amount"].mean()

# map average spending to flagged transactions
flagged["user_avg_amount"] = flagged["account_id"].map(avg_spending)

# -------------------------------
# Calculate amount deviation
# -------------------------------

flagged["amount_ratio"] = flagged["amount"] / flagged["user_avg_amount"]

# -------------------------------
# Detect usual location of user
# -------------------------------

usual_location = transactions.groupby("account_id")["location"].agg(lambda x: x.mode()[0])

flagged["usual_location"] = flagged["account_id"].map(usual_location)

# check if location changed
flagged["location_change"] = flagged["location"] != flagged["usual_location"]

# -------------------------------
# Detect usual device
# -------------------------------

usual_device = transactions.groupby("account_id")["device"].agg(lambda x: x.mode()[0])

flagged["usual_device"] = flagged["account_id"].map(usual_device)

flagged["device_change"] = flagged["device"] != flagged["usual_device"]

# -------------------------------
# Save investigation results
# -------------------------------

flagged.to_csv("investigation_results.csv", index=False)

print("Context investigation completed.")
print("Results saved in investigation_results.csv")

print("\nSample investigation output:")
print(flagged.head())