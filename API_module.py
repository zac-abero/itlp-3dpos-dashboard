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

# 

#functions

class connect_API:
    def __init__(self, base_url="https://cloud.3dprinteros.com", headers={"Content-Type": "application/x-www-form-urlencoded"}):
        self.session = None
        self.base_url = base_url
        self.headers = headers
        self.s = requests.Session()

    # Gain Session instance to be passed through to other calls
    def get_session(login_response):
        # fetch response data
        response_data = login_response.json() 

        session = response_data['message']['session']

        if(debug):
            print(session)
        return session

    # 3DPOS API Global call implementation functions

    # 1. Login
    def user_login(user, pword):
        url = base_url + "/apiglobal/login"

        # Data to send in the POST body
        payload = {
            "username": user_info.user_data['username'],
            "password": user_info.user_data['password']
        }

        response = s.post(url, data = payload, headers=headers)
    
        if(debug):
            print(response)
        session = get_session(response)

        return session

    # 2. Logout
    def logout(session):
        url = base_url +  "/apiglobal/loginout"

        # Data to send in the POST body
        payload = {
            "username": user_info.user_data['username'],
            "password": user_info.user_data['password']
        }

        response = s.post(url, data = payload, headers=headers)
        
        if(debug):
            print(response)
        return response

    # 3. Check Session: check if session is valid
    def check_session(session):
        url = base_url +  "/apiglobal/check_session"

        # Data to send in the POST body
        payload = {
            "session": session,
        }

        response = s.post(url, data = payload, headers=headers)

        if(debug):
            print(response)
        return response

    # 9. Get detailed job info

    def job_info(session, job_id):

        url = base_url + "/apiglobal/get_job_info"

        payload = {
        "session": session,
        "job_id": job_id
        }

        response = s.post(url, data=payload, headers=headers)

        if(debug):
            print(response)
        return response

    # 22. Get the custom report for organizational admins/moderators
    def custom_report(session, start="2026-10-12", end="2026-10-12", type="json", all_fields="1"):

        url = base_url + "/apiglobal/get_custom_report"

        payload = {
        "session": session,
        "from": start,
        "to": end,
        "type": type,
        "all_fields": all_fields
        }

        response = s.post(url, data=payload, headers=headers)

        if(debug):
            print(response)
        return response

