import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("data/food_delivery.csv")

st.set_page_config(page_title="Food Delivery Dashboard By Nafiah", layout="wide")

st.title("🍽️ Food Delivery Data Analysis Dashboard")

# Sidebar filters
st.sidebar.header("Filter Options")
areas = st.sidebar.selectbox("Select Customer Areas", df["Customer_Area"].unique())
dishes = st.sidebar.multiselect("Select Dishes", df["Dish_Name"].unique())

filtered_df = df.copy()
if areas:
    filtered_df = df[df["Customer_Area"]==area]
if dishes:
    filtered_df = filtered_df[filtered_df["Dish_Name"].isin(dishes)]

# KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Orders", len(filtered_df))
col2.metric("Avg Delivery Time (mins)", round(filtered_df["Delivery_Time(mins)"].mean(), 1))
col3.metric("Avg Rating", round(filtered_df["Rating"].mean(), 2))
col4.metric("Revenue (₹)", f"{filtered_df['Price'].sum():,}")

# Charts
st.subheader("📊 Average Delivery Time by Area")
fig1 = px.bar(filtered_df.groupby("Customer_Area")["Delivery_Time(mins)"].mean().reset_index(),
              x="Customer_Area", y="Delivery_Time(mins)", color="Customer_Area")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("🍕 Best Selling Dishes")
dish_counts= filtered_df["Dish_Name"].value_counts().reset_index()
dish_counts.columns = ["Dish_Name","Count"]
fig2 = px.bar(dish_counts,x=["Dish_Name"], y="Count", title="Best Selling Dishes") 
st.plotly_chart(fig2)

st.subheader("⭐ Ratings by Dish")
fig3 = px.box(filtered_df, x="Dish_Name", y="Rating", color="Dish_Name")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📉 Correlation: Delivery Time vs Rating")
fig4 = px.scatter(filtered_df, x="Delivery_Time(mins)", y="Rating", color="Customer_Area")
st.plotly_chart(fig4, use_container_width=True)

# Download option
st.download_button("Download Filtered Data", data=filtered_df.to_csv(index=False), file_name="filtered_data.csv", mime="text/csv")