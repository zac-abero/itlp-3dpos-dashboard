import user_info
import pandas as pd
import API_module as printer_api
from io import StringIO

# helper clean data function? interpreting json -> to df object?

# create python defn to generalize requests

api = printer_api.connect_API()

session = api.user_login(user_info.user_data['username'], user_info.user_data['password'])

result = api.custom_report(session, start="2026-10-27", end="2026-10-27", type="json")

job_info = api.job_info(session, 5946915) # build out job detail api request for 5889667

# print(result.text)

payload = result.json()

# print(job_info.text)

# convert json to df
df = pd.DataFrame(data=payload["message"])

# drop NaN columns
df.dropna(axis=1, how='any', inplace=True)
# print(df.columns.tolist())

# replace numeric column names with actual names
df.columns = df.iloc[0]
# drop string row that now is column names
df.drop(df.index[0], inplace=True)

# print(df.head())

# output to csv
df.to_csv('data.csv')

