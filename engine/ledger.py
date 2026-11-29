"""Operating state, epoch and the single authorization boundary (spec B1 + R4-01).
State lives in ledger/state.json; in production every change is a Git commit on the protected
authz ref and a rejected push = CAS conflict. Here the CAS is modeled with an expected-version check."""
import json, os, uuid

STATE = os.path.join(os.path.dirname(__file__), "..", "ledger", "state.json")

MATRIX = {  # R4-01 operation-level authorization matrix
    "RUNNING": {"publish_news", "publish_buffer", "cancel", "correction", "newsletter_send", "support_reply", "paid_call", "reconcile", "test"},
    "DEGRADED": {"publish_buffer", "cancel", "reconcile", "correction"},
    "PAUSE_REQUESTED": {"reconcile", "cancel"},
    "PAUSED_POLICY": {"cancel", "correction_if_platform_allows", "reconcile"},
    "PAUSED_COMPLIANCE": {"cancel", "correction", "reconcile"},
    "PAUSED_BUDGET": {"cancel", "reconcile", "publish_buffer", "publish_news", "correction"},  # non-spending only
    "PAUSED_SECURITY": {"read"},
    "RECOVERY": {"reconcile", "test", "read"},
}
SPENDING = {"paid_call"}


class Conflict(Exception):
    pass


def load():
    with open(STATE) as f:
        return json.load(f)


def save(state, expected_version):
    cur = load()
    if cur.get("version", 0) != expected_version:
        raise Conflict("ledger changed since read")
    state["version"] = expected_version + 1
    with open(STATE, "w") as f:
        json.dump(state, f, indent=1)
    return state


def allowed(states, op):
    """Most-restrictive rule when several restrictions apply."""
    ok = all(op in MATRIX[s] for s in states)
    if op in SPENDING and "PAUSED_BUDGET" in states:
        return False
    return ok


def admit(op, slot, content_hash, epoch_seen):
    s = load()
    states = s.get("restrictions") or [s["operating_state"]]
    if s["operating_epoch"] != epoch_seen or not allowed(states, op):
        return None
    attempt = {"attempt_id": uuid.uuid4().hex, "op": op, "slot": slot, "content_hash": content_hash,
               "epoch": epoch_seen, "status": "ADMITTED"}
    s.setdefault("attempts", []).append(attempt)
    save(s, s.get("version", 0))
    return attempt


def request_pause(new_state):
    s = load()
    s["operating_state"] = "PAUSE_REQUESTED"
    s["pending_state"] = new_state
    s["operating_epoch"] += 1
    save(s, s.get("version", 0))
    return s["operating_epoch"]


def acknowledge_pause():
    """PAUSED only when every pre-pause admitted attempt is reconciled or marked UNRESOLVED."""
    s = load()
    open_ = [a for a in s.get("attempts", []) if a["status"] in ("ADMITTED", "SUBMITTING")]
    if open_:
        return False, [a["attempt_id"] for a in open_]
    s["operating_state"] = s.pop("pending_state", "PAUSED_POLICY")
    save(s, s.get("version", 0))
    return True, []


def mark(attempt_id, status):
    s = load()
    for a in s.get("attempts", []):
        if a["attempt_id"] == attempt_id:
            if a["status"] in ("AMBIGUOUS",) and status == "SUBMITTING":
                raise Conflict("ambiguous attempts are never reissued")
            a["status"] = status
    save(s, s.get("version", 0))
