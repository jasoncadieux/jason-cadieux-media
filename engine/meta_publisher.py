"""MetaGraphPublisher (spec A1/B2 backend) and a read-only health check.

Safety:
- The token comes only from the environment (GitHub Actions secret META_PAGE_TOKEN). It is never
  printed, logged, written to disk or put in a URL query string (sent in the POST body / header).
- Live publishing is refused unless BOTH the env flag PUBLISH_ENABLED=1 is set AND the ledger
  operating_state is RUNNING. Until launch gates pass, the dispatcher keeps using ShadowPublisher.
"""
import json, os, urllib.request, urllib.parse
import ledger

GRAPH = "https://graph.facebook.com/v21.0"
DEFAULT_PAGE_ID = "1408862238987005"  # Jason Cadieux Page (asset id in the Québec inc portfolio)


class PublishRefused(Exception):
    pass


def _http(method, path, token, params=None, opener=urllib.request.urlopen):
    url = f"{GRAPH}/{path}"
    data = None
    params = dict(params or {})
    if method == "GET":
        if params:
            url += "?" + urllib.parse.urlencode(params)
    else:
        data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Authorization": f"Bearer {token}"})
    try:
        with opener(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            err = json.loads(body).get("error", {})
            msg = f"{err.get('type')} {err.get('code')}: {err.get('message')}"
        except Exception:
            msg = body[:200]
        raise RuntimeError(f"Graph {method} {path.split('?')[0]} failed: HTTP {e.code} {msg}") from None


def _upload(path, token, fields, file_path, opener=urllib.request.urlopen):
    """multipart/form-data POST (photo upload). Token goes in the Authorization header only."""
    import uuid as _uuid
    boundary = "----jc" + _uuid.uuid4().hex
    body = b""
    for k, v in fields.items():
        body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n").encode()
    with open(file_path, "rb") as f:
        data = f.read()
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"source\"; filename=\"card.png\"\r\n"
             "Content-Type: image/png\r\n\r\n").encode() + data + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(f"{GRAPH}/{path}", data=body, method="POST", headers={
        "Authorization": f"Bearer {token}", "Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with opener(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Graph upload {path} failed: HTTP {e.code} {e.read().decode(errors='replace')[:200]}") from None


class MetaGraphPublisher:
    def __init__(self, token=None, page_id=None, http=_http, upload=_upload):
        self.token = token or os.environ.get("META_PAGE_TOKEN", "")
        self.page_id = page_id or os.environ.get("META_PAGE_ID", DEFAULT_PAGE_ID)
        self.http = http
        self.upload = upload
        self._page_token = None
        if not self.token:
            raise PublishRefused("META_PAGE_TOKEN missing")

    def page_token(self):
        if not self._page_token:
            r = self.http("GET", self.page_id, self.token, {"fields": "access_token"})
            self._page_token = r.get("access_token") or self.token
        return self._page_token

    def healthcheck(self):
        """Read-only: confirms the key can see the Page and which permissions it holds. Posts nothing."""
        page = self.http("GET", self.page_id, self.page_token(), {"fields": "id,name,followers_count"})
        perms = self.http("GET", "me/permissions", self.token)
        granted = sorted(p["permission"] for p in perms.get("data", []) if p.get("status") == "granted")
        ig = None
        try:
            ig = self.instagram_id()
        except Exception:
            pass
        return {"instagram_id": ig, "can_post_instagram": bool(ig) and "instagram_content_publish" in granted,
                "page_id": page.get("id"), "page_name": page.get("name"),
                "followers": page.get("followers_count"), "permissions": granted,
                "can_post": "pages_manage_posts" in granted}

    def _live_allowed(self):
        st = ledger.load()
        return os.environ.get("PUBLISH_ENABLED") == "1" and st.get("operating_state") == "RUNNING"

    def publish(self, packet):
        if not self._live_allowed():
            raise PublishRefused("live publishing disabled (needs PUBLISH_ENABLED=1 and ledger RUNNING)")
        params = {"message": packet["caption"]}
        if packet.get("image_file"):
            r = self.upload(f"{self.page_id}/photos", self.page_token(), params, packet["image_file"])
            return r.get("post_id") or r.get("id")
        if packet.get("image_url"):
            params["url"] = packet["image_url"]
            r = self.http("POST", f"{self.page_id}/photos", self.page_token(), params)
            return r.get("post_id") or r.get("id")
        r = self.http("POST", f"{self.page_id}/feed", self.page_token(), params)
        return r.get("id")

    def instagram_id(self):
        r = self.http("GET", self.page_id, self.page_token(), {"fields": "instagram_business_account"})
        ig = (r.get("instagram_business_account") or {}).get("id")
        if not ig:
            raise RuntimeError("no Instagram business account linked to the Page")
        return ig

    def publish_instagram(self, packet, wait=None):
        """IG needs a public image URL: upload the card to the Page as an UNPUBLISHED photo, read its CDN URL,
        then create + publish the IG media container."""
        import time
        wait = wait or time.sleep
        if not self._live_allowed():
            raise PublishRefused("live publishing disabled (needs PUBLISH_ENABLED=1 and ledger RUNNING)")
        if not packet.get("image_file"):
            raise PublishRefused("Instagram needs an image")
        ig = self.instagram_id()
        ph = self.upload(f"{self.page_id}/photos", self.page_token(), {"published": "false"}, packet["image_file"])
        imgs = self.http("GET", ph["id"], self.page_token(), {"fields": "images"}).get("images", [])
        if not imgs:
            raise RuntimeError("could not read the uploaded image URL")
        url = max(imgs, key=lambda i: i.get("width", 0))["source"]
        c = self.http("POST", f"{ig}/media", self.token, {"image_url": url, "caption": packet["caption"]})
        for _ in range(12):
            st = self.http("GET", c["id"], self.token, {"fields": "status_code"}).get("status_code")
            if st == "FINISHED":
                break
            if st == "ERROR":
                raise RuntimeError("Instagram rejected the media container")
            wait(5)
        r = self.http("POST", f"{ig}/media_publish", self.token, {"creation_id": c["id"]})
        return r.get("id")


if __name__ == "__main__":
    pub = MetaGraphPublisher()
    print(json.dumps(pub.healthcheck(), indent=1))
