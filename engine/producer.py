"""Producer helper: turns a draft (claims + caption) into a gated, rendered content packet.
Usage: python3 producer.py drafts/<date>.json   -> writes shadow/packets/<slot>.json + card PNG, prints gate report.
Draft format: {"posts":[{slot_id, platform, tag, headline, big, label, meaning, note, source, caption,
  first_comment, originality_element, claims:[{id,text,type,value,unit,period,source_id,evidence,fetched_at,status,inputs,formula,assumptions}],
  verifier:{claim_id:"PASS"}, recompute:[{fn,args,expect}], chips|bars}]}"""
import json, os, sys, glob
from claims import Claim
import gates, render, dispatcher, hooks

ROOT = os.path.join(os.path.dirname(__file__), "..")
SHADOW_OUT = os.path.join(ROOT, "shadow", "packets")
LIVE_OUT = os.path.join(ROOT, "queue", "packets")
OUT = SHADOW_OUT
PUBLISHED_HISTORY = os.path.join(ROOT, "published", "history.jsonl")


def history():
    caps = []
    for d in (SHADOW_OUT, LIVE_OUT):
        for f in glob.glob(os.path.join(d, "*.json")):
            caps.append(json.load(open(f))["caption"])
    if os.path.exists(PUBLISHED_HISTORY):
        for line in open(PUBLISHED_HISTORY):
            if line.strip():
                caps.append(json.loads(line)["caption"])
    return caps


def build(draft_path, live=False):
    global OUT
    OUT = LIVE_OUT if live else SHADOW_OUT
    os.makedirs(OUT, exist_ok=True)
    d = json.load(open(draft_path))
    hist = history()
    report = []
    for p in d["posts"]:
        p["claims"] = [Claim(**c) for c in p["claims"]]
        p["id"] = p["slot_id"].replace(":", "")
        img, _ = render.render(p, OUT)
        p["image"] = os.path.relpath(img, ROOT)
        p["rendered_from_claims"] = True
        p["just_in"] = hooks.has_just_in(p["caption"])
        age = hooks.source_age_h(p.get("released_at"), hooks.slot_time(p["slot_id"]))
        p["source_age_h"] = round(age, 2) if age is not None else 99
        p["card_text"] = " ".join([p["headline"], p["big"], p["label"], p["meaning"]])
        g = gates.run_all(p, hist)
        packet = {k: v for k, v in p.items() if k != "claims"}
        packet["claims"] = [c.__dict__ for c in p["claims"]]
        packet["gates"] = g
        packet["status"] = "VALIDATED" if g["publish"] else "REJECTED"
        packet["content_hash"] = dispatcher.content_hash(packet)
        json.dump(packet, open(os.path.join(OUT, p["id"] + ".json"), "w"), indent=1, default=str)
        hist.append(p["caption"])
        report.append((p["slot_id"], packet["status"], {k: v for k, v in g.items() if v not in ("PASS", True)}))
    return report


if __name__ == "__main__":
    live = "--live" in sys.argv
    for row in build(sys.argv[1], live=live):
        print(*row)
