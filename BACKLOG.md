# Build plan (from spec v4)

## Phase 0 — setup (Jason / Claude)
- [x] Private repo
- [x] Facebook Page "Jason Cadieux" owned by the 9521-9846 Québec inc portfolio (2026-12-10); Jason's personal profile has full access
- [x] Instagram @jasoncadieuxofficial linked to the Page and owned by the Québec inc portfolio (2026-12-10); Threads still open
- [x] Publishing route: Meta app "Jason Cadieux Publisher" + system user "Jason Cadieux Publisher bot"; never-expiring key in GitHub secret META_PAGE_TOKEN (Facebook Page scopes only; Instagram use case still to add)
- [ ] Newsletter provider (API test: create + send + suppression) — Buttondown / Kit / beehiiv
- [ ] Gumroad (or alt MoR) + Québec French-terms checkout test
- [ ] Monthly cash limit approved by Jason (default $0)
- [ ] Privacy pack (policy FR/EN, processor inventory, incident register)

## Phase 1 — editorial engine
- [x] Wallet Math library + unit tests
- [x] Card renderer (1080x1350) + sample batch
- [ ] Claim records (SOURCED/DERIVED/HYPOTHETICAL) + gates G1–G8
- [ ] Source-rights review per dataset (registry/source_rights.json)
- [ ] Originality gate (fingerprint, similarity 0.92/0.85, masked perceptual hash), calibrate on 100 labeled pairs
- [ ] Evergreen buffer (56 posts) + release calendar fetcher

## Phase 2 — publishing engine
- [ ] Dispatcher (deterministic, 5-min scheduler, concurrency 1, authz CAS ref, attempt fencing, AMBIGUOUS handling)
- [ ] R4-01 authorization matrix + content-only producer repo
- [ ] Release timeline (−20 verify, −15 fallback, −10 final, publish slot..+20, verify +10)
- [ ] Watchdog on separate scheduler; corrections lifecycle; source-change monitor

## Phase 3 — qualification
- [ ] 55 acceptance tests + R2/R3/R4 regression tests
- [ ] 17-day shadow run (>=100/102 qualified, zero material errors)
- [ ] End-to-end tests on test accounts + owner-approved public canary

## Go-live
- 2026-12-10: Jason authorized automatic Facebook publishing at 6 posts/day ("switch on now") before every launch gate below was met. Publisher = .github/workflows/publish.yml (every 10 min, window slot..+20 min). Kill switch: set ledger/state.json operating_state to PAUSE_REQUESTED or delete secret META_PAGE_TOKEN.

## Launch gates (all required)
R4-01 done · all tests pass · shadow run passed · zero material errors · zero duplicates/unauthorized writes · canary passed · rights/privacy/checkout verified · pause+reconcile demonstrated · budget approved and Jason authorizes go-live

## Pending design changes (need ChatGPT review ≥95 before adoption)
- [ ] CR-01 (Jason, 2026-11-29): launch cadence 12-15 Facebook posts/day (spec v4 starts at 6 and ramps on evidence). Needs: gate/verifier capacity for ~15 items/day, G6 similarity at higher volume, release windows for 15 slots, shadow-run target rescaled. Review in Québec inc ChatGPT workspace (Extra High) before launch.
