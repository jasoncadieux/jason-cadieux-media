# Live daily producer (6 Facebook posts/day, America/Toronto)

Runs every morning before 07:20 ET. The GitHub publisher (.github/workflows/publish.yml) posts each
VALIDATED packet in queue/packets at its slot time. Anything not in the queue by its slot is simply not posted.

1. `cd engine && python3 -m pytest -q ../tests` — must pass, else BLOCKED (queue nothing).
2. Check ledger/state.json: if operating_state is not RUNNING, stop and report (paused by Jason).
3. Research today's US money + housing items. ONLY sources marked OPEN_DATA in registry/source_rights.json
   (BLS, Census, IRS, SSA). Fetch each fact this run (bls/irs/ssa need WebFetch, not curl). Keep evidence + URL + period.
4. Write `drafts/YYYY-MM-DD.json`: 6 posts, slots 07:30, 10:00, 12:30, 15:00, 17:30, 20:00 ET (only slots still in the
   future); 2 money, 2 housing, 1 Wallet Math explainer, 1 chart/story. Every number is a claim record; DERIVED values
   get `recompute`. Captions: plain, natural, human voice (no AI tells, no hype), English, end with "Source: ...".
   HOOK (2026-12-18, Jason): the caption's FIRST LINE is a short punchy hook (max ~12 words) that states the fact
   in plain words, e.g. "Eggs just got cheaper." / "Rent is still climbing faster than pay." It must be true from
   the claims; no ALL-CAPS, no fear bait, no fake urgency, no "you won't believe". Then the rest of the caption.
   Never start a morning-batch caption with "JUST IN" (the source is not < 6 h old at 07:30).
   Never repeat a topic already in published/history.jsonl or queue/packets from the last 7 days.
5. Independent check: re-read only the sources + draft and fill `verifier` per claim.
6. `python3 producer.py ../drafts/YYYY-MM-DD.json --live`. Only VALIDATED packets are published.
7. Append a line to shadow/LOG.md (date, validated/rejected, reasons), commit and push to main.
Rules: no stock/crypto picks, no advice, no affiliate links, no third-party photos, no personal data, no secrets.

## Fresh-release pass ("JUST IN", weekdays 08:43 ET, second daily run of the producer task — 2026-12-18, Jason)
"JUST IN:" may open a caption ONLY when the source was released less than 6 hours before the post goes out (spec G8).
1. Check whether an OPEN_DATA source in registry/source_rights.json released new data TODAY at 08:30 ET
   (BLS CPI news release, BLS Employment Situation). Use the agency's release schedule page via WebFetch. None → stop: "DONE — no fresh release today".
2. If published/log.jsonl already has today's 10:00 slot, stop.
3. Fetch the release, build ONE post for today's 10:00 slot (same rules as above, claims + verifier). Caption starts
   "JUST IN: " followed by the hook. Set `"released_at": "<YYYY-MM-DD>T08:30:00-05:00"` (the official release time).
4. Write drafts/YYYY-MM-DD-fresh.json with that one post and run `python3 producer.py ../drafts/YYYY-MM-DD-fresh.json --live`.
   It replaces the morning 10:00 packet. If it is REJECTED, restore the morning packet (git checkout queue/packets/<slot>.*).
5. Commit + push before 09:55 ET. The publisher strips "JUST IN" automatically if the release is 6 h or older at post time.
