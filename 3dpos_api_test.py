import user_info
import pandas as pd
import API_module as printer_api
from io import StringIO

# helper clean data function? interpreting json -> to df object?

# create python defn to generalize requests

api = printer_api.connect_API()

session = api.user_login(user_info.user_data['username'], user_info.user_data['password'])

result = api.custom_report(session, start="2026-10-27", end="2026-10-27", type="json")

#job_info = api.job_info(session, 5946915) # build out job detail api request for 5889667

df = api.respond_to_dataframe(result)

print(df.head())

# output to csv
df.to_csv('data.csv')

