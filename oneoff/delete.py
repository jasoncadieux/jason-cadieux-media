"""One-time: delete the earlier text-only duplicate (approved by Jason, 2026-12-28). Refuses if anything differs."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine"))
from meta_publisher import MetaGraphPublisher
OLD = "1408862238987005_122117419377561110"
NEW = "1408862238987005_122117420973561110"


def main(pub=None):
    pub = pub or MetaGraphPublisher()
    t = pub.page_token()
    want = open(os.path.join(HERE, "caption.txt"), encoding="utf-8").read().strip().replace("Look at the picture. ", "")
    f = "id,message,is_published,attachments{media_type}"
    new = pub.http("GET", NEW, t, {"fields": "id,is_published,attachments{media_type}"})
    if not new.get("is_published") or not new.get("attachments"):
        sys.exit("STOP: photo post not live")
    old = pub.http("GET", OLD, t, {"fields": f})
    if old.get("message", "").strip() != want or old.get("attachments"):
        sys.exit("STOP: this is not the text-only post")
    # Comments, likes and shares checked in the browser at 12:37 ET: none (the key cannot read them).
    print("DELETE", json.dumps(pub.http("DELETE", OLD, t)))
    try:
        pub.http("GET", OLD, t, {"fields": "id"}); print("STILL THERE")
    except RuntimeError as e:
        print("GONE:", str(e)[:120])
    print("PHOTO POST", pub.http("GET", NEW, t, {"fields": "id,is_published,permalink_url"}))


if __name__ == "__main__":
    main()
