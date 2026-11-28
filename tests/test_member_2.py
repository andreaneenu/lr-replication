"""Member 2 (CRSP data). Runs once build_monthly is implemented."""
import numpy as np
import pandas as pd

from lrrep.contracts import validate
from lrrep.data.crsp import build_monthly
from tests.conftest import todo


def test_build_monthly_delisting_size_and_universe():
    m = pd.Timestamp("2000-01-31")
    msf = pd.DataFrame({
        "permno": [1, 2, 3, 4], "month": [m] * 4,
        "ret": [0.10, np.nan, 0.02, 0.05], "dlret": [np.nan, -0.30, -0.50, np.nan],
        "prc": [-10.0, 5.0, 20.0, 50.0], "shrout": [1000.0, 2000.0, 3000.0, 4000.0],
        "shrcd": [10, 11, 10, 10], "exchcd": [1, 1, 3, 1],
    })
    rf = pd.DataFrame({"month": [m], "rf": [0.005]})
    with todo():
        out = build_monthly(msf, rf).set_index("permno")
        validate(out.reset_index(), "crsp_monthly")
        assert np.isclose(out.loc[1, "me"], 10.0)                      # |prc| * shrout / 1000
        assert np.isclose(out.loc[2, "ret"], -0.30)                    # missing ret -> dlret
        assert np.isclose(out.loc[3, "ret"], 1.02 * 0.5 - 1)           # compounded with dlret
        assert np.isclose(out.loc[1, "exret"], 0.10 - 0.005)


class _FakeDB:
    """Stands in for wrds.Connection: records the query and returns a canned frame."""
    def __init__(self, frame):
        self.frame, self.queries = frame, []

    def raw_sql(self, query, params=None, date_cols=None):
        self.queries.append((query, params))
        return self.frame.copy()


def test_earnings_dates_cusip_link_cleans_to_contract():
    from lrrep.data.crsp import clean_earnings_dates, pull_earnings_dates

    raw = pd.DataFrame({
        "permno": [20.0, 10.0, 10.0, None, 30.0, 31.0],
        "rdq": ["2001-05-02", "2001-02-01", "2001-02-01", "2001-03-01", None, "2001-04-15"],
    })
    out = clean_earnings_dates(raw)
    validate(out, "earnings_dates")
    assert list(out["permno"]) == [10, 20, 31]            # NA dropped, duplicate dropped, sorted
    assert out["permno"].dtype == "int64"

    db = _FakeDB(raw)
    pulled = pull_earnings_dates(db, "1974-01-01", "2025-12-31")
    pd.testing.assert_frame_equal(pulled, out)
    sql, params = db.queries[0]
    assert "ccmxpf" not in sql and "crsp.stksecurityinfohist" in sql and "SUBSTR(c.cusip, 1, 8)" in sql
    assert params == {"start": "1974-01-01", "end": "2025-12-31"}


def test_earnings_window_follows_config():
    from lrrep.config import CFG
    from lrrep.data.crsp import earnings_window

    start, end = earnings_window()
    assert start.startswith(CFG["sample"]["history_start"])
    assert end.startswith(CFG["sample"]["end"])
