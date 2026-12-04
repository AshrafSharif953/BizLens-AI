import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bizlens import schema  # noqa: E402


@pytest.fixture(scope="session")
def raw():
    return pd.read_csv(ROOT / "data" / "sample_store.csv")


@pytest.fixture(scope="session")
def frame(raw):
    return schema.standardize(raw, schema.detect_mapping(raw))


@pytest.fixture(scope="session")
def messy():
    r = pd.read_csv(ROOT / "data" / "sample_messy.csv")
    return schema.standardize(r, schema.detect_mapping(r))
