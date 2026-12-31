"""tests/test_extract_subset.py - Tests for reusable data subset functions.

WHY: Professional Python projects include tests to verify that reusable
     functions work correctly and to catch problems early when changes
     are made.

OBS: You do not need to read or modify this file.
"""

# === DECLARE IMPORTS (BRING IN FREE CODE) ===

from pathlib import Path

import pandas as pd
import pytest

from datafun.extract_subset import (
    COLUMNS_TO_KEEP,
    START_YEAR,
    create_subset,
    load_raw_data,
    write_subset,
)

# === TEST CREATING THE SUBSET ===


def test_create_and_write_subset(tmp_path: Path) -> None:
    """Confirm only selected entities and years are kept and saved."""
    df = pd.DataFrame(0, index=range(3), columns=COLUMNS_TO_KEEP)
    df["country"] = ["World", "World", "Elsewhere"]
    df["year"] = [START_YEAR, START_YEAR - 1, START_YEAR]

    subset = create_subset(df)
    path = tmp_path / "raw" / "subset.csv"
    write_subset(subset, path)

    assert len(subset) == 1
    assert subset.loc[0, "country"] == "World"
    assert len(load_raw_data(path)) == 1


# === TEST PROBLEMS ARE REPORTED ===


def test_missing_columns_are_reported() -> None:
    """Confirm missing columns raise a clear error."""
    with pytest.raises(ValueError, match="Missing expected columns"):
        create_subset(pd.DataFrame({"country": ["World"]}))


def test_missing_file_is_reported(tmp_path: Path) -> None:
    """Confirm a missing data file raises a clear error."""
    with pytest.raises(FileNotFoundError):
        load_raw_data(tmp_path / "missing.csv")
