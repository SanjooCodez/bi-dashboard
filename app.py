import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Business Intelligence Dashboard",
    layout="wide"
)

df = pd.read_csv("data.csv")
df["Date"] = pd.to_datetime(df["Date"])

st.title("📊 Business Intelligence Dashboard")

# Sidebar Filters
st.sidebar.header("Filters")

date_range = st.sidebar.date_input(
    "Date Range",
    [df["Date"].min(), df["Date"].max()]
)

regions = st.sidebar.multiselect(
    "Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# KPI Calculations
total_revenue = filtered["Revenue"].sum()
active_users = filtered["ActiveUsers"].sum()
churn_pct = filtered["ChurnPct"].mean()
avg_ticket = total_revenue / filtered["Orders"].sum()

# KPI Cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"${total_revenue:,.0f}")
c2.metric("Active Users", f"{active_users:,.0f}")
c3.metric("Churn %", f"{churn_pct:.2f}%")
c4.metric("Avg Ticket Size", f"${avg_ticket:.2f}")

# Charts
left, right = st.columns(2)

with left:
    revenue_trend = (
        filtered.groupby("Date", as_index=False)["Revenue"]
        .sum()
    )

    fig = px.line(
        revenue_trend,
        x="Date",
        y="Revenue",
        title="Revenue Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    category_sales = (
        filtered.groupby("Category", as_index=False)["Revenue"]
        .sum()
    )

    fig = px.bar(
        category_sales,
        x="Category",
        y="Revenue",
        color="Category",
        title="Revenue by Category"
    )
    st.plotly_chart(fig, use_container_width=True)

region_sales = (
    filtered.groupby("Region", as_index=False)["Revenue"]
    .sum()
)

fig = px.pie(
    region_sales,
    values="Revenue",
    names="Region",
    title="Revenue Distribution by Region"
)

st.plotly_chart(fig, use_container_width=True)

fig = px.scatter(
    filtered,
    x="ActiveUsers",
    y="Revenue",
    color="Region",
    size="Orders",
    hover_data=["Category"],
    title="Revenue vs Active Users"
)

st.plotly_chart(fig, use_container_width=True)
