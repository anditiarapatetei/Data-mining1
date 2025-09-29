# validation.py
import pandas as pd

df = pd.read_csv("data_integration.csv")

# Hapus duplikat
df = df.drop_duplicates()

# Isi missing values sederhana (median/mean untuk numerik)
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

# Cek nilai outlier (contoh: years_to_graduate harus masuk akal)
if "years_to_graduate" in df.columns:
    df = df[df["years_to_graduate"].between(0, 20)]

# Simpan hasil validasi
df.to_csv("data_validasi.csv", index=False)

print("Validasi selesai")
print(df.head())
