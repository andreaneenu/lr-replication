"""Load config.yaml once and expose it as CFG (a plain dict).

Owner: Member 1 (shared file: change only by reviewed PR).
"""
from __future__ import annotations

import os
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]


def load_config(path: Path | None = None) -> dict:
    """Read config.yaml (or `path`) into a dict; LRREP_DATA_DIR, if set, overrides paths.data_dir."""
    path = path or REPO_ROOT / "config.yaml"
    with open(path) as f:
        cfg = yaml.safe_load(f)
    env_dir = os.environ.get("LRREP_DATA_DIR")
    if env_dir:
        cfg["paths"]["data_dir"] = env_dir
    return cfg


CFG = load_config()


def data_dir(fake: bool = False) -> Path:
    """Folder holding the Parquet contract files (real or fake)."""
    p = CFG["paths"]["fake_dir"] if fake else CFG["paths"]["data_dir"]
    p = Path(p)
    return p if p.is_absolute() else REPO_ROOT / p


_FAKE_RESULTS = False


def use_fake_results(fake: bool = True) -> None:
    """Send tables and figures to results/fake/ instead of results/.

    The pipeline calls this on --fake, and the test suite calls it for every test, so that a run on
    synthetic data can never overwrite a table or figure produced from real data. Nothing else needs
    to change: every member writes through lrrep.io.save_table / figure_path, which ask results_dir()
    where to put the file.
    """
    global _FAKE_RESULTS
    _FAKE_RESULTS = bool(fake)


def results_dir() -> Path:
    """Where tables and figures go. results/ for real runs, results/fake/ after use_fake_results()."""
    p = REPO_ROOT / CFG["paths"]["results_dir"]
    if _FAKE_RESULTS:
        p = p / "fake"
    (p / "tables").mkdir(parents=True, exist_ok=True)
    (p / "figures").mkdir(parents=True, exist_ok=True)
    return p
