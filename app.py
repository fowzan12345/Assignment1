import streamlit as st
import pandas as pd

df = pd.read_csv("cafe_sales.csv")

st.title("Qahwa Corner Sales Dashboard")

branch = st.selectbox("Choose a branch", sorted(df["branch"].unique()))
branch_df = df[df["branch"] == branch]

st.metric("Total revenue (SAR)", f"{branch_df['total_sar'].sum():,}")

by_product = branch_df.groupby("product")["total_sar"].sum().reset_index()
st.bar_chart(by_product, x="product", y="total_sar")
