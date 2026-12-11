import requests
import user_info
import pandas as pd


''' 
This module (3Dpos_API.py) is intended to provide direct connections to 

https://intercom.help/3DPrinterOS/en/articles/13516944-3dprinteros-global-api-calls-v2-1#h_3c4033df03

for API requests in python.

Most functions have not been programmed in as a result of necessity.


handle this as a class object and access its outputted dataframe?

oop to pass through session object more than one persistent date range?

for caching purposes

'''
# setup

debug = True

# origin API url
base_url = "https://cloud.3dprinteros.com"

# generic
headers = {"Content-Type": "application/x-www-form-urlencoded"}

# Create a session object to persist cookies and headers, 3DPOS doesn't use an API key so a session instance must be captured
s = requests.Session()

#functions

class connect_API:
    def __init__(self, base_url="https://cloud.3dprinteros.com", headers={"Content-Type": "application/x-www-form-urlencoded"}):
        self.session = None
        self.base_url = base_url
        self.headers = headers
        self.s = requests.Session()

    # Gain Session instance to be passed through to other calls
    def get_session(self, login_response):
        # fetch response data
        response_data = login_response.json() 

        session = response_data['message']['session']

        if(debug):
            print(session)
        return session

    # 3DPOS API Global call implementation functions

    # 1. Login
    def user_login(self, user, pword):
        url = self.base_url + "/apiglobal/login"

        # Data to send in the POST body
        payload = {
            "username": user,
            "password": pword
        }

        response = self.s.post(url, data = payload, headers=self.headers)

        if(debug):
            print(response)
        session = self.get_session(response)

        return session

    # 2. Logout
    def logout(self, session):
        url = self.base_url +  "/apiglobal/loginout"

        # Data to send in the POST body
        payload = {
            "username": self.user_data['username'],
            "password": self.user_data['password']
        }

        response = self.s.post(url, data = payload, headers=self.headers)
        
        if(debug):
            print(response)
        return response

    # 3. Check Session: check if session is valid
    def check_session(self, session):
        url = self.base_url +  "/apiglobal/check_session"

        # Data to send in the POST body
        payload = {
            "session": session,
        }

        response = self.s.post(url, data = payload, headers=self.headers)

        if(debug):
            print(response)
        return response

    # 9. Get detailed job info

    def job_info(self, session, job_id):

        url = self.base_url + "/apiglobal/get_job_info"

        payload = {
        "session": session,
        "job_id": job_id
        }

        response = self.s.post(url, data=payload, headers=self.headers)

        if(debug):
            print(response)
        return response

    # 22. Get the custom report for organizational admins/moderators
    def custom_report(self, session, start="2026-10-12", end="2026-10-12", type="json", all_fields="1"):

        url = self.base_url + "/apiglobal/get_custom_report"

        payload = {
        "session": session,
        "from": start,
        "to": end,
        "type": type,
        "all_fields": all_fields
        }

        response = self.s.post(url, data=payload, headers=self.headers)

        if(debug):
            print(response)
        return response

    # data cleaning function to modify json response to a dataframe object, required for parsing header rows and NaN column headers
    def custom_report_to_df(self, response):

        payload = response.json()
        df = pd.DataFrame(data=payload["message"])

        # drops empty headers
        df.dropna(axis=1, how='any', inplace=True)
        # returns first row as column headers
        df.columns = df.iloc[0]
        # deletes row 1
        df.drop(df.index[0], inplace=True)

        return df

    
# TODO: Generalize this function for all responses