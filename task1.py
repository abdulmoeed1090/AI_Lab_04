import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("Exploratory Data Analysis (EDA) Interface")

# ---------------- Sidebar ----------------
st.sidebar.title("Controls")

# -------------------part 1--------------------
uploaded_file = st.sidebar.file_uploader("Upload your Excel sheet", type=["xlsx"])
st.subheader("1. Dataset Ingestion & Metadata Inspection")

if uploaded_file is not None:
        df = pd.read_excel(uploaded_file)
        st.write("File uploaded successfully!")
        st.subheader("Dataset Overview")

        # dimensinal properties
        rows, cols = df.shape
        st.write("Number of Rows:", rows)
        st.write("Number of Columns:", cols)
        
        # column datatypes
        st.subheader("Column Data Types")
        st.write(df.dtypes)
        
        # missing values
        st.subheader("Missing Values per Column")
        st.write(df.isnull().sum())

        # statistical summary
        st.subheader("Statistical Summary ")
        st.write(df.describe())

        # ---------------part 2--------------
        st.subheader("2. Attribute Selection & Classification")
       
        column = st.sidebar.selectbox("select a column ", df.columns)
        if df[column].dtype == "object":
           st.write(f"**{column}** is Categorical")          
        else:
           st.write(f"**{column}** is Numerical")
           
        # ---------------part 3-------------
        st.subheader("3. Visualization Module")
        fig, ax = plt.subplots()

        if df[column].dtype == "object":
            st.write(f"Bar chart of selected column: {column}")
            counts = df[column].value_counts()
            ax.bar(counts.index, counts.values)
            ax.set_xlabel(column)
            ax.set_ylabel("Count")
        else:
            st.write(f"Histogram of selected column: {column}")
            ax.hist(df[column].dropna(), bins=10)
            ax.set_xlabel(column)
            ax.set_ylabel("Frequency")
        
        st.pyplot(fig)

        # dataset preview (first 5 rows)
        st.subheader("Preview data and metadata (First 5 Rows)")
        st.dataframe(df.head())

else:
    st.error("corrrect csv file is not uploaded")


st.balloons()
st.chat_message('user')