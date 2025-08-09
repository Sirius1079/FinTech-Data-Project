"""
Freshman-Friendly NU Spending Dashboard
Simple Streamlit app for incoming freshmen to learn basic FinTech analytics.

Features:
- Generate mock NEU Boston transactions
- Categorize spending
- Show spending by category (pie chart)
- Show monthly spending trend (line chart)
- User can adjust mock data size

How to run:
1. pip install streamlit pandas numpy matplotlib plotly
2. streamlit run freshman_fintech_dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ----------------------- Data Generator -----------------------
def generate_mock_transactions(n=120, start_date='2025-01-01'):
    np.random.seed(42)
    dates = pd.date_range(start=start_date, periods=60, freq="D")
    merchants = ["NEU Dining Hall", "Starbucks", "Eataly Boston", "MBTA", "Trident Cafe", "Grocery Store"]
    categories_map = {
        "NEU Dining Hall": "Dining - On Campus",
        "Starbucks": "Coffee",
        "Eataly Boston": "Dining - Off Campus",
        "MBTA": "Transit",
        "Trident Cafe": "Dining - Off Campus",
        "Grocery Store": "Groceries"
    }
    data = {
        "date": np.random.choice(dates, n),
        "merchant": np.random.choice(merchants, n, p=[0.25,0.2,0.15,0.15,0.15,0.1]),
        "amount": np.round(np.random.uniform(3, 20, n), 2)
    }
    df = pd.DataFrame(data)
    df["category"] = df["merchant"].map(categories_map)
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df

# ----------------------- Streamlit UI -----------------------
st.set_page_config(page_title="NU Freshman FinTech Dashboard", layout="wide")
st.title("📊 NU Boston Freshman Spending Dashboard")

# Slider for number of transactions
n_transactions = st.sidebar.slider("Number of mock transactions", min_value=50, max_value=500, value=120, step=10)

# Generate data
df = generate_mock_transactions(n=n_transactions)

# Display recent transactions
st.subheader("Recent Transactions")
st.dataframe(df.sort_values("date", ascending=False).head(20))

# ----------------------- Charts -----------------------
# Spending by category
category_summary = df.groupby("category")["amount"].sum().reset_index()
fig_pie = px.pie(category_summary, names="category", values="amount", title="Spending by Category")
st.plotly_chart(fig_pie, use_container_width=True)

# Monthly trend
monthly_trend = df.groupby("month")["amount"].sum().reset_index()
fig_line = px.line(monthly_trend, x="month", y="amount", markers=True, title="Monthly Spending Trend")
st.plotly_chart(fig_line, use_container_width=True)

# ----------------------- Summary Stats -----------------------
st.subheader("Summary")
st.write(f"Total Spend: ${df['amount'].sum():,.2f}")
st.write(f"Average Transaction: ${df['amount'].mean():.2f}")

st.markdown("---")
st.caption("Made for Northeastern University incoming freshmen to explore FinTech analytics.")
