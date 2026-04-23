"""
Writes one fully-processed product row to its subcategory CSV.
Called only after all four layers succeed (atomic write guarantee from pipeline.py).
"""

import csv
import os
from pathlib import Path
from typing import Any


def flatten(d: Any, prefix: str = "") -> dict:
    """Recursively flatten a Pydantic model or dict into a flat key→value dict."""
    if hasattr(d, "model_dump"):
        d = d.model_dump()
    if not isinstance(d, dict):
        return {prefix.rstrip("_"): d}
    result = {}
    for k, v in d.items():
        full_key = f"{prefix}{k}" if prefix else k
        if isinstance(v, dict) or hasattr(v, "model_dump"):
            result.update(flatten(v, prefix=f"{full_key}_"))
        else:
            result[full_key] = v
    return result


def write_other_row(output_dir: str, row: dict) -> None:
    """
    Write a product that the classifier could not categorise to other.csv.
    Downstream layers are not run for these products.
    """
    path = Path(output_dir) / "other.csv"
    file_exists = path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row.keys()))
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def write_row(
    output_dir: str,
    subcategory: str,
    universal: Any,
    physical: Any,
    modesty: Any,
    style: Any,
) -> None:
    path = Path(output_dir) / f"{subcategory}.csv"
    row = {}
    for part in (universal, physical, modesty, style):
        row.update(flatten(part))

    file_exists = path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row.keys()))
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
