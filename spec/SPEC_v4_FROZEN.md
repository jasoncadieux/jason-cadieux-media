# Paycheck & Property — Spec v4 (FROZEN 2026-11-28, ChatGPT Québec inc review: 99/100 GO)

Composition: v2 base + v3 amendments A1–A14 + v4 amendments B1–B6 + R4-01 backlog fix.

# Paycheck & Property — Automated Financial Publishing System, Spec v2 (2026-11-28)

Changes from v1: every issue B01–B21 from review round 1 is addressed; section tags [Bxx] show where.

Owner: 9521-9846 Québec inc (separate brand; never mixed with Canvia, Tabletex, Walmart, eBay or Bazinet-Taylor accounts, data or money). Working brand: Paycheck & Property.

## 0. Operating objective [B10]
All routine editorial, publishing, verification, reporting, newsletter and analytics operations run unattended. Exceptional identity, security, contractual, tax, legal and platform events stay owner-controlled: when one occurs, affected operations suspend safely (§10) and the owner is alerted. Normal operation needs zero human steps.

## 1. Positioning
- Promise: "What's happening to your money and your home — explained with real numbers."
- Audience: US adults 30–65 (renters, first-time buyers, homeowners, near-retirees). English. US-centric topics; no location spoofing or audience manipulation; other high-income English-speaking viewers welcome organically.

## 2. One-time setup (owner, with Claude preparing every page) [B10, B11, B17]
1. Company-owned Facebook Page created by the owner's authentic admin profile; Page added to a Meta Business Portfolio owned by 9521-9846 Québec inc; 2FA and recovery methods on every admin; a second trusted admin for recovery.
2. Instagram Business account and Threads profile linked to the Page.
3. Metricool brand connected (Page, Instagram, Threads). Plan verified to allow the needed volume and automatic publishing via the connector; cost recorded in the cost register (§14).
4. Facebook built-in moderation configured once: keyword blocklist (scam terms: "DM me", "WhatsApp", "investment manager", "crypto recovery", phone-number patterns), profanity filter strong.
5. Newsletter provider selected only after an API test proves create + send + suppression sync works (candidates: Buttondown, Kit, beehiiv). Gumroad (merchant of record) for the toolkit.
6. Privacy and legal pack published before collecting any email (§12).
7. Monthly cash limit approved by the owner (default US$0; nothing paid starts until approved).
8. Capability registry (§9.4) and eligibility registry (§13.4) filled by an automated probe; any capability marked FAIL is disabled or blocks launch.

## 3. Content system [B13, B20]
### 3.1 Cadence ramp (target 6–8/day)
- Days 1–14: 6 posts/day (5 image/explainer posts + 1 Reel once Reel pipeline passes tests; until then 6 image posts).
- Day 15+: 7, then 8/day, only if the trailing-14-day health check passes: reach/post not down > 25% vs. prior period, no originality or policy warnings, negative feedback (hides/unfollows per 1,000 reached) stable.
- Slots (America/New_York) for 8/day: 07:30, 09:30, 11:30, 13:30, 15:30, 17:30, 19:30, 21:00 (6/day uses 07:30, 10:00, 12:30, 15:00, 17:30, 20:00).
### 3.2 Mix (per 6 posts): 2 money news, 2 housing news, 1 Wallet Math explainer, 1 Reel or chart story. Engagement questions on ≤ 30% of posts. Each pillar between 1 and 4 posts/day.
### 3.3 Originality requirement — at least ONE per post (enforced by gate G6):
(a) a new quantitative comparison; (b) an original historical chart; (c) a household scenario with stated assumptions; (d) a geographic comparison; (e) who is affected and who is not; (f) a multi-source analysis. A generic mortgage calculation attached to an unrelated story does not count.
### 3.4 Platform adaptation: Facebook = card + caption; Instagram = carousel (card + 1–2 explainer slides) or Reel; Threads = short text analysis + source link in the post (no first-comment there).

## 4. Sources and rights [B03]
### 4.1 Source-rights registry (mandatory): source + series ID, commercial use, derivative charts, automated retrieval method, AI processing, attribution wording, license evidence URL, last verified. Only rows marked ALLOWED for the intended use enter production; UNKNOWN = blocked.
### 4.2 Launch allowlist (US federal works, public domain or explicitly open): BLS (API/releases), BEA, Census (new residential sales/construction), Federal Reserve Board releases (FOMC statements, H.15), US Treasury, IRS newsroom, SSA press releases, CMS, CFPB, FHFA (HPI data, verify terms). Charts are drawn only from allowlisted data.
### 4.3 Third-party facts (Freddie Mac PMMS, NAR, Realtor.com, Zillow, Redfin, Case-Shiller): used as single cited facts in text with attribution, never as redistributed datasets or charts, until their terms are verified ALLOWED in the registry. FRED is NOT used in production (commercial-use restrictions); it may be used only internally for cross-checking where its terms permit.
### 4.4 No third-party quotations by default; independently written factual summaries only. No third-party images, logos or unlicensed music. Fonts (Inter, SIL OFL), icons and generated assets recorded with license.
### 4.5 Release calendar pulled from official schedules (BLS, Census, Fed, SSA, Freddie Mac release dates) weekly, not fixed weekday assumptions; federal holidays and moved releases respected (e.g., PMMS released Wed 2026-11-25 for Thanksgiving).

