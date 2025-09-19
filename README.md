Part 5: Documentation and Reflection
 Project Report
1. Introduction

This project uses the CORD-19 metadata dataset to explore COVID-19 research publications.
The goal was to practice the data science workflow: data loading, cleaning, analysis, visualization, and creating an interactive Streamlit app.

2. Workflow Summary

Data Loading & Exploration

Loaded metadata.csv into a pandas DataFrame.

Explored dataset structure, checked for missing values, and reviewed key columns.

Data Cleaning & Preparation

Handled missing values in publish_time and abstract.

Converted publication dates into datetime.

Created new features like year and abstract_word_count.

Analysis & Visualization

Counted publications per year.

Identified top journals publishing COVID-19 papers.

Generated a word cloud of frequent title words.

Plotted publication trends and source distribution.

Streamlit App

Built a simple interactive app with sliders and visualizations.

Added options to filter by year and explore journals.

3. Key Findings

Publication Trends: A sharp rise in COVID-19 papers after 2020.

Top Journals: [Fill this in with your actual result, e.g., BMJ, Nature, The Lancet].

Frequent Words in Titles: Words like COVID, SARS-CoV-2, patients, and treatment appeared often.

Sources: Major contributions came from [fill in top sources from your plot].

4. Challenges

Handling missing values (many rows lacked abstracts or journal info).

Processing a large dataset in Jupyter without running into performance issues.

Installing and running Streamlit for the first time.

5. Learnings

Improved understanding of the pandas data cleaning workflow.

Practiced matplotlib/seaborn visualizations for trends.

Learned how to create an interactive dashboard with Streamlit.

Gained confidence in handling real-world messy datasets.

6. Next Steps

Extend analysis with NLP techniques (e.g., topic modeling on abstracts).

Deploy the Streamlit app to Streamlit Cloud for public access.

Automate data updates if new versions of CORD-19 metadata are released.

Evaluation Criteria Checklist

 Complete implementation

 Readable, well-commented code

 Clear and appropriate visualizations

 Functional Streamlit app

 Documentation & reflection