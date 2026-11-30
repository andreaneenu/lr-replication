"""Shared test setup.

* `fake` fixture: makes sure data/fake/ exists (runs the generator once if needed).
* results from tests go to results/fake/, never to the committed results/ (autouse fixture below).
* `todo()`: wrap a call to a member's function; if it still raises NotImplementedError the
  test is SKIPPED (shown as 's'), so CI stays green until that member implements it.
  Once implemented, the test runs for real and must pass.
"""
from contextlib import contextmanager

import pytest

from lrrep.config import use_fake_results
from lrrep.io import path_for


@pytest.fixture(autouse=True, scope="session")
def _fake_results():
    """Tests run on synthetic data, so their tables and figures go to results/fake/.

    Without this, any test that calls a member's table or figure function overwrites the committed
    real-data result of the same name (table10.csv, comparison.csv, ... ) with fake numbers.
    """
    use_fake_results()


@pytest.fixture(scope="session")
def fake():
    if not path_for("crsp_daily", fake=True).exists():
        from lrrep.fake import main
        main()
    return True


@contextmanager
def todo():
    try:
        yield
    except NotImplementedError as e:
        pytest.skip(f"not implemented yet: {e}")
