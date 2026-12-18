import sys, os, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
import meta_publisher as mp


class FakeHTTP:
    def __init__(self):
        self.calls = []

    def __call__(self, method, path, token, params=None):
        self.calls.append((method, path, params))
        if path.endswith("me/permissions"):
            return {"data": [{"permission": "pages_manage_posts", "status": "granted"},
                             {"permission": "read_insights", "status": "declined"}]}
        if method == "GET" and params == {"fields": "access_token"}:
            return {"access_token": "PAGE"}
        if method == "GET":
            return {"id": "1", "name": "Jason Cadieux", "followers_count": 0}
        return {"id": "post_1"}


def test_missing_token_refused(monkeypatch):
    monkeypatch.delenv("META_PAGE_TOKEN", raising=False)
    with pytest.raises(mp.PublishRefused):
        mp.MetaGraphPublisher()


def test_healthcheck_is_read_only():
    h = FakeHTTP()
    r = mp.MetaGraphPublisher(token="T", page_id="1", http=h).healthcheck()
    assert r["can_post"] and r["page_name"] == "Jason Cadieux"
    assert r["permissions"] == ["pages_manage_posts"]
    assert all(m == "GET" for m, _, _ in h.calls)


def test_publish_refused_unless_enabled_and_running(monkeypatch):
    h = FakeHTTP()
    p = mp.MetaGraphPublisher(token="T", page_id="1", http=h)
    monkeypatch.setattr(mp.ledger, "load", lambda: {"operating_state": "RUNNING"})
    monkeypatch.delenv("PUBLISH_ENABLED", raising=False)
    with pytest.raises(mp.PublishRefused):
        p.publish({"caption": "x"})
    monkeypatch.setenv("PUBLISH_ENABLED", "1")
    monkeypatch.setattr(mp.ledger, "load", lambda: {"operating_state": "RECOVERY"})
    with pytest.raises(mp.PublishRefused):
        p.publish({"caption": "x"})
    assert not any(m == "POST" for m, _, _ in h.calls)


def test_publish_when_allowed(monkeypatch):
    h = FakeHTTP()
    p = mp.MetaGraphPublisher(token="T", page_id="1", http=h)
    monkeypatch.setenv("PUBLISH_ENABLED", "1")
    monkeypatch.setattr(mp.ledger, "load", lambda: {"operating_state": "RUNNING"})
    assert p.publish({"caption": "hello"}) == "post_1"
    assert ("POST", "1/feed", {"message": "hello"}) in h.calls


def test_publish_due_window(tmp_path, monkeypatch):
    import json, datetime as dt
    import publish_due as pdue
    from zoneinfo import ZoneInfo
    q = tmp_path / "queue"; q.mkdir(); pub = tmp_path / "pub"
    monkeypatch.setattr(pdue, "QUEUE", str(q)); monkeypatch.setattr(pdue, "PUB", str(pub))
    monkeypatch.setattr(pdue, "LOG", str(pub / "log.jsonl")); monkeypatch.setattr(pdue, "HIST", str(pub / "h.jsonl"))
    for s in ("2026-12-11T07:30", "2026-12-11T10:00", "2026-12-11T05:00"):
        (q / (s.replace(":", "") + ".json")).write_text(json.dumps({"slot_id": s, "platform": "facebook", "status": "VALIDATED", "caption": "c " + s}))
    monkeypatch.setattr(pdue.ledger, "load", lambda: {"operating_epoch": 2})
    sent = []
    monkeypatch.setattr(pdue.dispatcher, "dispatch", lambda pk, a, s, n, p: sent.append(pk["slot_id"]) or "fbid_1")
    now = dt.datetime(2026, 12, 11, 7, 35, tzinfo=ZoneInfo("America/Toronto"))
    r = dict(pdue.run(now=now, publisher=object()))
    assert r == {"2026-12-11T05:00": "SACRIFICED_LATE", "2026-12-11T07:30": "fbid_1"}
    assert dict(pdue.run(now=now, publisher=object())) == {}  # never twice


