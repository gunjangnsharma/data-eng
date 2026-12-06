import pandas as pd
in_path=r"C:\Users\gunjansharma\OneDrive - Deloitte (O365D)\Desktop\data-eng-project\data\bank_statement_oct_2026.csv"
df=pd.read_csv(in_path)
df.strip()
print(df.head())