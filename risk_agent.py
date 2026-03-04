import pandas as pd

# load investigation results
df = pd.read_csv("investigation_results.csv")

# initialize risk score
df["risk_score"] = 0

# rule 1: high amount deviation
df.loc[df["amount_ratio"] > 5, "risk_score"] += 40

# rule 2: location change
df.loc[df["location_change"] == True, "risk_score"] += 25

# rule 3: device change
df.loc[df["device_change"] == True, "risk_score"] += 20

# rule 4: night transactions
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["transaction_hour"] = df["timestamp"].dt.hour

df.loc[(df["transaction_hour"] < 6), "risk_score"] += 15

# determine risk level
def risk_level(score):
    if score >= 70:
        return "HIGH"
    elif score >= 40:
        return "MEDIUM"
    else:
        return "LOW"

df["risk_level"] = df["risk_score"].apply(risk_level)

# recommended action
def recommend_action(level):
    if level == "HIGH":
        return "Freeze Account"
    elif level == "MEDIUM":
        return "Escalate Investigation"
    else:
        return "Monitor"

df["recommended_action"] = df["risk_level"].apply(recommend_action)

# save results
df.to_csv("risk_scored_transactions.csv", index=False)

print("Risk scoring completed")
print(df.head())