def test_publish_instagram_flow(monkeypatch, tmp_path):
    img = tmp_path / "c.png"; img.write_bytes(b"x")
    calls = []
    def http(method, path, token, params=None):
        calls.append((method, path))
        if params == {"fields": "access_token"}: return {"access_token": "P"}
        if params == {"fields": "instagram_business_account"}: return {"instagram_business_account": {"id": "IG"}}
        if params == {"fields": "images"}: return {"images": [{"width": 100, "source": "u1"}, {"width": 1080, "source": "u2"}]}
        if params == {"fields": "status_code"}: return {"status_code": "FINISHED"}
        if path == "IG/media": assert params["image_url"] == "u2"; return {"id": "C"}
        if path == "IG/media_publish": return {"id": "IGPOST"}
    up = lambda path, token, fields, f: {"id": "PH"} if fields == {"published": "false"} else {"id": "x"}
    p = mp.MetaGraphPublisher(token="T", page_id="1", http=http, upload=up)
    monkeypatch.setenv("PUBLISH_ENABLED", "1")
    monkeypatch.setattr(mp.ledger, "load", lambda: {"operating_state": "RUNNING"})
    assert p.publish_instagram({"caption": "c", "image_file": str(img)}, wait=lambda s: None) == "IGPOST"


def _due_setup(tmp_path, monkeypatch, caption, released_at):
    import json
    import publish_due as pdue
    q = tmp_path / "queue"; q.mkdir(); pub = tmp_path / "pub"
    monkeypatch.setattr(pdue, "QUEUE", str(q)); monkeypatch.setattr(pdue, "PUB", str(pub))
    monkeypatch.setattr(pdue, "LOG", str(pub / "log.jsonl")); monkeypatch.setattr(pdue, "HIST", str(pub / "h.jsonl"))
    (q / "2026-12-11T1000.json").write_text(json.dumps({"slot_id": "2026-12-11T10:00", "platform": "facebook",
        "status": "VALIDATED", "caption": caption, "released_at": released_at}))
    monkeypatch.setattr(pdue.ledger, "load", lambda: {"operating_epoch": 2})
    sent = []
    monkeypatch.setattr(pdue.dispatcher, "dispatch", lambda pk, a, s, n, p: sent.append(pk["caption"]) or "fbid")
    return pdue, sent


def test_fresh_just_in_kept(tmp_path, monkeypatch):
    import datetime as dt
    from zoneinfo import ZoneInfo
    pdue, sent = _due_setup(tmp_path, monkeypatch, "JUST IN: Prices rose 0.3%.", "2026-12-11T08:30:00-05:00")
    pdue.run(now=dt.datetime(2026, 12, 11, 10, 0, 20, tzinfo=ZoneInfo("America/Toronto")), publisher=object())
    assert sent == ["JUST IN: Prices rose 0.3%."]


def test_stale_or_unknown_just_in_stripped(tmp_path, monkeypatch):
    import datetime as dt, json
    from zoneinfo import ZoneInfo
    for rel in ("2026-12-10T08:30:00-05:00", None):
        sub = tmp_path / str(rel is None); sub.mkdir()
        pdue, sent = _due_setup(sub, monkeypatch, "JUST IN: prices rose 0.3%.", rel)
        pdue.run(now=dt.datetime(2026, 12, 11, 10, 0, 20, tzinfo=ZoneInfo("America/Toronto")), publisher=object())
        assert sent == ["Prices rose 0.3%."]
        row = json.loads(open(pdue.LOG).read().splitlines()[0])
        assert row["just_in_stripped"] is True


def test_producer_g8_blocks_stale_just_in():
    import gates, hooks
    p = {"claims": [], "caption": "JUST IN: x", "slot_id": "2026-12-11T10:00"}
    p["just_in"] = hooks.has_just_in(p["caption"])
    p["source_age_h"] = hooks.source_age_h("2026-12-10T08:30:00-05:00", hooks.slot_time(p["slot_id"]))
    assert gates.G8(p) == "FAIL"
    p["source_age_h"] = hooks.source_age_h("2026-12-11T08:30:00-05:00", hooks.slot_time(p["slot_id"]))
    assert gates.G8(p) == "PASS"
    p2 = {"claims": [], "caption": "JUST IN: x", "just_in": True}  # no release time -> fails closed
    assert gates.G8(p2) == "FAIL"