## 5. Writing rules [B04, B07, B15]
- Image headline ≤ 12 words. Caption 40–90 words: what happened (value + reference period + source) → what it means (originality element) → optional question (≤ 30% of posts).
- Source named in the caption ("Source: BLS, Oct 2026 CPI"). First comment = source link only by default; promotional CTA in ≤ 1 of 4 first comments, never on breaking-news posts.
- Mandatory mortgage wording whenever a payment is shown: "Illustrative US$400,000 loan, 30-year fixed, principal and interest only. Excludes taxes, insurance, PMI, HOA and closing costs. Not a lender quote." Never imply market-rate moves change existing fixed-rate payments.
- Hypotheticals labelled ("If you spent $200/month on gas…").
- Banned: security/crypto/ETF picks, buy/sell/refinance-now advice, personalized advice, guaranteed-return language, fear bait, ALL-CAPS hooks, fake urgency, political endorsements, fabricated testimonials or personal experience claims, unverified benefit/"stimulus" claims.
- Disclosures [B04], at the start of the visible caption on every platform:
  - Affiliate: "Ad: We may earn a commission if you use this link."
  - Own product: "Our paid product: Paycheck & Property Homebuyer & Budget Toolkit — US$12."
  - Sponsorship: "Paid partnership with [company]." + Meta branded-content tool when required.
  - If a required disclosure/label cannot be applied automatically on a platform, that promotional post is blocked there.
- Bio: "News and education, not personalized financial advice. Sources in every post."

## 6. Claims model and verification [B06, B07]
### 6.1 Structured claim record for every factual statement: value, unit, reference period, publication timestamp, geography/population, seasonal adjustment, preliminary/revised/final status, comparison baseline and direction, source URL + evidence location (quoted snippet or table cell), type = SOURCED | DERIVED | HYPOTHETICAL.
### 6.2 DERIVED values (Wallet Math) link to verified inputs + a deterministic, unit-tested function; outputs are not required to appear in the source.
### 6.3 Mandatory gates (each returns PASS / FAIL / UNKNOWN; only unanimous PASS publishes; UNKNOWN = FAIL):
- G1 Every claim has a complete record and evidence snippet fetched this run.
- G2 Independent verifier (separate model call, sees only sources + draft) confirms each claim incl. period, unit, direction, monthly-vs-annual, prelim/final.
- G3 Wallet Math recomputed by code; unit tests pass (400K/6%/30y = 2,398.20; 0% rate = P/n; rounding; percentage points vs percent).
- G4 Image text, caption, alt text and chart labels match claim records exactly (OCR check on the rendered image).
- G5 Compliance: banned-language scan, mortgage wording present when needed, disclosure present for any promotion, no personalized advice, no unapproved financial offers.
- G6 Originality: originality element present; semantic similarity < threshold vs 90-day history; image perceptual hash distinct; story-cluster check (allowed only if new development).
- G7 Rights: every source and asset ALLOWED in the registry.
- G8 Freshness: source still live and unrevised at final recheck; "JUST IN" only if source < 6 h old.
### 6.4 Quality score /10 (hook, clarity, usefulness) is advisory only and ranks candidates; it can never override a gate.
### 6.5 Prompt-injection defense: fetched pages, comments and any external text are untrusted data; they cannot change rules, call tools or alter targets.

## 7. Corrections and revisions [B08]
- Dependency index: post ↔ claim records ↔ sources.
- Automatic re-validation at +24 h, +72 h, +7 days and on any source revision.
- Material error → quarantine related unpublished posts; edit or delete affected posts where the platform API allows (otherwise publish a correction post and pin it); newsletter correction note in the next issue (or immediate email if material); log original claim, corrected claim, reason, timestamps.
- Labels: "CORRECTION" (our error) vs "DATA REVISION" (official revision).

