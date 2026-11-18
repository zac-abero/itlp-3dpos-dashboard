import streamlit as st
import pandas as pd
import numpy as np
import matplotlib
import plost
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt

st.set_page_config(layout='wide', initial_sidebar_state='expanded')

with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

df = pd.read_csv('2025_3dpos_data.csv')
df.head()

print(df.columns)

# TODO: what do I want to do with this data?
# I want to grab data that proves : 
# - Network connectivity is unrelated to printing success as ethernet deposits data into the USB
# if it failed, the print never starts. Whereas the USB version would fail half-way through,
# creating waste and 

# introduce data by contextualizing importance of printing uptime, meanings of findings (brief) and then 
# go into dashboard mentioned below.

# I also would like to create a dashboard to display some more advanced statistics about 
# routine data.

# TODO: Test disconnecting a printer via ethernet and see if it still deposits data into the USB.

# TODO: connecting errors to trends:
# what day of the week are errors most common?
# which printers throw the most errors, when?
# in the USB model, what is the metric for "lost connection" to completed print
# in ethernet model, what is the metric for "lost connection" to completed print

# TODO: investigate Grafana compatability -

### key: 
# chart : Error Distribution by week in semester + print frequency by week
# chart : Error Distribution by Printer
# chart : Pull Cancel reason/Cancel Details and create a list of cancellation reasons (table) (cancel reason, cancel details, -> filterable table, grafana)
# chart : Print frequency by time (date)
# pie chart of status (2025 vs 2026 same date range side by side.)
# pull api data on jobid w/ error (2025 vs 2026)



# SETUP VARIABLES
# pull date range from data
print_initialized_date_range = pd.to_datetime(df['Started Date/Time'])
date_range = (print_initialized_date_range.min(), print_initialized_date_range.max())
total_prints = print_initialized_date_range.count()

# print(date_range)

# chart 1: Pie Chart of Status
fig1, ax1, = plt.subplots(figsize=(5, 5))

status_counts = df['Status'].value_counts()
plt.title("Print Status Distribution " + date_range[0].strftime('%m-%d-%Y') + " to " + date_range[1].strftime('%m-%d-%Y'))
plt.pie(status_counts.values, labels= status_counts.index  + " (" + status_counts.values.astype(str)+ ")", autopct='%1.1f%%')
#plt.show()

# question.. but what does "LOST CONNECTION" mean?

# chart 2: Distribution of prints throughout semester


#plt.show()

# fig, ax = plt.subplots(figsize=(8, 5))

# print_range = range(total_prints)
# plt.title("Print Frequency by Date " + date_range[0].strftime('%m-%d-%Y') + " to " + date_range[1].strftime('%m-%d-%Y'))
# plt.hist(print_initialized_date_range, bins=total_prints, edgecolor='blue')

st.markdown('Line Chart')
plost.line_chart(
data=df,
x=print_initialized_date_range,
y=total_prints,
legend='bottom',
height=345,
title=("Print Status Distribution " + date_range[0].strftime('%m-%d-%Y') + " to " + date_range[1].strftime('%m-%d-%Y')),
use_container_width=True)

# chart 3: 

st.markdown("## 3D OS Data Analysis Dashboard")

st.pyplot(fig1)