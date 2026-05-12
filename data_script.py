import pandas as pd
import numpy as np

num_bins = 200
num_days = 7
dates = pd.date_range("2026-05-01", periods=num_days, freq="D")

np.random.seed(42)
data = []
for bin_idx in range (1, num_bins+1):
    base = np.random.randint(5, 20)
    trend = np.random.choice([0, 1, 2, 3])
    values = [base + trend*1 + np.random.randint(-2, 3) for i in range(num_days)]
    data.append(values)

df = pd.DataFrame(
    data,
    index=[f"Bin {i}" for i in range(1, num_bins+1)],
    columns=dates
)

df.to_excel("Merged_Data_Simulated.xlsx", sheet_name="Merged Data")

