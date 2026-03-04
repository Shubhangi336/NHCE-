import pandas as pd
from sklearn.ensemble import IsolationForest

# load dataset
df = pd.read_csv("transactions.csv")

# convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# extract transaction hour
df["transaction_hour"] = df["timestamp"].dt.hour

# features for anomaly detection
features = df[["amount", "account_age_days", "transaction_hour"]]

# train model
model = IsolationForest(contamination=0.05, random_state=42)

model.fit(features)

# predict anomalies
df["anomaly"] = model.predict(features)

# suspicious transactions
anomalies = df[df["anomaly"] == -1]

print("Suspicious transactions detected:")
print(anomalies.head())

# save suspicious transactions
anomalies.to_csv("flagged_transactions.csv", index=False)

print("Total anomalies detected:", len(anomalies))