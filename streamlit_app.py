import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.data_prep import (
    load_metadata, clean_metadata, count_by_year,
    top_journals, title_word_frequencies, top_sources, basic_overview
)

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers from the CORD-19 metadata.")

# Data loader
st.sidebar.header("Data")
data_path = st.sidebar.text_input("Path to metadata.csv", "data/metadata.csv")
load_button = st.sidebar.button("Load Data")

if load_button:
    try:
        raw = load_metadata(data_path)
        st.success(f"Loaded {raw.shape[0]:,} rows and {raw.shape[1]:,} columns.")
        overview = basic_overview(raw)
        with st.expander("Basic Overview"):
            st.write("**Shape:**", overview["shape"])
            st.write("**Dtypes (first 15):**")
            st.json(dict(list(overview["dtypes"].items())[:15]))
            st.write("**Top Missing Columns (first 15):**")
            st.json(dict(list(overview["missing"].items())[:15]))

        df = clean_metadata(raw)
        st.info(f"After cleaning: {df.shape[0]:,} rows.")

        # Controls
        min_year = int(df["year"].min()) if "year" in df.columns else 2019
        max_year = int(df["year"].max()) if "year" in df.columns else 2022
        year_range = st.slider("Filter by year", min_year, max_year, (min_year, max_year))

        filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])].copy()

        # --- Charts ---
        st.subheader("Publications Over Time")
        yr_counts = count_by_year(filtered)
        fig1 = plt.figure()
        # Ensure index and values are NumPy arrays (avoid pandas nullable Int64 ExtensionArray issues)
        plt.bar(yr_counts.index.to_numpy(dtype="int64"), yr_counts.to_numpy())
        plt.xlabel("Year")
        plt.ylabel("Number of publications")
        plt.title("Publications by Year")
        st.pyplot(fig1)

        st.subheader("Top Journals")
        tj = top_journals(filtered, k=10)
        fig2 = plt.figure()
        # Convert to NumPy array to avoid pandas nullable Int64 ExtensionArray issues
        plt.bar(tj.index.astype(str), tj.to_numpy(dtype="int64"))
        plt.xticks(rotation=45, ha="right")
        plt.ylabel("Paper count")
        plt.title("Top 10 Journals")
        st.pyplot(fig2)

        st.subheader("Most Frequent Title Words")
        k = st.number_input("How many words to show", 10, 50, 20)
        wf = title_word_frequencies(filtered, k=int(k))
        if wf:
            labels, values = zip(*wf)
            fig3 = plt.figure()
            plt.bar(range(len(labels)), values)
            plt.xticks(range(len(labels)), labels, rotation=45, ha="right")
            plt.ylabel("Frequency")
            plt.title("Top Title Words")
            st.pyplot(fig3)
        else:
            st.write("No title word frequencies available.")
        st.subheader("Source Distribution")
        ts = top_sources(filtered, k=15)
        fig4 = plt.figure()
        # Convert to NumPy array for compatibility
        plt.bar(ts.index.astype(str), ts.to_numpy(dtype="int64"))
        plt.xticks(rotation=45, ha="right")
        plt.ylabel("Paper count")
        plt.title("Top Sources")
        st.pyplot(fig4)
        st.pyplot(fig4)

        st.subheader("Sample of Data")
        st.dataframe(filtered.head(50))

    except Exception as e:
        st.error(f"Failed to load data: {e}")
else:
    st.info("Enter the path to `metadata.csv` and click **Load Data**.")
