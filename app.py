import streamlit as st
import pandas as pd

df = pd.read_csv("risk_scored_transactions.csv")

st.title("AI Financial Crime Investigation System")

st.write("Suspicious transactions detected by the system")

st.dataframe(df)

st.subheader("Transaction Investigation")

transaction_id = st.selectbox("Select Transaction", df["transaction_id"].unique())

transaction = df[df["transaction_id"] == transaction_id].iloc[0]

st.write("### Transaction Details")

st.write("Amount:", transaction["amount"])
st.write("User Average Amount:", transaction["user_avg_amount"])
st.write("Amount Ratio:", round(transaction["amount_ratio"], 2))

st.write("Location Change:", transaction["location_change"])
st.write("Device Change:", transaction["device_change"])

st.write("### Risk Assessment")

st.write("Risk Score:", transaction["risk_score"])
st.write("Risk Level:", transaction["risk_level"])

st.write("### Recommended Action")

st.success(transaction["recommended_action"])