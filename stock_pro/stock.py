import pandas as pd
import requests
pd.set_option('display.max_columns', None)

api_url = "https://api.github.com/repos/squareshift/stock_analysis/contents/"
response = requests.get(api_url)
a = response.json()

csv_file_url = [file ['download_url']for file in a if file['name'].endswith('.csv')]

metadata_file = csv_file_url.pop()
metadata_df = pd.read_csv(metadata_file)

dataframes = []
file_names = []
for url in csv_file_url:
    file_name = url.split('/')[-1].replace(".csv", "")
    df = pd.read_csv(url)
    df["Symbol"] = file_name
    dataframes.append(df)
    file_names.append(file_name)
combined_df = pd.concat(dataframes, ignore_index= True)
joined_df = pd.merge(combined_df, metadata_df, on = 'Symbol', how = 'left')

result = joined_df.groupby('Sector').agg({
    'open': 'mean',
    'close': 'mean',
    'low': 'min',
    'high': 'max',
    'volume': 'mean'
}).reset_index()

joined_df['timestamp'] = pd.to_datetime(joined_df['timestamp'])
filtered_df = joined_df[(joined_df['timestamp'] >= '2021-01-01') & (joined_df['timestamp'] <= '2021-05-25')]

result_time = filtered_df.groupby('Sector').agg({
    'open': 'mean',
    'close': 'mean',
    'low': 'min',
    'high': 'max',
    'volume': 'mean'
}).reset_index()

list_df = ["TECHNOLOGY", "FINANCE"]
result_time = result_time[result_time["Sector"].isin(list_df)].reset_index(drop = True)

path = r'C:\Users\vijay\OneDrive\Desktop\Work Docs\AWS_docs\Dataset\stock_api'

result_time.to_csv(path, header = True)

print('Data has written successfully')