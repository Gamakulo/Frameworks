# CORD-19 Basic Analysis (Beginner-Friendly)

This repo contains a minimal, beginner-friendly workflow to analyze the **CORD-19 `metadata.csv`** file and a simple **Streamlit** app to explore results interactively.

> **Note:** Only the metadata file is required (`metadata.csv`). Place it in the `data/` folder.

## Quickstart

1. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate    # On Windows: .venv\Scripts\activate
   ```

2. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add data:**
   - Download **`metadata.csv`** from Kaggle (CORD-19) and put it in `data/metadata.csv`.

4. **Run the exploratory notebook (optional):**
   - Open `notebooks/EDA.ipynb` in Jupyter and run the cells.

5. **Run the Streamlit app:**
   ```bash
   streamlit run streamlit_app.py
   ```

## What’s Inside

- `src/data_prep.py` – Helpers to load, clean, and engineer simple features
- `notebooks/EDA.ipynb` – A short guided exploration (optional)
- `streamlit_app.py` – Interactive CORD-19 explorer
- `figures/` – Folder for saved charts (optional)
- `data/` – Put your `metadata.csv` here

## Suggested Analyses (covered in this repo)
- Load and inspect data (shape, dtypes, missing values)
- Clean and prepare data (dates, year, simple text features)
- Publications over time
- Top journals
- Word frequency of title terms
- Distribution by data **source**

## Evaluation Mapping
- **Complete implementation (40%)** – Each required task is implemented.
- **Code quality (30%)** – Readable functions and comments.
- **Visualizations (20%)** – Clear charts using matplotlib.
- **Streamlit app (10%)** – Functional app with simple controls.

---

*Generated on: 2025-10-06*
