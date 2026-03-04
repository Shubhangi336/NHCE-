import pandas as pd

# Load risk scored transactions
df = pd.read_csv("risk_scored_transactions.csv")


def generate_explanation(row):
    reasons = []

    # amount anomaly
    if row["amount_ratio"] > 5:
        reasons.append("Transaction amount significantly higher than user's average")

    # location change
    if row["location_change"] == True:
        reasons.append("Transaction initiated from a new location")

    # device change
    if row["device_change"] == True:
        reasons.append("Transaction made using an unfamiliar device")

    # night transaction
    if row["transaction_hour"] < 6:
        reasons.append("Transaction occurred during unusual hours")

    return "; ".join(reasons)


# Create explanation column
df["explanation"] = df.apply(generate_explanation, axis=1)


def generate_report(row):

    report = f"""
    INVESTIGATION REPORT

    Transaction ID: {row['transaction_id']}
    Account ID: {row['account_id']}

    Transaction Amount: ₹{row['amount']}

    Risk Score: {row['risk_score']} ({row['risk_level']})

    Reasons:
    {row['explanation']}

    Recommended Action:
    {row['recommended_action']}
    """

    return report


# Create investigation report column
df["investigation_report"] = df.apply(generate_report, axis=1)


# Save final output
df.to_csv("final_investigation_results.csv", index=False)

print("Explanation generation completed.")
print("Results saved in final_investigation_results.csv")

print("\nSample Investigation Report:\n")
print(df["investigation_report"].iloc[0])