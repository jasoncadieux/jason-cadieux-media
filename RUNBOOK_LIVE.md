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
   Never repeat a topic already in published/history.jsonl or queue/packets from the last 7 days.
5. Independent check: re-read only the sources + draft and fill `verifier` per claim.
6. `python3 producer.py ../drafts/YYYY-MM-DD.json --live`. Only VALIDATED packets are published.
7. Append a line to shadow/LOG.md (date, validated/rejected, reasons), commit and push to main.
Rules: no stock/crypto picks, no advice, no affiliate links, no third-party photos, no personal data, no secrets.
