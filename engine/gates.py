"""Mandatory gates G1-G8. Only unanimous PASS publishes; UNKNOWN = FAIL (spec 6.3)."""
import json, re, os, datetime as dt
from claims import g1
import wallet

HERE = os.path.dirname(__file__)
REGISTRY = os.path.join(HERE, "..", "registry", "source_rights.json")

BANNED = [r"\bbuy now\b", r"\bsell now\b", r"\brefinance now\b", r"\bguarantee[ds]?\b", r"\brisk[- ]free\b",
          r"\bstimulus check\b", r"\byou should (buy|sell|invest)\b", r"\b(stock|crypto|etf) pick", r"\bact fast\b",
          r"\bdon'?t miss\b", r"\bsecret\b"]
PROMO_DISCLOSURES = ("Ad: We may earn a commission", "Our paid product:", "Paid partnership with")
MORTGAGE_TRIGGER = re.compile(r"(per month|/month|/mo\b|monthly).{0,80}(principal|interest|loan)|(loan|mortgage).{0,80}(/month|per month)", re.I)
DISCLAIMER = re.compile(r"Illustrative US\$[\d,]+ loan.*\d+-year fixed at [\d.]+%.*principal and interest only.*Not a lender quote", re.I | re.S)


def _rights():
    with open(REGISTRY) as f:
        return {r["id"]: r for r in json.load(f)["records"]}


def G1(post):
    res = [g1(c) for c in post["claims"]]
    return "PASS" if res and all(r == "PASS" for r in res) else ("FAIL" if "FAIL" in res else "UNKNOWN")


def G2(post):
    # independent verifier verdicts are attached by the producer's second model call
    v = post.get("verifier", {})
    if not v:
        return "UNKNOWN"
    return "PASS" if all(x == "PASS" for x in v.values()) and set(v) == {c.id for c in post["claims"]} else "FAIL"


def G3(post):
    try:
        wallet._tests()
    except AssertionError:
        return "FAIL"
    for chk in post.get("recompute", []):
        fn = getattr(wallet, chk["fn"])
        if round(fn(*chk["args"]), 2) != round(chk["expect"], 2):
            return "FAIL"
    return "PASS"


def G4(post):
    # card text must be produced from the same fields as the caption claims (renderer guarantees this);
    # OCR check added when tesseract is available on the runner
    return "PASS" if post.get("rendered_from_claims") else "UNKNOWN"


def G5(post):
    text = " ".join([post["caption"], post.get("first_comment", ""), post.get("card_text", "")])
    if any(re.search(p, text, re.I) for p in BANNED):
        return "FAIL"
    if MORTGAGE_TRIGGER.search(text) and not DISCLAIMER.search(post.get("note", "") + " " + text):
        return "FAIL"
    if post.get("type") == "PROMOTIONAL" and not post["caption"].startswith(PROMO_DISCLOSURES):
        return "FAIL"
    if post.get("type") != "PROMOTIONAL" and re.search(r"affiliate|ref=|utm_source=partner", text, re.I):
        return "FAIL"
    return "PASS"


def G6(post, history, hi=0.92, mid=0.85):
    def toks(s):
        return set(re.findall(r"[a-z0-9.%$]+", s.lower()))
    a = toks(post["caption"])
    best = 0.0
    for h in history:
        b = toks(h)
        if a and b:
            best = max(best, len(a & b) / len(a | b))
    if best >= hi and not post.get("new_development"):
        return "FAIL"
    if best >= mid and not post.get("novelty_checked"):
        return "UNKNOWN"
    return "PASS" if post.get("originality_element") else "UNKNOWN"


def G7(post):
    reg = _rights()
    for c in post["claims"]:
        if c.type != "SOURCED":
            continue
        r = reg.get(c.source_id)
        if not r:
            return "FAIL"
        use = "chart" if post.get("chart_source") == c.source_id else "factual_sentence"
        if r["class"] == "OPEN_DATA":
            continue
        if r["class"] == "FACT_ONLY" and use == "factual_sentence" and use in r.get("uses", []):
            continue
        return "FAIL" if r["class"] in ("PROHIBITED", "INTERNAL_ONLY") else "UNKNOWN"
    return "PASS"


def G8(post, now=None, max_age_h=72):
    now = now or dt.datetime.now(dt.timezone.utc)
    for c in post["claims"]:
        if c.type == "SOURCED":
            age = (now - dt.datetime.fromisoformat(c.fetched_at)).total_seconds() / 3600
            if age > max_age_h:
                return "FAIL"
    if post.get("just_in") and post.get("source_age_h", 99) >= 6:
        return "FAIL"
    return "PASS"


def run_all(post, history=()):
    r = {"G1": G1(post), "G2": G2(post), "G3": G3(post), "G4": G4(post),
         "G5": G5(post), "G6": G6(post, history), "G7": G7(post), "G8": G8(post)}
    r["publish"] = all(v == "PASS" for v in r.values())
    return r
