import pandas as pd
import plost
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="3D Printer OS Data Analysis Dashboard", page_icon="🏠", layout="wide", initial_sidebar_state="expanded")
st.title(":orange[Home Page]", text_alignment="center")

# multiple page support>
#st.sidebar.caption("Select a page from the sidebar")

with open("assets/style.css", encoding="utf-8") as stylesheet:
    st.markdown(f"<style>{stylesheet.read()}</style>", unsafe_allow_html=True)


# CSV data load -- to be adjusted on data source, potentially adapted to API?
@st.cache_data
def load_print_data():
    frames = []
    columns = [
        "Printer Name",
        "Printer Type",
        "Filament",
        "Material Cost",
        "Status",
        "Started Date/Time",
    ]

    for year in (2024, 2025, 2026):
        path = "data/" + f"{year}_3dpos_data.csv"
        frame = pd.read_csv(path, usecols=columns)
        frame["Year"] = str(year)
        frame["Started Date/Time"] = pd.to_datetime(
            frame["Started Date/Time"], errors="coerce"
        )
        frame["Status"] = frame["Status"].fillna("UNKNOWN").astype(str)
        frame["Printer Name"] = frame["Printer Name"].fillna("Unknown").astype(str)
        frame["Printer Type"] = frame["Printer Type"].fillna("Unknown").astype(str)
        frame["Filament"] = pd.to_numeric(frame["Filament"], errors="coerce").fillna(0)
        frame["Material Cost"] = pd.to_numeric(
            frame["Material Cost"], errors="coerce"
        ).fillna(0)
        frame["Print Count"] = 1
        frames.append(frame)

    return pd.concat(frames, ignore_index=True)


print_data = load_print_data()
print(print_data.head())
years = sorted(print_data["Year"].unique(), reverse=True)

st.title("3D Printer OS Data Analysis Dashboard")

##################### Sidebar #########################
st.sidebar.header("3D Printer OS Data Analysis Dashboard")
st.markdown("BETA")


st.sidebar.subheader("Data parameters")
selected_years = st.sidebar.multiselect("Select years", years, default=years)
st.markdown("Data sampled from 8/12 - 10/12 for all years")


st.sidebar.subheader("Line chart parameters")
line_options = {
    "Print volume": "Print Count",
    "Filament used (g)": "Filament",
    "Material cost": "Material Cost",
}

line_label = st.sidebar.selectbox("Measure", list(line_options))
plot_height = st.sidebar.slider("Specify plot height", 200, 500, 250)

st.sidebar.subheader("Donut chart parameter")
donut_dimension = st.sidebar.selectbox(
    "Group by", ("Status", "Printer Name")
)

st.sidebar.subheader("Heat map parameter")
heatmap_options = {
    "Print volume": "Print Count",
    "Filament used (g)": "Filament",
    "Material cost": "Material Cost",
}
heatmap_label = st.sidebar.selectbox("Filter by", list(heatmap_options))

st.sidebar.markdown("---")

selected_data = print_data[print_data["Year"].isin(selected_years)].copy()
if selected_data.empty:
    st.info("Select at least one year to display the dashboard.")
    st.stop()

completed_prints = selected_data["Status"].str.upper().eq("DONE").sum()
completion_rate = completed_prints / len(selected_data) * 100

##################### Metrics #########################


st.markdown("### Metrics")
metric_columns = st.columns(4)
metric_columns[0].metric("Print jobs", f"{len(selected_data):,}")
metric_columns[1].metric("Completed prints", f"{completed_prints:,}")
metric_columns[2].metric("Completion rate", f"{completion_rate:.1f}%")
metric_columns[3].metric("Total filament used (g)", f"{selected_data['Filament'].sum():,.0f}")

chart_data = selected_data.dropna(subset=["Started Date/Time"])
if chart_data.empty:
    st.warning("No valid print start dates are available for the selected years.")
    st.stop()

##################### Dashboard #########################


# Line Chart
st.markdown("###  Print statistics by year")
chart_years = [year for year in ("2024", "2025", "2026") if year in selected_years]
line_columns = st.columns(len(chart_years))
for year, column in zip(chart_years, line_columns):
    year_data = chart_data[chart_data["Year"] == year]
    daily_data = (
        year_data.assign(Date=year_data["Started Date/Time"].dt.floor("D"))
        .groupby("Date")[line_options[line_label]]
        .sum()
        .reset_index(name=line_options[line_label])
    )
    with column:
        st.markdown(f"#### {year}")
        st.line_chart(daily_data, x="Date", y=line_options[line_label], height=plot_height)


# Donut chart 
st.markdown("### Prints by Status or Printer Name")
donut_data = (
    selected_data.groupby(donut_dimension, dropna=False)
    .size()
    .reset_index(name="Prints")
)

donut_chart = px.pie(
    donut_data, 
    names=donut_dimension, 
    values="Prints", 
    hole=0.3, 
    title=f"Prints by {donut_dimension}"
    )

st.plotly_chart(donut_chart)   

# Heatmap
st.markdown("### Heatmap")

# latter implementation using plotly, Plost is no longer support or well documented.

# heatmap = px.density_heatmap(
#     selected_data,
#     x="Started Date/Time",
#     y="Started Date/Time",
#     z=heatmap_options[heatmap_label],
#     histfunc="sum", 
#     nbinsx=12,
#     nbinsy=31,
#     labels={"Started Date/Time": "Date", heatmap_options[heatmap_label]: heatmap_label},
# )

# st.plotly_chart(heatmap, use_container_width=True)

plost.time_hist(
    data=chart_data,
    date="Started Date/Time",
    x_unit="month",
    y_unit="day",
    color=heatmap_options[heatmap_label],
    aggregate="sum",
    legend=None,
    height=345,
    use_container_width=True,
)

# DataFrame

st.dataframe(print_data, use_container_width=True)

