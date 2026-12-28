"""One-time owner exception (Jason, 2026-12-28): one photo post on the Jason Cadieux Page.
Not part of the daily pipeline: no packet, no gates claimed, Facebook only. Reuses MetaGraphPublisher,
so it is still refused unless PUBLISH_ENABLED=1 and the ledger is RUNNING. Never retries."""
import os, sys, json, uuid, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine"))
from meta_publisher import MetaGraphPublisher, GRAPH


def upload_jpeg(path, token, fields, file_path, opener=urllib.request.urlopen):
    b = "----jc" + uuid.uuid4().hex
    body = b"".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\nContent-Type: text/plain; charset=UTF-8\r\n\r\n{v}\r\n'.encode()
                    for k, v in fields.items())
    body += (f'--{b}\r\nContent-Disposition: form-data; name="source"; filename="photo.jpg"\r\n'
             "Content-Type: image/jpeg\r\n\r\n").encode() + open(file_path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(f"{GRAPH}/{path}", data=body, method="POST", headers={
        "Authorization": f"Bearer {token}", "Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        with opener(req, timeout=90) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Graph upload failed: HTTP {e.code} {e.read().decode(errors='replace')[:300]}") from None


def main(pub=None):
    caption = open(os.path.join(HERE, "caption.txt"), encoding="utf-8").read().strip()
    pub = pub or MetaGraphPublisher(upload=upload_jpeg)
    recent = pub.http("GET", f"{pub.page_id}/posts", pub.page_token(), {"fields": "id,message,attachments{media_type}", "limit": "10"})
    for p in recent.get("data", []):
        if p.get("message", "").strip() == caption:
            print("ALREADY_POSTED", p["id"]); return p["id"]
    pid = pub.publish({"caption": caption, "image_file": os.path.join(HERE, "photo.jpg")})
    print("POSTED", pid)
    chk = pub.http("GET", pid, pub.page_token(), {"fields": "id,permalink_url,is_published,created_time,message,attachments{media_type}"})
    print("CHECK", json.dumps({**chk, "message_exact": chk.get("message", "").strip() == caption, "message": "..."}))
    return pid


if __name__ == "__main__":
    main()
