import pandas as pd

df = pd.read_csv("graduation_rate.csv")

df.to_csv("data_raw.csv", index=False)

print("Data berhasil dikoleksi")
print(df.head())
