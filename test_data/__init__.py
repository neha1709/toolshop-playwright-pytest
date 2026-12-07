"""Helpers to load test data files, so data lives outside the test code."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent


def load_json(file_name: str):
    return json.loads((DATA_DIR / file_name).read_text())


def as_params(rows: list[dict]):

    """Turn a list of dicts with an "id" key into readable pytest parameters."""
    import pytest
    labelled_rows = []
    for row in rows:
        labelled = pytest.param(row, id= row["id"])
        labelled_rows.append(labelled)
    return labelled_rows

INVALID_LOGINS = as_params(load_json("invalid_logins.json"))
CONTACT_INFO = as_params(load_json("contact_info.json"))
