"""The synthetic end-to-end sample (lrrep.sample): its raw files must go through the real-data
build functions and come out as valid contract files. The analysis stages themselves are covered by
each member's tests, so this checks steps 1-3 only, on a short window (it must still hold one 60-month coverage window) to stay fast."""
from lrrep.config import CFG
from lrrep.io import load


def test_sample_raw_files_build_valid_contracts(tmp_path, monkeypatch):
    from lrrep import sample
    from lrrep.fake import make_fake_data

    monkeypatch.setitem(CFG["paths"], "fake_dir", str(tmp_path))
    monkeypatch.setitem(CFG, "fake", {**CFG["fake"], "n_stocks": 120, "start": "2012-01", "end": "2018-12"})
    world = make_fake_data()
    raw = sample.write_raw_files(world, tmp_path / "raw", CFG["seed"])
    sample.build_contract_files(raw, tmp_path / "raw")      # lrrep.io.save validates every contract

    monthly = load("crsp_monthly", fake=True)
    assert len(monthly) == len(world["crsp_monthly"])        # no stock-month lost or duplicated
    assert monthly.loc[monthly["shrcd"] == 73, "in_universe"].eq(False).all()   # non-common shares out
    assert monthly["in_universe"].any()
    chars = load("chars_clean", fake=True)
    assert "c_SparseSignal" not in chars.columns             # the coverage rule drops the 50%-missing signal
    assert {"c_Size", "c_BM"} <= set(chars.columns)
    assert chars.filter(like="c_").abs().max().max() <= 1.0  # ranked to [-1, 1]
    fx = load("factors_ext", fake=True)
    assert fx["mkt_rf"].sub(world["factors_ext"]["mkt_rf"]).abs().max() < 1e-6   # percent -> decimals
    ed = load("earnings_dates", fake=True)
    assert not ed.duplicated(["permno", "rdq"]).any()
