import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Social Media Analytics Dashboard",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("Advertising_Data.csv")

df = load_data()

st.sidebar.header("Filters")

if "Platform" in df.columns:
    platforms = st.sidebar.multiselect(
        "Select Platform",
        df["Platform"].unique(),
        default=df["Platform"].unique()
    )
    df = df[df["Platform"].isin(platforms)]

st.title("📊 Social Media Analytics Dashboard")

c1, c2, c3 = st.columns(3)

if "Clicks" in df.columns:
    c1.metric("Total Clicks", int(df["Clicks"].sum()))

if "Impressions" in df.columns:
    c2.metric("Total Impressions", int(df["Impressions"].sum()))

if "Spend" in df.columns:
    c3.metric("Total Ad Spend", f"₹{df['Spend'].sum():,.0f}")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    if "Platform" in df.columns and "Clicks" in df.columns:
        fig, ax = plt.subplots()
        sns.barplot(x="Platform", y="Clicks", data=df, estimator=sum, ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

with col2:
    if "Spend" in df.columns:
        fig, ax = plt.subplots()
        df["Spend"].plot(kind="pie", autopct="%1.1f%%", ax=ax)
        ax.set_ylabel("")
        st.pyplot(fig)

st.subheader("Data Preview")
st.dataframe(df.head())
