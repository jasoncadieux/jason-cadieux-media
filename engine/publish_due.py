"""Publish runner (GitHub Actions, every 10 min). Publishes VALIDATED packets in queue/packets whose
slot time (America/Toronto) has arrived, within the spec release window (slot .. slot+20 min).
Every outcome is appended to published/log.jsonl; a slot is never attempted twice."""
import json, os, glob, datetime as dt
from zoneinfo import ZoneInfo
import ledger, dispatcher, hooks
from meta_publisher import MetaGraphPublisher, PublishRefused

ROOT = os.path.join(os.path.dirname(__file__), "..")
QUEUE = os.path.join(ROOT, "queue", "packets")
PUB = os.path.join(ROOT, "published")
LOG = os.path.join(PUB, "log.jsonl")
HIST = os.path.join(PUB, "history.jsonl")
TZ = ZoneInfo("America/Toronto")


def done_slots():
    if not os.path.exists(LOG):
        return set()
    return {json.loads(l)["slot_id"] for l in open(LOG) if l.strip()}


def log(row):
    os.makedirs(PUB, exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps(row) + "\n")


def run(now=None, publisher=None):
    now = now or dt.datetime.now(TZ)
    done = done_slots()
    results = []
    for f in sorted(glob.glob(os.path.join(QUEUE, "*.json"))):
        pk = json.load(open(f))
        slot_id = pk["slot_id"]
        if slot_id in done or pk.get("status") != "VALIDATED" or pk.get("platform") != "facebook":
            continue
        slot = dt.datetime.fromisoformat(slot_id).replace(tzinfo=TZ)
        if now < slot:
            continue
        if now > slot + dt.timedelta(minutes=dispatcher.WINDOW_AFTER_MIN):
            log({"slot_id": slot_id, "outcome": "SACRIFICED_LATE", "at": now.isoformat()})
            results.append((slot_id, "SACRIFICED_LATE"))
            continue
        stripped = False
        if hooks.has_just_in(pk.get("caption")) and not hooks.fresh(pk, now):
            pk["caption"] = hooks.strip_just_in(pk["caption"])  # never claim "just in" on old news
            stripped = True
        pk["image_file"] = os.path.join(ROOT, pk["image"]) if pk.get("image") else None
        st = ledger.load()
        auth = dispatcher.release_auth(pk, st["operating_epoch"], now.replace(tzinfo=None))
        publisher = publisher or MetaGraphPublisher()
        try:
            out = dispatcher.dispatch(pk, auth, slot.replace(tzinfo=None), now.replace(tzinfo=None), publisher)
        except PublishRefused as e:
            out = f"REFUSED: {e}"
        except Exception as e:  # Graph error: record, never retry the same slot automatically
            out = f"ERROR: {e}"
        row = {"slot_id": slot_id, "outcome": out, "at": now.isoformat(), "content_hash": pk.get("content_hash")}
        if stripped:
            row["just_in_stripped"] = True
        log(row)
        if isinstance(out, str) and not out.startswith(("REFUSED", "ERROR", "WAIT", "REVERIFY", "DENIED", "AMBIGUOUS", "SACRIFICE")):
            with open(HIST, "a") as h:
                h.write(json.dumps({"slot_id": slot_id, "caption": pk["caption"]}) + "\n")
        results.append((slot_id, out))
        ok_fb = isinstance(out, str) and not out.startswith(("REFUSED", "ERROR", "WAIT", "REVERIFY", "DENIED", "AMBIGUOUS", "SACRIFICE"))
        if ok_fb and os.environ.get("IG_ENABLED") == "1" and pk.get("image_file"):
            try:
                ig_out = publisher.publish_instagram(pk)
            except Exception as e:
                ig_out = f"ERROR: {e}"
            log({"slot_id": slot_id + "#ig", "outcome": ig_out, "at": now.isoformat()})
            results.append((slot_id + "#ig", ig_out))
    return results


if __name__ == "__main__":
    for r in run():
        print(*r)
