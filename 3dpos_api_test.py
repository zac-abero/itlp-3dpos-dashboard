import user_info
import pandas as pd
import API_module as printers
from io import StringIO


# create python defn to generalize requests

session = printers.user_login(user_info.user_data['username'], user_info.user_data['password'])

result = printers.custom_report(session, start="2026-10-27", end="2026-10-27", type="json")

job_info = printers.job_info(session, 5946915) # build out job detail api request for 5889667

#print(result.text)

# payload = result.json()

print(job_info.text)

# df = pd.DataFrame(data=payload["message"])

# #df.drop(axis = 0, index = 0, inplace = True)


# df.to_csv('data.csv')