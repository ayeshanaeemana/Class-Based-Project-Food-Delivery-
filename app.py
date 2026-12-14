import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Data Analysis Dashboard")
st.write("Welcome to your Streamlit App!")

# Try to load the available CSV file
try:
    df = pd.read_csv("food delivery.csv")
    st.subheader("Dataset Preview")
    st.dataframe(df.head())
    
    st.subheader("Dataset Summary")
    st.write(df.describe())
except Exception as e:
    st.info("Please ensure 'BEyMNP.csv' is available in the working directory.")
