"""Deterministic dispatcher (spec A1/B2). Only component allowed to publish.
Publisher backends: ShadowPublisher (writes to shadow/, used until launch) and MetaGraphPublisher (added
once the Meta app + token exist in the scheduler secret store)."""
import json, os, hashlib, datetime as dt
import ledger

HERE = os.path.dirname(__file__)
SHADOW = os.path.join(HERE, "..", "shadow")
WINDOW_AFTER_MIN = 20
AUTH_TTL_MIN = 10


def content_hash(packet):
    keys = ("caption", "image", "first_comment", "platform", "slot_id", "note")
    return hashlib.sha256(json.dumps({k: packet.get(k) for k in keys}, sort_keys=True).encode()).hexdigest()


def release_auth(packet, epoch, verified_at):
    return {"platform": packet["platform"], "slot_id": packet["slot_id"], "content_hash": content_hash(packet),
            "operating_epoch": epoch, "verified_at": verified_at.isoformat(),
            "expires_at": (verified_at + dt.timedelta(minutes=AUTH_TTL_MIN)).isoformat()}


def can_release(packet, auth, slot_time, now, epoch):
    if now > slot_time + dt.timedelta(minutes=WINDOW_AFTER_MIN):
        return "SACRIFICE"
    if now < slot_time:
        return "WAIT"
    if auth is None or auth["content_hash"] != content_hash(packet) or auth["operating_epoch"] != epoch:
        return "REVERIFY"
    if now > dt.datetime.fromisoformat(auth["expires_at"]):
        return "REVERIFY"
    return "GO"


class ShadowPublisher:
    def publish(self, packet):
        os.makedirs(SHADOW, exist_ok=True)
        pid = "shadow_" + content_hash(packet)[:12]
        with open(os.path.join(SHADOW, f"{packet['slot_id']}_{packet['platform']}.json"), "w") as f:
            json.dump({**packet, "provider_post_id": pid}, f, indent=1)
        return pid


def dispatch(packet, auth, slot_time, now, publisher=None):
    publisher = publisher or ShadowPublisher()
    st = ledger.load()
    decision = can_release(packet, auth, slot_time, now, st["operating_epoch"])
    if decision != "GO":
        return decision
    op = "publish_buffer" if packet.get("buffer") else "publish_news"
    att = ledger.admit(op, packet["slot_id"], content_hash(packet), st["operating_epoch"])
    if not att:
        return "DENIED"
    ledger.mark(att["attempt_id"], "SUBMITTING")
    try:
        pid = publisher.publish(packet)
    except TimeoutError:
        ledger.mark(att["attempt_id"], "AMBIGUOUS")
        return "AMBIGUOUS"
    ledger.mark(att["attempt_id"], "SCHEDULED")
    return pid
