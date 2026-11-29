import sys, os, json, datetime as dt, shutil, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
import ledger, dispatcher, gates, wallet
from claims import Claim

UTC = dt.timezone.utc


@pytest.fixture(autouse=True)
def fresh_state(tmp_path, monkeypatch):
    p = tmp_path / "state.json"
    p.write_text(json.dumps({"operating_state": "RUNNING", "operating_epoch": 1, "version": 0}))
    monkeypatch.setattr(ledger, "STATE", str(p))
    monkeypatch.setattr(dispatcher, "SHADOW", str(tmp_path / "shadow"))


def pkt(**kw):
    p = {"platform": "facebook", "slot_id": "2026-12-01T07:30", "caption": "x", "image": "a.png", "first_comment": "s", "note": ""}
    p.update(kw)
    return p


def test_wallet_math():
    wallet._tests()
    assert round(wallet.monthly_pi(400000, 6.0), 2) == 2398.20


def test_degraded_allows_buffer_rejects_news():
    assert ledger.allowed(["DEGRADED"], "publish_buffer")
    assert not ledger.allowed(["DEGRADED"], "publish_news")


def test_paused_rejects_publish_allows_cancel():
    for s in ("PAUSED_POLICY", "PAUSED_COMPLIANCE", "PAUSE_REQUESTED"):
        assert not ledger.allowed([s], "publish_news")
        assert ledger.allowed([s], "cancel")
    assert ledger.allowed(["PAUSED_SECURITY"], "read") and not ledger.allowed(["PAUSED_SECURITY"], "cancel")


def test_most_restrictive_applies():
    assert not ledger.allowed(["RUNNING", "PAUSED_BUDGET"], "paid_call")


def test_stale_epoch_cannot_admit_after_pause():
    att = ledger.admit("publish_news", "s1", "h", 1)
    assert att
    ledger.request_pause("PAUSED_POLICY")
    assert ledger.admit("publish_news", "s2", "h", 1) is None      # stale worker blocked
    ok, open_ = ledger.acknowledge_pause()
    assert not ok and att["attempt_id"] in open_                     # not reported as contained


def test_ambiguous_never_reissued():
    att = ledger.admit("publish_news", "s1", "h", 1)
    ledger.mark(att["attempt_id"], "AMBIGUOUS")
    with pytest.raises(ledger.Conflict):
        ledger.mark(att["attempt_id"], "SUBMITTING")


def test_release_window_and_content_binding():
    slot = dt.datetime(2026, 12, 1, 12, 30, tzinfo=UTC)
    p = pkt()
    auth = dispatcher.release_auth(p, 1, slot - dt.timedelta(minutes=10))
    assert dispatcher.can_release(p, auth, slot, slot - dt.timedelta(minutes=5), 1) == "WAIT"
    assert dispatcher.can_release(p, auth, slot, slot, 1) == "GO"
    assert dispatcher.can_release(pkt(caption="changed"), auth, slot, slot, 1) == "REVERIFY"   # swapped content
    assert dispatcher.can_release(p, auth, slot, slot + dt.timedelta(minutes=18), 1) == "REVERIFY"  # expired auth
    assert dispatcher.can_release(p, auth, slot, slot + dt.timedelta(minutes=21), 1) == "SACRIFICE"
    assert dispatcher.can_release(p, auth, slot, slot, 2) == "REVERIFY"      # epoch changed


def test_timeout_becomes_ambiguous():
    class Boom:
        def publish(self, p):
            raise TimeoutError
    slot = dt.datetime(2026, 12, 1, 12, 30, tzinfo=UTC)
    p = pkt()
    auth = dispatcher.release_auth(p, 1, slot - dt.timedelta(minutes=5))
    assert dispatcher.dispatch(p, auth, slot, slot, Boom()) == "AMBIGUOUS"


def test_shadow_publish_ok():
    slot = dt.datetime(2026, 12, 1, 12, 30, tzinfo=UTC)
    p = pkt()
    auth = dispatcher.release_auth(p, 1, slot - dt.timedelta(minutes=5))
    assert dispatcher.dispatch(p, auth, slot, slot).startswith("shadow_")


def base_post(**kw):
    now = dt.datetime.now(UTC).isoformat()
    c = Claim("c1", "rate 7.21%", "SOURCED", 7.21, "%", "week of 2026-11-25", "bls.cpi.news_release", "7.21", now, "final")
    p = {"claims": [c], "verifier": {"c1": "PASS"}, "caption": "Rates eased to 7.21%. Source: X.", "rendered_from_claims": True,
         "originality_element": "comparison", "note": ""}
    p.update(kw)
    return p


def test_unknown_rights_blocks_publish():
    p = base_post()
    p["claims"][0].source_id = "freddiemac.pmms"            # third-party source, not yet reviewed
    r = gates.run_all(p)
    assert r["G7"] == "UNKNOWN" and not r["publish"]


def test_open_data_source_passes_rights():
    assert gates.G7(base_post()) == "PASS"                  # BLS reviewed as OPEN_DATA


def test_banned_language_fails():
    assert gates.G5(base_post(caption="Buy now before rates rise!")) == "FAIL"


def test_mortgage_without_disclaimer_fails():
    cap = "That is about $2,718 per month in principal and interest on the loan."
    assert gates.G5(base_post(caption=cap)) == "FAIL"
    note = "Illustrative US$400,000 loan, 30-year fixed at 7.21%, principal and interest only. Excludes property taxes. Not a lender quote."
    assert gates.G5(base_post(caption=cap, note=note)) == "PASS"


def test_affiliate_link_in_editorial_fails():
    assert gates.G5(base_post(first_comment="https://x.com/?ref=abc")) == "FAIL"


def test_duplicate_blocked():
    cap = "Rates eased to 7.21%. Source: X."
    assert gates.G6(base_post(caption=cap), [cap]) == "FAIL"


def test_missing_verifier_is_unknown():
    assert gates.G2(base_post(verifier={})) == "UNKNOWN"
