import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.title("Coca-Cola Stock Project Dashboard")

# 1. Data Download karne ka asaan tareeka
try:
    df = yf.download('KO', start='2023-01-01')
    
    # PDF ke columns ko handle karna
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    
    df = df.reset_index()

    # 2. Statistics Dikhana
    latest_price = df['Close'].iloc[-1]
    st.metric(label="Current Coca-Cola Price", value=f"${latest_price:.2f}")

    # 3. Graph Banana
    st.subheader("Price Trend")
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Close'], color='red')
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.success("Dashboard successfully load ho gaya!")

except Exception as e:
    st.error(f"Data load nahi ho paya: {e}")