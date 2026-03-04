import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()

data = []

locations = ["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad"]
devices = ["mobile", "web", "atm"]
merchants = ["Amazon", "Flipkart", "Swiggy", "Zomato", "Transfer"]

for i in range(1000):

    txn_id = f"T{i}"
    account_id = f"A{random.randint(1,100)}"
    
    amount = np.random.normal(5000, 2000)
    amount = max(100, round(amount))

    location = random.choice(locations)
    device = random.choice(devices)
    merchant = random.choice(merchants)

    timestamp = fake.date_time_this_year()

    account_age = random.randint(30, 1000)

    data.append([
        txn_id,
        account_id,
        amount,
        location,
        device,
        merchant,
        timestamp,
        account_age
    ])

df = pd.DataFrame(data, columns=[
    "transaction_id",
    "account_id",
    "amount",
    "location",
    "device",
    "merchant",
    "timestamp",
    "account_age_days"
])

df.to_csv("transactions.csv", index=False)

print("Dataset generated!")