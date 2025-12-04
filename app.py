import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from extract import clean_and_categorize

st.set_page_config(page_title="PhonePe Expense Analyzer", layout="wide")

st.title("📱 PhonePe Personal Finance Analyzer")

uploaded_file = st.file_uploader("Upload PhonePe Statement PDF", type=["pdf"])

if uploaded_file is not None:
    df = clean_and_categorize(uploaded_file)

    st.success("PDF Extracted Successfully!")

    st.subheader("📄 Extracted Transactions")
    st.dataframe(df, use_container_width=True)

    # ---------- SUMMARY METRICS ---------- #
    total_spent = df[df["Type"] == "DEBIT"]["Amount"].sum()
    total_received = df[df["Type"] == "CREDIT"]["Amount"].sum()

    col1, col2 = st.columns(2)
    col1.metric("💸 Total Spent", f"₹{total_spent:,}")
    col2.metric("💰 Total Received", f"₹{total_received:,}")

    # ---------- CATEGORY WISE SPENDING ---------- #
    st.subheader("📊 Category-wise Spending")

    spend_df = df[df["Type"] == "DEBIT"].groupby("Category")["Amount"].sum()
    st.bar_chart(spend_df)

    # ---------- TOP MERCHANTS ---------- #
    st.subheader("🏪 Top Spending Merchants")

    merchant_df = df[df["Type"] == "DEBIT"].groupby("Merchant")["Amount"].sum().sort_values(ascending=False)
    st.dataframe(merchant_df.head(10))

    # ---------- DAILY SPENDING GRAPH ---------- #
    st.subheader("📅 Daily Spending Trend")

    daily = df[df["Type"] == "DEBIT"].groupby("Date")["Amount"].sum()
    st.line_chart(daily)

    # ---------- EXPORT ---------- #
    st.subheader("⬇ Download Processed Data")
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", csv, "phonepe_processed.csv", "text/csv")

else:
    st.info("Please upload a PhonePe PDF to begin analysis.")
