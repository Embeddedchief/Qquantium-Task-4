import pandas as pd
import glob

# Geting all CSVs in data folder here
csv_files = glob.glob("data/*.csv")
dfs = []

for file in csv_files:
    df = pd.read_csv(file)
    
    # for me to filter only Pink Morsel (case insensitive)
    df = df[df['product'].str.strip().str.lower() == 'pink morsel']
    
    # to convert price to numeric (remove $)
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    
    # to calculate Sales
    df['Sales'] = df['quantity'] * df['price']
    
    # to keep only required columns
    df = df[['Sales', 'date', 'region']]
    
    dfs.append(df)

# To combine all CSV files
final_df = pd.concat(dfs, ignore_index=True)

# to sort ort by date
final_df = final_df.sort_values(by='date')

# to rename columns to match assignment
final_df.rename(columns={'date':'Date','region':'Region'}, inplace=True)

# to save final CSV
final_df.to_csv("formatted_sales.csv", index=False)

print("Formatted CSV created: formatted_sales.csv")
