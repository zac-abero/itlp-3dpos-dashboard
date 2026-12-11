import user_info
import pandas as pd
import API_module as printer_api
from io import StringIO

# Example usage of Methods from API_Module

# Conenct to APi
api = printer_api.connect_API()

# instantiate session object to pass to different methods
session = api.user_login(user_info.user_data['username'], user_info.user_data['password'])


# api.custom_report() 
result = api.custom_report(session, start="2026-10-27", end="2026-10-27", type="json")

# needs to use custom data cleaning function custom_report_to_df to filter out NaN 
df = api.custom_report_to_df(result)


# api.job_info()
job_info = api.job_info(session, 5946915) # inspecting individual job num
print(job_info.json())

# normal pandas dataframe and export
job_df = pd.DataFrame(job_info.json())
job_df.to_csv('data.csv')
