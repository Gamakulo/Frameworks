import pandas as pd
import re
from collections import Counter

ESSENTIAL_COLUMNS = [
    "title",
    "abstract",
    "authors",
    "journal",
    "publish_time",
    "source_x",
]

def load_metadata(path: str) -> pd.DataFrame:
    """Load the CORD-19 metadata file."""
    df = pd.read_csv(path, low_memory=False)
    return df

def basic_overview(df: pd.DataFrame) -> dict:
    """Return shape, dtypes, and missing counts for quick inspection."""
    return {
        "shape": df.shape,
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing": df.isna().sum().sort_values(ascending=False).to_dict(),
    }

def clean_metadata(df: pd.DataFrame) -> pd.DataFrame:
    """Light cleaning for the assignment."""
    out = df.copy()

    # Keep only relevant columns if present
    keep = [c for c in ESSENTIAL_COLUMNS if c in out.columns]
    out = out[keep].copy()

    # Standardize column names if dataset variants differ
    if "source_x" not in out.columns and "source" in out.columns:
        out["source_x"] = out["source"]
    if "journal" not in out.columns and "journal" in df.columns:
        out["journal"] = df["journal"]

    # Parse dates
    if "publish_time" in out.columns:
        out["publish_time"] = pd.to_datetime(out["publish_time"], errors="coerce")
        out["year"] = out["publish_time"].dt.year

    # Text features
    if "abstract" in out.columns:
        out["abstract_word_count"] = out["abstract"].fillna("").str.split().apply(len)

    # Drop rows with no title or date (reasonable for analysis)
    if "title" in out.columns:
        out = out[out["title"].notna()]
    if "publish_time" in out.columns:
        out = out[out["publish_time"].notna()]

    return out

def count_by_year(df: pd.DataFrame) -> pd.Series:
    return df["year"].value_counts(dropna=False).sort_index()

def top_journals(df: pd.DataFrame, k: int = 10) -> pd.Series:
    if "journal" not in df.columns:
        return pd.Series(dtype=int)
    return df["journal"].fillna("Unknown").str.strip().value_counts().head(k)

def top_sources(df: pd.DataFrame, k: int = 10) -> pd.Series:
    if "source_x" not in df.columns:
        return pd.Series(dtype=int)
    return df["source_x"].fillna("Unknown").str.strip().value_counts().head(k)

def title_word_frequencies(df: pd.DataFrame, stopwords=None, k: int = 30) -> Counter:
    """Very simple word frequency from titles (no stemming)."""
    if stopwords is None:
        stopwords = {
            "the","and","of","in","to","for","on","a","an","with","by","from",
            "covid","covid-19","sars-cov-2","2019-ncov","novel","coronavirus",
            "study","analysis","using","use","new","based","via","over","under",
            "during","after","before","into","as","is","are","be","we","our"
        }
    titles = (df["title"].dropna().astype(str).str.lower()).tolist()
    tok = []
    for t in titles:
        words = re.findall(r"[a-z0-9]+", t)
        tok.extend([w for w in words if w not in stopwords and len(w) > 2])
    return Counter(tok).most_common(k)
