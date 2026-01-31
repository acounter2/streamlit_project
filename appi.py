import pandas as pd
import streamlit as st

st.title("Student Performance Analysis")

df = pd.read_csv("students.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Summary")
st.write(df.describe())

if st.button("Show Dataset"):
    st.dataframe(df)

min_level = st.slider("Select Minimum Level", 0, 100, 50)
filtered_df = df[df["level"] >= min_level]
st.dataframe(filtered_df)

uploaded_file = st.file_uploader("Upload CSV file")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)

st.bar_chart(df["gender"].value_counts())

#Line Chart
st.line_chart(df["department"])

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.hist(df["level"])
st.pyplot(fig)

st.sidebar.title("Navigation")
option = st.sidebar.selectbox(
    "Choose View",
    ["Dataset", "Summary", "Visualizations"]
)

if option == "Dataset":
    st.dataframe(df)

elif option == "Summary":
    st.write(df.describe())

elif option == "Visualizations":
    st.bar_chart(df["department"].value_counts())