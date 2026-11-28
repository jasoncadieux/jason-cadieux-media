import json, html
posts = json.load(open("../samples/posts.json"))
slots = ["Mon 07:30", "Mon 10:00", "Mon 12:30", "Mon 15:00", "Mon 17:30", "Mon 20:00", "Tue 07:30", "Tue 10:00", "Tue 12:30", "Tue 15:00"]
def esc(s): return html.escape(s, quote=True)
items = []
for i, p in enumerate(posts):
    cap = "".join(f"<p>{esc(par)}</p>" for par in p["caption"].split("\n\n"))
    q = '<span class="pill">Question</span>' if p["question"] else ""
    items.append(f'''<article class="post" id="{p['id'].lower()}">
  <header><div class="av">P&amp;P</div><div><b>Paycheck &amp; Property</b><small>{esc(slots[i])} ET &middot; {esc(p['tag'].title())} {q}</small></div><span class="n">{i+1}/10</span></header>
  <div class="cap">{cap}</div>
  <img src="cards/{p['id']}.png" alt="{esc(p['headline'])}: {esc(p['big'])}. {esc(p['meaning'])}" width="1080" height="1350" loading="lazy">
  <div class="fc"><span>First comment</span>{esc(p['first_comment'])}</div>
</article>''')
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Paycheck & Property samples</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap" rel="stylesheet">
<style>
/* VOICE: calm, newsroom-precise review sheet
   IDEA: the brand's own Facebook feed, as it will look
   PICTURE: the rendered cards themselves, full width
   COLOUR and TYPE: brand navy ground, white posts, Inter
   LAYOUT: one 560px feed column, summary band on top */
:root{{color-scheme:light dark;--bg:light-dark(#e9edf2,#0b1422);--card:light-dark(#fff,#132235);--ink:light-dark(#0d192b,#eef3f8);--mut:light-dark(#5b6b80,#9fb3c8);--line:light-dark(#dde3ea,#22354d);--acc:#f5a623}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.top{{background:#0d192b;color:#eef3f8;padding:clamp(24px,4vw,48px) max(5vw,16px)}}
.top .in{{max-width:560px;margin:auto}}
h1{{font-size:clamp(26px,5vw,38px);line-height:1.08;margin:0 0 10px;font-weight:800;text-wrap:balance}}
.top p{{margin:0 0 14px;color:#b8c7d8;max-width:60ch}}
.stats{{display:flex;flex-wrap:wrap;gap:8px}}
.stats span{{border:1px solid #2c4562;border-radius:20px;padding:4px 12px;font-size:14px;color:#dbe5ef}}
.feed{{max-width:560px;margin:0 auto;padding:20px 12px 60px;display:grid;gap:18px}}
.post{{background:var(--card);border-radius:14px;overflow:hidden;border:1px solid var(--line)}}
.post header{{display:flex;align-items:center;gap:10px;padding:12px 14px}}
.av{{width:42px;height:42px;border-radius:50%;background:#0d192b;color:var(--acc);display:grid;place-items:center;font-weight:800;font-size:13px;flex:none}}
.post header b{{display:block;font-size:15px}}
.post header small{{color:var(--mut);font-size:13px}}
.n{{margin-left:auto;color:var(--mut);font-size:13px;white-space:nowrap}}
.pill{{background:#f472b6;color:#fff;border-radius:10px;padding:1px 7px;font-size:12px;margin-left:4px}}
.cap{{padding:0 14px 10px;font-size:15px}}
.cap p{{margin:0 0 8px}}
.post img{{display:block;width:100%;height:auto;background:#0d192b}}
.fc{{padding:12px 14px;font-size:14px;color:var(--mut);border-top:1px solid var(--line);overflow-wrap:anywhere}}
.fc span{{display:block;font-weight:600;color:var(--ink);font-size:13px;margin-bottom:2px}}
.note{{max-width:560px;margin:0 auto;padding:0 16px 40px;color:var(--mut);font-size:14px}}
</style></head><body>
<section class="top"><div class="in">
<h1>Paycheck &amp; Property: first 10 sample posts</h1>
<p>Draft for your review. Every number was checked against its source and every payment figure computed by tested code. Nothing has been posted.</p>
<div class="stats"><span>Data as of Nov 25, 2026</span><span>6 housing &middot; 4 money</span><span>3 of 10 end with a question</span><span>Cards rendered by code</span></div>
</div></section>
<main class="feed">
{''.join(items)}
</main>
<p class="note">Sample batch. Housing posts that cite Freddie Mac, NAR or Realtor.com will publish only after a rights check on those sources, as required by the reviewed spec.</p>
</body></html>'''
open("../samples/index.html", "w").write(page)
print(len(page))