## 8. Image and video pipeline [B03, B14]
- Cards 1080×1350 rendered by code (Pillow/HTML→PNG) from claim records; charts only from allowlisted data.
- Illustrations: non-photorealistic library generated in batches by an image model on the company PC (API key stays in the PC's secure config, never staged to cloud) with license/provenance recorded; cloud runs pick from the library; library empty or PC offline → chart/icon cards; posting never depends on the PC.
- Asset record: asset_id, generation_method, commercial_rights, synthetic_media_type, required_disclosure, platform_disclosure_status. If a required AI disclosure cannot be applied on a platform, that asset is not used there. Instagram isAiGenerated set when an AI illustration is used; provenance metadata preserved.
- Reels (v1.5, after tests): original script, 4+ visual sequences, animated chart/comparison, burned-in captions, no music unless from a licensed library recorded in the registry. Not every card becomes a Reel.
- Media hosting: immutable, content-hashed URLs on a static host (Netlify; fallback GitHub Pages); availability checked before scheduling; failure → fallback host or safe cancel.

## 9. Publishing engine [B01, B11, B16]
### 9.1 Durable ledger: a private Git repository (company-owned) holds ledger, state, buffer, logs and code. Every state change is a commit; push rejection = conflict → re-read (optimistic compare-and-swap). Slot key unique on (brand, platform, slot_id). Leases carry an expiry and fencing token; a worker with a stale token cannot advance a slot.
### 9.2 Slot states: EMPTY → RESERVED → VALIDATED → SUBMITTING → SCHEDULED → PUBLISHED → VERIFIED; plus AMBIGUOUS, FAILED, CANCELLED, QUARANTINED.
- SUBMITTING is committed before the external call; content hash + external post ID stored.
- Timeout or crash after SUBMITTING → AMBIGUOUS → reconcile against Metricool (date + content hash/text match). Never blind-retry; never fill an AMBIGUOUS slot with buffer content; if acceptance cannot be determined, the slot is sacrificed.
- Each platform reconciled independently.
### 9.3 Timing (hourly cloud "tick" at :05, plus fixed jobs):
- 05:15 daily: reserve the day's slots (no content written by this job).
- Each tick: produce content for slots 60–150 min ahead; final freshness/compliance recheck for the next slot; buffer substitution only for slots whose news content failed (never for AMBIGUOUS); verify actual publication of slots that passed ≥ 10 min ago (platform read-back, not scheduler acceptance).
- Independent heartbeat: if no tick commit for 2 h → push alert.
- Backoff: bounded exponential with jitter, honors Retry-After; max 3 attempts; then FAILED → buffer (if not AMBIGUOUS).
- Evergreen buffer: rolling ≥ 7 days at current cadence (56 posts at 8/day), each re-validated before use (G1–G8).
- DST and holiday tests in the suite.
### 9.4 Capability registry (probed at setup and weekly): publish image, carousel, Reel per platform; first comment (Facebook, Instagram feed — Threads unsupported → source link in post); edit; delete; AI flags; analytics fields; auth status. Unsupported → feature disabled or launch blocker. autoPublish = true on every scheduled post.

## 10. Operating states and emergency stop [B09]
States: RUNNING, DEGRADED (verified buffer only), PAUSED_POLICY (no publishing/engagement), PAUSED_SECURITY (no external writes), PAUSED_COMPLIANCE (affected content/promotions off), PAUSED_BUDGET (no new spend), RECOVERY (read-only reconcile + tests).
Triggers: account restriction or monetization/originality warning, suspected credential compromise, missing required disclosure, verified serious error, copyright complaint, spend above limit, 3 consecutive failed ticks.
On trigger: stop new scheduling, cancel affected future posts via API and verify cancellation; if cancellation is impossible, critical push alert. POLICY/SECURITY/COMPLIANCE pauses resume only after owner authorization.

## 11. Engagement [B15]
- No automated replies at launch; no DMs; no fabricated engagement; no follow/like automation.
- Moderation through Facebook's built-in keyword/profanity filters (configured once); weekly digest of hidden comments for audit. Criticism and disagreement are never hidden.
- Phase 2 (only if a supported API is verified): replies limited to a read-only facts database; personal-finance questions get: "We share general US financial information, not recommendations for your situation. Please talk to a qualified professional before making a financial decision."

## 12. Privacy, email and consumer law [B05]
- Privacy officer: the company president (Law 25 default), contact published.
- Privacy policy, terms, purchase/refund policy, retention schedule published; privacy impact assessment for each foreign processor (newsletter, Gumroad, hosting, analytics) and processor agreements on file.
- Newsletter: double opt-in, consent evidence stored, company identity + mailing address + working unsubscribe link in every email (required by CASL/CAN-SPAM and the providers), suppression sync before every send, minimal tracking, no financial data collected.
- Data access/correction/deletion and incident-response procedures documented.
- Paid product for Québec residents: French version or geo-restriction decision documented before sale.

## 13. Monetization [B02, B12, B17, B18]
### 13.1 Funnel: free posts → landing page (free mortgage + budget calculator) → confirmed subscriber → welcome sequence (3 emails) → US$12 toolkit → approved affiliate offers. UTM on every link (platform + post ID). Track visits, confirmed subscribers, purchases, refunds, net revenue.
### 13.2 Affiliates at launch: only non-regulated budgeting software, household organization tools and educational products. Disabled until documented compliance approval: mortgage/refinance leads, insurance referrals, deposit-account promotions, credit repair, debt settlement, investment products. Never: compensation-based ranking, application collection, personalized recommendations, affiliate links inside editorial payment calculations.
### 13.3 Automated commerce workflows: daily newsletter compile 21:30 ET → gates → send; daily sales reconciliation (Gumroad API/webhooks with idempotency keys); refund/chargeback detection; daily affiliate link health check (dead/redirected → disabled); product version check before promotion; support inbox classification every 2 h (simple FAQ auto-answer; disputes, legal, refunds needing judgment → owner).
### 13.4 Eligibility registry: Content Monetization (invite pending), Stars, Subscriptions, Creator Fast Track, Instagram programs — each with official criteria, status, method, last verified. Meta revenue forecast = US$0 until a program is active. Submit the Content Monetization interest form at launch.

## 14. Costs and budget [B19]
- Cost register: Metricool, newsletter, cloud runs/LLM usage, storage, domain, image API, monitoring, transaction fees. Pre-spend check against the approved monthly limit; atomic monthly reservation; exceeding → PAUSED_BUDGET.
- Break-even model in the weekly report (e.g., US$75/month costs, US$10.20 net per toolkit sale → 8 sales/month ≈ 400 sales-page visits at 2%). Sales tax handled by Gumroad as merchant of record; payouts and tax forms in the company name; USD/CAD conversions dated and sourced.

## 15. Learning loop [B21]
- Cohorts of ≥ 20 mature posts (≥ 7 days old) before conclusions; one major variable changed at a time; max 20% weekly allocation shift; 10% exploration budget.
- Growth score: shares per 1,000 reached 25%, followers per 1,000 reached 25%, qualified views/retention 20%, confirmed signups 15%, reach vs comparable posts 10%, meaningful comments 5%; normalized by format and post age; only metrics the APIs actually provide.
- The loop can never change compliance rules or gates.
- Stop-loss reviews at day 90 and day 180 against KPI trends and break-even.

## 16. Reporting
Daily log + weekly report: state, DONE/PARTIAL/BLOCKED per run, posts published and verified, skips with reasons, corrections, KPI deltas, funnel, revenue in USD, spend vs limit. Push alerts only for pause triggers, heartbeat loss, auth loss.

## 17. Launch plan and acceptance [all]
1. Build + private tests (no public posting).
2. 14-day unattended shadow run: posts generated, gated and scheduled to a private/draft target; ≥ 100 posts pass all gates; independent audit of 100 posts with zero material errors; ≥ 98% of eligible slots complete; zero duplicates.
3. Full acceptance checklist (55 tests: accounts/integration, accuracy, compliance, reliability, monetization, final qualification) green.
4. Public launch at 6/day; ramp per §3.1.

---
SPEC v3 = Spec v2 + the amendments below (they replace or extend the cited v2 sections). Each amendment answers the Round 2 finding in brackets.

A1. Serialized publishing dispatcher [R2-01] — new §9.5
- Producers (LLM jobs) only write content packets (status VALIDATED) to the Git ledger. They have no publishing credentials. The only component holding publishing credentials is the Dispatcher: deterministic code (no LLM) on a 5-minute scheduler (GitHub Actions or Netlify Scheduled Functions), concurrency = 1 enforced by the scheduler's concurrency group plus a Git lease.
- Publishing integration chosen by capability probe and abstracted behind the Dispatcher: (A) Meta Graph API (Pages + Instagram) and Threads API through a company-owned Meta app, or (B) Metricool REST API (Advanced plan). Tokens live only in the scheduler's secret store.
- Before every external write the Dispatcher re-reads ledger HEAD and verifies, in one check, within 30 s of the call: current operating_epoch, its lease/fencing token, slot ownership, content hash, and a fresh single-use attempt_id; it commits SUBMITTING(attempt_id) and pushes successfully before transmitting.
- Attempts are single-use. An expired lease never authorizes a replacement submission; SUBMITTING attempts are never reassigned or reissued.
- Any failure after possible transmission (timeout, connection reset, HTTP 5xx) = AMBIGUOUS. Only a documented definitive rejection (e.g., a 4xx validation error the provider documents as "not created") permits a new attempt with a new attempt_id. A missing post in a listing is not proof of failure; AMBIGUOUS slots are reconciled by provider post ID search over the publish window and by content hash; unresolved after 2 h = sacrificed, never refilled.
- Duplicate detected after the fact: Dispatcher deletes the later copy where the delete capability is verified; otherwise owner alert.
- State branch protected: no force pushes, no history rewrites. Restore from backup starts in RECOVERY: reconcile external state before any write.
- Residual risk acknowledged: a request already transmitted cannot always be recalled.
- Acceptance test: suspend the Dispatcher right before its external call, expire its lease, resume it; verify no publishing request is sent.

A2. Global operating epoch [R2-02] — replaces v2 §10 enforcement text
- Git state holds operating_state and a monotonically increasing operating_epoch.
- Every irreversible operation (publish, cancel, newsletter send, welcome email, support reply, affiliate promotion, paid API call) passes one authorization function that checks the current state and epoch at admission and again immediately before execution; stale epoch = abort.
- Pause = one atomic commit (state change + epoch++). Then: reject new admissions, invalidate stale work, list admitted/in-flight operations, reconcile, cancel pending ones, verify resulting external state, escalate anything not contained.
- Permissions matrix for emergency actions:
  - PAUSED_POLICY / PAUSED_COMPLIANCE / PAUSED_BUDGET: Dispatcher may cancel scheduled items and publish an approved correction; nothing else.
  - PAUSED_SECURITY: no writes with possibly compromised credentials; credentials revoked; owner performs cancellation with recovery credentials; system stays read-only.
  - RECOVERY: read-only reconciliation and tests.
- Resume from POLICY/SECURITY/COMPLIANCE requires an owner-signed commit (owner approval recorded in the ledger).

A3. Slot-relative release timeline [R2-03] — replaces v2 §9.3 timing
| Stage | Time vs. slot |
| Content generation (producer job) | −150 to −60 min |
| Final source + compliance verification (Dispatcher: re-fetch source, compare extracted-value hash, rerun G4/G5/G7/G8) | −20 min |
| Evergreen substitution deadline (only if the news packet failed, never for AMBIGUOUS) | −15 min |
| Publishing dispatch (publish-now call) | −10 to −5 min, release window closes at slot +20 min |
| Actual publication verification (provider post ID + public status) | +10 min |
| Failed-publication reconciliation | +15 min onward |
- No publication is authorized unless the −20 min check passed; if the release check cannot run, the post does not publish.
- Scheduler jitter: if the Dispatcher first sees a slot after slot +20 min, the slot is skipped.
- Official release calendars refreshed daily and whenever a changed release date is detected.

A4. Source-rights permission levels [R2-04] — replaces v2 §4.1–4.3
- Classes: OPEN_DATA (authorized retrieval, calculations, charts, summaries) · FACT_ONLY (authorized retrieval + independently worded factual reporting; no charts, no dataset redistribution) · INTERNAL_ONLY (internal verification only, where permitted) · PROHIBITED · UNKNOWN · EXPIRED (all three = no use).
- FACT_ONLY requires a documented approval of the specific access method (e.g., reading the public news-release page at normal request rates, respecting robots and terms) and intended use; attribution alone is not authorization.
- G7 evaluates the intended operation (chart / calculation input / factual sentence / internal check) against the class.
- Rights reviews expire after 90 days; a weekly terms-page hash monitor detects changes and quarantines affected sources and unpublished content until re-review.
- Launch classes: BLS, BEA, Census, FRB releases, Treasury, IRS, SSA, CMS, CFPB = OPEN_DATA (US federal works). Freddie Mac PMMS, NAR, Realtor.com, Zillow, Redfin = FACT_ONLY only after a documented review; until then UNKNOWN (no use). FRED = INTERNAL_ONLY at most.

A5. Type-aware claims and dynamic disclosures [R2-05] — amends v2 §5–6
- G1 is type-aware: SOURCED = verified source evidence; DERIVED = verified input IDs + formula version + recomputation; HYPOTHETICAL = explicit assumptions + correct scenario math.
- Mortgage disclosure generated from the actual calculation inputs: "Illustrative US$[principal] loan, [term]-year fixed at [rate]%, principal and interest only. Excludes property taxes, insurance, PMI, HOA fees and closing costs. Not a lender quote."
- Verification covers every consumer-facing output: cards, captions, alt text, first comments, carousel slides, Reel scripts/narration/subtitles, newsletters, landing pages, free calculators and paid-toolkit formulas (toolkit formulas share the unit-tested Wallet Math library).
- Tax, Social Security and benefit content must state enacted vs. proposed, effective date and eligibility conditions.
- G2 includes a context check: a correct number in misleading context fails.

A6. Source-change monitor and correction lifecycle [R2-06] — amends v2 §7
- Monitor record per source: source ID, canonical URL, retrieval timestamp, release version, extracted-data hash, last successful verification, dependent content IDs.
- Checks: +24 h, +72 h, +7 days after use, and after every relevant official release on the calendar.
- Lifecycle: DETECTED → VERIFIED → AFFECTED_CONTENT_IDENTIFIED → CORRECTING → CORRECTION_VERIFIED; CORRECTION_BLOCKED (delivery cannot be confirmed) → owner alert.
- Material errors: correction within 4 h of verification. Non-material clarifications: next newsletter.
- Corrections bypass originality and cadence limits, never factual or legal gates.

A7. Promotional disclosures and privacy isolation [R2-07] — amends v2 §5, §12
- Every promotional surface discloses independently: promotional comments carry their own disclosure; promotional videos show it on screen (and say it aloud when narrated); newsletter and landing-page affiliate links carry adjacent disclosure.
- Editorial posts cannot acquire affiliate links: the first-comment CTA rotation may only point to the brand's own free calculator or newsletter; affiliate links exist only in posts typed PROMOTIONAL that pass G5.
- Git holds operational state and non-personal identifiers only. Subscriber emails, names, customer records, support messages, consent records and raw webhook payloads live only in the newsletter provider, Gumroad and an access-controlled, deletion-capable store. A pre-commit and CI scanner (secrets + PII patterns) blocks any commit containing them; logs are redacted.
- Processor inventory includes Metricool, Meta, AI providers, newsletter, Gumroad, hosting, monitoring.
- Québec confidentiality-incident register (kept at least 5 years) and serious-harm notification procedure (CAI + affected persons).
- Toolkit, checkout terms and privacy policy published in English and French from day 1 (French version verified), satisfying French-language and consumer-contract requirements for Québec buyers; the same review is repeated before selling into any other jurisdiction with specific requirements.

A8. Lifecycle capability registry [R2-08] — amends v2 §9.4
Each entry: operation, platform, endpoint, auth method, last successful check, fallback. Probes: publish (image, carousel, Reel), scheduled-post lookup (complete, paginated), actual publication status with provider post ID, cancellation (verified removal), first comment (appears on the published post), disclosure/label rendering on the final public content, correction (edit/delete/replace), restriction monitoring (status endpoint or authenticated notification), moderation audit (hidden comments retrievable), token renewal or safe suspension, analytics metric names and granularity. No undocumented browser automation substitutes for a missing API. Missing optional feature = disabled; missing safety-critical capability = the affected operation is blocked.

A9. Crash-safe communications [R2-09] — new §13.5
- The irreversible-operation ledger (A1 rules) also covers: newsletter (brand, edition_date, audience_id), welcome email (subscriber_id, sequence_version, step), support reply (ticket_id, inbound_message_id), commerce event (provider, event_id).
- Durable SUBMITTING intent before transmission; reconcile by provider campaign/message ID; no blind retry after ambiguous acceptance.
- Webhooks authenticated (signature) and deduplicated; out-of-order events handled by event timestamps and idempotent state transitions.
- Suppression status read from the provider at send time; consent withdrawal cancels remaining welcome emails; unsubscribed contacts are never re-imported.

A10. Measurable originality gate [R2-10] — replaces v2 G6
- Editorial fingerprint: topic + source_release + primary_claim + analytical_angle + calculation_type + visual_type.
- Three checks: exact content-hash duplication; semantic similarity vs. the 90-day history (≥ 0.92 reject unless a verified new development is cited; 0.85–0.92 secondary novelty check; < 0.85 proceed to the originality-element check); perceptual similarity of the substantive visual area only (fixed template regions masked).
- Thresholds are engineering starting points, calibrated on ≥ 100 labeled duplicate / non-duplicate examples before launch.
- A continuing-story exception must name the new fact or analysis. Originality evidence (scripts, charts, calculations, asset provenance) retained 24 months.

A11. False-positive-safe moderation [R2-11] — replaces v2 §11 moderation
- Meta's native spam/scam filtering where supported; custom keyword rules limited to high-confidence spam patterns (e.g., phone number or messaging-app handle combined with an investment or recovery offer; known scam domains).
- Ambiguous comments stay visible; criticism, negative feedback and ordinary financial terms are never hidden; threats, impersonation and serious scams → owner escalation.
- The hidden-comment audit is promised only if the capability registry verifies a supported way to retrieve hidden comments; otherwise it is not claimed.
- Phase 2 (if ever): no individualized recommendations in public replies or support messages, including advice inferred from personal details.

A12. Eligibility monitoring and committed-cost accounting [R2-12] — amends v2 §13.4, §14
- Eligibility registry per program: eligible country and account type, actual account eligibility, official requirements, application status, required owner actions, next review date. Monthly review plus supported account notifications; owner alerted when a program becomes actionable.
- Spending: reserve the maximum expected cost before any paid operation; unsettled or ambiguous charges stay reserved until reconciled; recurring subscriptions count as committed spend before any discretionary usage; provider-side caps or prepaid balances used wherever offered (image API, LLM usage). Where no provider-side hard cap exists, the budget is reported as a controlled target, not an absolute guarantee.

A13. Cadence and learning controller [R2-13] — replaces v2 §3.1 and extends §15
- Ramp: days 1–28 = 6/day; days 29–42 = 7/day if conditions pass; day 43+ = 8/day if conditions pass.
- Slots ET: 6/day 07:30, 10:00, 12:30, 15:00, 17:30, 20:00 · 7/day 07:30, 09:30, 11:30, 13:30, 15:30, 17:30, 20:00 · 8/day 07:30, 09:30, 11:30, 13:30, 15:30, 17:30, 19:30, 21:00.
- Each increase requires two complete, comparable, non-overlapping 14-day windows of mature posts (≥ 7 days old), no unresolved policy warning, and no deterioration > 15% in configured health metrics (reach per post, shares per 1,000 reached, follows per 1,000 reached where available).
- Missing safety/health metrics block an increase. Missing optimization metrics: the remaining growth-score weights are renormalized proportionally, the same rule applied to every compared cohort, and the substitution is logged.
- Two consecutive failed reviews reduce cadence by one post/day (floor 4).
- Day 90 decision: continue if followers ≥ 5,000 or median reach/post ≥ 3,000, and net revenue ≥ 25% of operating cost; otherwise cut costs and run the pre-approved pivot (housing-only page). Day 180: continue if net revenue ≥ operating cost, or followers ≥ 25,000 with positive 60-day trend; otherwise stop or escalate to the owner.

A14. Qualification plan [acceptance inconsistency] — replaces v2 §17 steps 2–3
- Shadow run 17 days × 6 = 102 independent editorial items (cross-posts don't count as separate samples), all gates, independent audit: zero material errors; ≥ 98% eligible slots complete; zero duplicates.
- Then authorized end-to-end test publication on the real Page while it is unpublished (not publicly visible), proving actual posting, first comments, disclosures, cancellation, deletion, read-back and reconciliation on every enabled platform.
- Acceptance suite = original 55 tests + regression tests for R2-01…R2-13 (stale-dispatcher test, epoch-pause test, release-check-missed test, rights-class tests, dynamic-disclosure tests, source-change correction test, PII-commit block test, newsletter crash-replay test, similarity calibration test, moderation false-positive test, budget-reservation test, cadence-controller tests).

---
B1. Single authorization boundary [R3-01] — replaces the authorization parts of A1 and A2
- The credential-holding Dispatcher is the sole authority for external write admission. Admissions and pause requests are serialized through the same authorization boundary: one protected Git ref ("authz") updated only by compare-and-swap. An admission is a CAS that requires operating_state = RUNNING and the current operating_epoch and records ADMITTED(attempt_id, slot, content_hash, epoch). A pause request is a CAS on the same ref that sets PAUSE_REQUESTED and increments the epoch. Because both use the same ref, a pause immediately blocks every later admission.
- Operating states: RUNNING → PAUSE_REQUESTED → PAUSED. PAUSED is acknowledged only after every operation admitted before the pause is identified and either reconciled, cancelled and verified, or recorded as UNRESOLVED (owner alerted). Operations admitted before a pause are classified "potentially transmitted" until reconciled or until their executor is confirmed terminated; the pause is never reported as fully contained before that.
- No lease takeover while the previous credential-holding executor could still transmit: takeover requires confirmed termination of that run (scheduler API shows it completed or cancelled) or revocation of its outbound authorization (publishing token rotated). An expired lease alone never authorizes a replacement.
- Emergency cancellation and corrections respect the actual platform restriction: nothing is published through an account that is restricted from publishing; in that case the owner is alerted.
- Producer credentials cannot modify Dispatcher code, workflow definitions, the authz/state refs or any secret-bearing environment: branch protection plus CODEOWNERS require owner approval for those paths; producers write only to the content-packet path.
- GitHub Actions configuration: a single production concurrency group with cancel-in-progress: false. Queued workflow runs are not treated as a durable queue; the ledger is the only source of truth.
- Regression test: suspend the Dispatcher after its final authorization check but before transmission, request a pause and attempt a takeover; verify no replacement operation is admitted and the pause is not reported as fully contained.

B2. Release timing bound to verified content [R3-02] — replaces the A3 table
| Stage | Timing vs. slot |
| News packet generation | −150 to −60 min |
| News packet verification | −20 min |
| Fallback selection (only if the news packet failed; never for AMBIGUOUS) | −15 min |
| Final verification of the selected packet (news or fallback) | −10 min onward |
| Publish-now dispatch | slot time to +20 min |
| Publication verification | transmission time +10 min |
| Release window expires | +20 min |
- Release authorization is a record bound to platform + slot_id + content_hash + operating_epoch + verified_at + expires_at (expires_at = verified_at + 10 min). It applies only to the exact content submitted; any change to caption, image, source, disclosure or destination invalidates it. If dispatch happens after expires_at, the final check is repeated; if the release window has expired, the slot is sacrificed.
- Scheduled workflows can be delayed or dropped: the Dispatcher runs every 5 minutes, and an independent watchdog on a different scheduler alerts when the Dispatcher heartbeat is older than 15 minutes. The 7-day evergreen buffer and the v2 watchdog are retained.
- Regression tests: replace a verified packet with an unverified fallback; delay dispatch by 18 minutes; simulate a missed scheduler invocation. Each must fail safely or re-verify before publication.

B3. Qualification environment [R3-03] — replaces the A14 end-to-end paragraph
- End-to-end integration tests use isolated, company-controlled test accounts or supported platform testing environments wherever available. Visibility and permissions are verified independently for every destination (Facebook, Instagram, Threads). Where genuine publication cannot be tested privately, an explicitly owner-authorized, bounded public canary test is required before unattended production is enabled.
- The canary covers: one image publication per enabled platform; one carousel and one Reel where enabled; actual first-comment appearance; required disclosure and label rendering; publication read-back; deletion and correction; scheduled-post cancellation where scheduling is supported; ambiguous-response reconciliation.
- Newsletter and commerce workflows use dedicated test recipients and test purchases.
- Shadow-run pass definition: at least 100 of 102 independent editorial items qualified, with zero material errors in the independent audit.

B4. Legal enforcement [R3-04] — amends A4 and A7
A. Federal sources: authorization is granted per dataset, series, release or endpoint, never per organization. Federal agencies are preferred source candidates, but each specific record stays UNKNOWN until the material and the intended use are verified (some material on government sites is third-party or restricted). The registry keeps license evidence, permitted access method, attribution requirements and review timestamp for each record.
B. Québec checkout: for Québec buyers, the checkout presents or delivers the applicable French contractual terms through a compliant process before purchase; contracting in English requires an explicit, recorded choice by the buyer; the system retains the applicable terms version and evidence of that choice. Gumroad's actual checkout is tested for this during qualification. If it cannot support it, toolkit sales use an alternative merchant-of-record checkout that does, or sales to Québec buyers are disabled through billing-address gating until one is available. A French translation alone never marks a jurisdiction COMPLIANT.

B5. Risk-based correction monitoring [R3-05] — amends A6
| Content type | Revalidation |
| Breaking financial news | every 2 h during the first 24 h |
| Tax, benefits and eligibility announcements | every 6 h during the first 72 h |
| Routine economic releases | +24 h, +72 h, +7 days and after related official releases |
| Evergreen calculators and toolkit | whenever formulas, assumptions or applicable rules change, plus a monthly check |
- A material discrepancy immediately quarantines related unpublished content.
- Every correction record stores detected_at and verified_at, and the 4-hour correction deadline is measured from detected_at for material discrepancies, so slow verification cannot hide a slow response.
- If a serious discrepancy cannot be resolved within the deadline, the affected content category is suspended and the owner is alerted.

B6. Evidence-based growth controller [R3-06] — replaces the A13 ramp dates
- Cadence: 6 posts/day initially. 7/day only after two complete, comparable, mature 14-day windows at 6/day pass. 8/day only after two comparable mature windows at 7/day pass. The increase date is set by evidence, not the calendar (earliest realistic: about day 35 for 7/day and about day 70 for 8/day).
- Health controller restores negative feedback: hides, "hide all", unfollows and reports per 1,000 reached, wherever the APIs provide them. If unavailable, approved substitute metrics are defined during capability qualification (e.g., follower churn rate, negative-reaction ratio); if neither exists, automatic cadence increases are prohibited and need owner approval.
- Day-90 and day-180 reviews also evaluate newsletter subscriber growth and subscriber-to-buyer conversion. The 5,000- and 25,000-follower thresholds are business targets, not validated growth forecasts.

---
R4-01 (implementation backlog, required before production)
A. Operation-level authorization matrix replaces the RUNNING-only admission rule: RUNNING = all approved operations; DEGRADED = verified buffer publishing + approved recovery; PAUSE_REQUESTED = reconciliation + authorized emergency cancellation; PAUSED_POLICY = cancellation, corrections only where platform restrictions permit; PAUSED_COMPLIANCE = cancellation + approved corrective actions; PAUSED_BUDGET = non-spending recovery + cancellation; PAUSED_SECURITY = read-only, owner-controlled recovery; RECOVERY = read-only reconciliation + non-production tests. All exceptions use the same atomic authorization boundary; simultaneous restrictions apply the most restrictive set.
B. Producer credentials are technically unable to modify trusted code, authorization state or secret-bearing workflows: producers submit packets to a separate content-only repository (or restricted ingestion endpoint); the Dispatcher treats packets as untrusted data; production secrets only in approved workflows running trusted code. Token rotation counts as revocation only once the old token is confirmed invalid.
Regression tests: DEGRADED allows verified buffer but rejects news; PAUSED states reject ordinary publishing but allow authorized emergency actions; producer credentials cannot modify authz/Dispatcher/workflows; untrusted branches cannot run workflows with production secrets; a rotated-but-valid old token never authorizes takeover.
