"""Build the replication-code archive that is submitted alongside the report.

    python -m lrrep.report.code_zip

Owner: Member 1.

The professor allowed the code to be attached as a zip rather than printed in the appendix, on
condition it is commented and carries a README. This module builds that archive reproducibly so
nobody has to assemble it by hand the night before the deadline.

What goes in: the pipeline, the tests, the WRDS download scripts, every committed result, the
configuration, and the two reference documents the report points at. `report/code_readme.md`
becomes the archive's README.md.

What stays out: data of any kind (CRSP and Compustat are licensed and not redistributable),
caches, the virtual environment, the report sources, and the team's internal planning notes.
"""
from __future__ import annotations

import zipfile
from pathlib import Path

from lrrep.config import REPO_ROOT

OUT = REPO_ROOT / "report" / "lr-replication-code.zip"

# (path relative to the repo root, path inside the archive)
TREES: list[tuple[str, str]] = [
    ("src", "src"),
    ("tests", "tests"),
    ("scripts", "scripts"),
    ("results/tables", "results/tables"),
    ("results/figures", "results/figures"),
]
FILES: list[tuple[str, str]] = [
    ("config.yaml", "config.yaml"),
    ("pyproject.toml", "pyproject.toml"),
    ("Makefile", "Makefile"),
    ("docs/DEVIATIONS.md", "DEVIATIONS.md"),
    ("docs/CONTRACTS.md", "CONTRACTS.md"),
    ("report/code_readme.md", "README.md"),
]

# Nothing matching these may enter the archive, whatever the walk turns up.
EXCLUDE_PARTS = {"__pycache__", ".git", ".venv", "venv", ".pytest_cache", ".ruff_cache", "fake"}
EXCLUDE_SUFFIX = {".parquet", ".pyc", ".env", ".pgpass", ".csv.gz"}
EXCLUDE_NAMES = {".gitkeep", ".DS_Store", "Thumbs.db"}


def _keep(p: Path) -> bool:
    if any(part in EXCLUDE_PARTS for part in p.parts):
        return False
    if p.name in EXCLUDE_NAMES:
        return False
    return p.suffix not in EXCLUDE_SUFFIX


def build() -> Path:
    members: list[tuple[Path, str]] = []

    for src_rel, arc_rel in TREES:
        root = REPO_ROOT / src_rel
        if not root.exists():
            raise FileNotFoundError(f"missing from the repository: {src_rel}")
        for p in sorted(root.rglob("*")):
            if p.is_file() and _keep(p):
                members.append((p, f"{arc_rel}/{p.relative_to(root).as_posix()}"))

    for src_rel, arc_rel in FILES:
        p = REPO_ROOT / src_rel
        if not p.exists():
            raise FileNotFoundError(f"missing from the repository: {src_rel}")
        members.append((p, arc_rel))

    # A licensed data file reaching the archive would be a licence breach, so check again at write.
    for p, arc in members:
        if p.suffix in EXCLUDE_SUFFIX or "data" in Path(arc).parts[:1]:
            raise AssertionError(f"refusing to archive {arc}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p, arc in members:
            z.write(p, arcname=f"lr-replication-code/{arc}")

    return OUT


def main() -> None:
    out = build()
    with zipfile.ZipFile(out) as z:
        names = z.namelist()
        size = sum(i.file_size for i in z.infolist())
    print(f"wrote {out}")
    print(f"  {len(names)} files, {size / 1024:,.0f} KiB uncompressed, "
          f"{out.stat().st_size / 1024:,.0f} KiB zipped")


if __name__ == "__main__":
    main()
