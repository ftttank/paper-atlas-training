"""Where atlas data lives. Data never goes into the code repo.

R786/R790=A: the whole project lives on D: (C: is short on space). Data and
model caches go under D:/expert-data; nothing new grows on C:.
"""

import os
from pathlib import Path

DATA_ROOT = Path("D:/expert-data")
DEFAULT_DATA = DATA_ROOT / "atlas"
DEFAULT_HF_HOME = DATA_ROOT / "hf-cache"

# R786: for AI only the last 5 years (2022-2026) are collected.
YEAR_MIN = 2022
YEAR_MAX = 2026


def data_dir() -> Path:
    """EXPERT_ATLAS_DIR overrides the default (tests point it at a temp dir)."""
    return Path(os.environ.get("EXPERT_ATLAS_DIR", DEFAULT_DATA))


def db_path() -> Path:
    return data_dir() / "atlas.duckdb"


def parquet_dir() -> Path:
    return data_dir() / "parquet"


def use_d_model_cache() -> Path:
    """Point the Hugging Face cache (SPECTER2, ReviewAdvisor, BERTopic models)
    at D: for this process only. Set per process, not as a user-wide variable,
    so other projects keep their existing cache in ~/.cache/huggingface.
    Call before importing transformers / sentence_transformers.
    An HF_HOME already set by the caller wins."""
    os.environ.setdefault("HF_HOME", str(DEFAULT_HF_HOME))
    return Path(os.environ["HF_HOME"])
