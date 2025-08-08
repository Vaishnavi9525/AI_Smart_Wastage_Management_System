
import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import folium_static

st.set_page_config(layout="wide")
st.title("🌍 Municipal Waste Management Dashboard")

# Map view
st.subheader("🗺️ Live Bin Locations Map")
m = folium.Map(location=[17.3850, 78.4867], zoom_start=12)
folium.Marker([17.39, 78.49], tooltip="Bin ID 102", icon=folium.Icon(color='red')).add_to(m)
folium.Marker([17.38, 78.48], tooltip="Bin ID 101", icon=folium.Icon(color='green')).add_to(m)
folium_static(m)

# Waste type chart
st.subheader("📊 Waste Type Distribution")
fig = px.pie(names=["Organic", "Plastic", "Recyclable", "Hazardous"],
             values=[205, 124, 100, 60],
             title="Waste Type Distribution")
st.plotly_chart(fig, use_container_width=True)

# Schedule table
st.subheader("🕒 Pickup Schedule")
schedule_data = {
    "Bin ID": [101, 102],
    "Area": ["Koti", "Secunderabad"],
    "Waste": ["Organic", "Plastic"],
    "Pickup Time": ["10:00 AM", "12:30 PM"],
    "Status": ["Pending", "Completed"]
}
df = pd.DataFrame(schedule_data)
st.dataframe(df)
