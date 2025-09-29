import pandas as pd

df = pd.read_csv("data_integration.csv")

desc = df.describe()
desc.to_csv("data_numeric_descriptive.csv")

corr = df.corr(numeric_only=True)
corr.to_csv("data_numeric_correlation.csv")

missing_report = df.isnull().sum().reset_index()
missing_report.columns = ["column", "missing_count"]
missing_report.to_csv("data_missing_report.csv", index=False)

print("Analisis selesai")
print(desc)
