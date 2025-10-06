"""Minimal CLI to run quick EDA and save figures."""
import argparse
from pathlib import Path
import matplotlib.pyplot as plt
from src.data_prep import load_metadata, clean_metadata, count_by_year, top_journals, title_word_frequencies

def main(path):
    df = clean_metadata(load_metadata(path))
    # Year chart
    yc = count_by_year(df)
    plt.figure()
    plt.bar(yc.index.astype(int), yc.values)
    plt.title('Publications by Year')
    plt.savefig('figures/publications_by_year.png', bbox_inches='tight')

    # Top journals
    tj = top_journals(df, 10)
    plt.figure()
    plt.bar(tj.index.astype(str), tj.values)
    plt.xticks(rotation=45, ha='right')
    plt.title('Top Journals')
    plt.savefig('figures/top_journals.png', bbox_inches='tight')

    # Title words
    wf = title_word_frequencies(df, k=20)
    if wf:
        labels, values = zip(*wf)
        plt.figure()
        plt.bar(range(len(labels)), values)
        plt.xticks(range(len(labels)), labels, rotation=45, ha='right')
        plt.title('Common Title Words')
        plt.savefig('figures/title_word_freq.png', bbox_inches='tight')

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--metadata', default='data/metadata.csv')
    args = p.parse_args()
    main(Path(args.metadata))
