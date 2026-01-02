import pandas as pd
import glob

csv_files = glob.glob("data/*.csv")

dfs = []

for file in csv_files:
    df = pd.read_csv(file)
    df = df[df['product'] == 'Pink Morsels']
    df['Sales'] = df['quantity'] * df['price']
    df = df[['Sales', 'date', 'region']]
    dfs.append(df)

final_df = pd.concat(dfs, ignore_index=True)
final_df.rename(columns={'date': 'Date', 'region': 'Region'}, inplace=True)
final_df.to_csv("formatted_sales.csv", index=False)

print("Formatted CSV created: formatted_sales.csv")
