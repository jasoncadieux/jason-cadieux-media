# Shadow-run runbook (one producer run = one day's 6 posts)

Nothing is published. Output goes to shadow/ only. Operating state stays RECOVERY until launch.

1. `cd engine && python3 -m pytest -q ../tests` — must pass, otherwise stop and report BLOCKED.
2. Research today's US money + housing items. Use ONLY sources marked OPEN_DATA in registry/source_rights.json
   (BLS, Census, IRS, SSA for now). Fetch each fact this run; keep the exact evidence snippet + URL + period.
3. Write `drafts/YYYY-MM-DD.json` with 6 posts (slots 07:30, 10:00, 12:30, 15:00, 17:30, 20:00 ET; 2 money, 2 housing,
   1 Wallet Math explainer, 1 chart/story; questions on <= 2 posts). Every number is a claim record.
   Wallet Math values are DERIVED with `recompute` entries. Mortgage payments need the generated disclaimer in `note`.
4. Independent check: re-read only the sources + draft and fill `verifier` per claim (PASS only if value, period, unit,
   direction and monthly-vs-annual all match; misleading context = FAIL).
5. `python3 producer.py ../drafts/YYYY-MM-DD.json` — packets land in shadow/packets with gate results.
6. Append a line to shadow/LOG.md: date, validated/rejected counts, rejection reasons. Commit and push.
7. Report DONE / PARTIAL / BLOCKED.

Rules: no stock/crypto picks, no advice, no affiliate links, no third-party photos, no personal data in the repo.
