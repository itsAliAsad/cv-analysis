"""
Merges all per-subcategory CSVs into a single master_catalog.csv.
Irrelevant columns for each row are NaN-filled automatically by pandas.
Run after pipeline completes:
    python -m output.aggregator --input-dir ./output --output master_catalog.csv
"""

import argparse
from pathlib import Path

import pandas as pd


def merge(input_dir: str, output_path: str) -> None:
    csv_files = [
        p for p in Path(input_dir).glob("*.csv")
        if p.name != "master_catalog.csv"
    ]
    if not csv_files:
        print(f"No subcategory CSVs found in {input_dir}")
        return

    frames = []
    for path in sorted(csv_files):
        df = pd.read_csv(path, dtype=str)
        print(f"  {path.name}: {len(df):,} rows, {len(df.columns)} columns")
        frames.append(df)

    master = pd.concat(frames, ignore_index=True, sort=False)
    master.to_csv(output_path, index=False)
    print(f"\nMaster catalog: {len(master):,} rows x {len(master.columns)} columns → {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="./output")
    parser.add_argument("--output", default="./output/master_catalog.csv")
    args = parser.parse_args()
    merge(args.input_dir, args.output)
