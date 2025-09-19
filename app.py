import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# App layout
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Year range slider
year_range = st.slider("Select year range", 2015, 2022, (2019, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Publications by year
year_counts = filtered["year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
top_journals = filtered["journal"].value_counts().head(10)
st.write("### Top Journals")
st.bar_chart(top_journals)

# Word cloud of titles
all_titles = " ".join(filtered["title"].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)

st.write("### Word Cloud of Titles")
st.image(wordcloud.to_array())

# Show sample data
st.write("### Sample Data")
st.dataframe(filtered.head())
