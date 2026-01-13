import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
st.title("🚲 Washington D.C. Bike Rental Analysis")
st.markdown("Interactive dashboard to analyze bike demand patterns")
@st.cache_data
def load_data():
    df = pd.read_csv("train.csv")
    df['datetime'] = pd.to_datetime(df['datetime'])
    df['year'] = df['datetime'].dt.year
    df['month'] = df['datetime'].dt.month
    df['hour'] = df['datetime'].dt.hour
    df['weekday'] = df['datetime'].dt.day_name()
    return df

df = load_data()
year_selected = st.selectbox(
    "Select Year",
    options=df['year'].unique()
)

df_year = df[df['year'] == year_selected]
working_selected = st.radio(
    "Working Day?",
    options=[0, 1],
    format_func=lambda x: "Non-Working Day" if x == 0 else "Working Day"
)

df_work = df_year[df_year['workingday'] == working_selected]
month_selected = st.slider(
    "Select Month",
    min_value=1,
    max_value=12,
    value=6
)

df_month = df_work[df_work['month'] == month_selected]
st.subheader("Hourly Bike Demand")

fig, ax = plt.subplots()
sns.lineplot(x='hour', y='count', data=df_month, ax=ax)
st.pyplot(fig)
st.subheader("Bike Rentals by Day of Week")

fig, ax = plt.subplots()
sns.barplot(x='weekday', y='count', data=df_year, ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)
st.subheader("Weather vs Bike Rentals")

fig, ax = plt.subplots()
sns.barplot(x='weather', y='count', data=df_year, ax=ax, ci=95)
st.pyplot(fig)
st.subheader("Monthly Average Rentals")

fig, ax = plt.subplots()
sns.lineplot(x='month', y='count', data=df_year, ax=ax)
st.pyplot(fig)
st.subheader("Correlation Heatmap")

num_cols = ['temp','humidity','windspeed','casual','registered','count']
fig, ax = plt.subplots()
sns.heatmap(df_year[num_cols].corr(), annot=True, cmap='coolwarm', ax=ax)
st.pyplot(fig)
st.markdown("""
### 🔍 Key Insights
- Bike rentals peak during **morning and evening commute hours**
- **Working days** show higher demand
- **Clear weather** significantly increases rentals
- Registered users drive overall demand
""")
