import pandas as pd

df = pd.read_csv("data_raw.csv")

df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

df.to_csv("data_integration.csv", index=False)

print("Data berhasil diintegrasi")
print(df.head())
