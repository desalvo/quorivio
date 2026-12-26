# Quorivio 0.1.0-dev — RC293 — Compact visual manuals and product brochures

**[Quorivio 0.1.0](SOFTWARE_010_IT_EN.md)** · Software and production are assessed separately. Check the report for the exact commit.

**[Quorivio 0.1.0-rc.2](RC2_REVIEW_IT_EN.md)** · Accessible controls and tagged manuals. The owner approved all 17 reviews. External evidence for stable remains separate. [Stable checks and crash recovery](STABLE_LAB_IT_EN.md).

**[RC345](RC345_CANDIDATE_IT_EN.md) · 2026-12-26** — Automatic evidence for all 17 open reviews, thumbnail keyboard focus and cross-replica identity checks.

**RC343–344 · 25 December 2026** — [Run 51810241777](https://github.com/desalvo/quorivio/actions/runs/51810241777) verified the private capture transport and all eight container exports, including authenticated role-specific slide content and cleanup. The app scan stopped on 13 HIGH findings across BusyBox and OpenSSL packages. Updated both Alpine stages and the converter's Debian packages, preserving blocking scans. Check the latest PR and main runs before use. The independent RC score remains 85.25%.

**RC342 (25 December 2026)** — When the first visible slide mapped a different participant page and the next slide had no mapping, an absent selection matched the second slide. Chromium waited for page zero and the API returned 502. An empty selection now starts at the first visible page. The authenticated regression uses a fresh database and verifies the two backgrounds in order for each of the four PDF/PPTX downloads. Local PostgreSQL 18.7, Chromium and LibreOffice passed. Docker CI and staging are separate checks. Independent readiness remains 85.25%.

**RC341 (15 November 2026) — Runtime visual-export acceptance:** Real converter CI identified Chromium `TargetClosedError` at launch under read-only root; follow-up isolates per-job browser HOME/XDG in writable /tmp and strips worker credentials from the browser environment. Added a mandatory four-mode PDF/PPTX Chromium/LibreOffice runtime smoke using the actual compiled React assets and production-like read-only converter image. Synthetic, local-only presenter/participant decks; no customer credentials or network egress. Regressions in live production still require deployment logs and full authenticated staging acceptance. Independent readiness remains 85.25% (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md.


**RC340 (14 November 2026) — Visual export 502 hardening:** The real PostgreSQL CI gate proved that page_ratings.widget_id is supplied by a later migration; an incorrect page-scoped SQL rewrite was reverted and widget-scoped ratings preserved. Unexpected Playwright exceptions now return a sanitized worker 422 rather than a dropped connection. Helm/Compose app and converter default tags are aligned, with Helm always-pull and overrideable NGINX/HAProxy 900s ingress timeouts. Full CI, paired image publication and live deployment export acceptance remain separate gates; 85.25% (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See docs/RC340_VISUAL_EXPORT_502_IT_EN.md.


**RC339 (14 November 2026) — Four-view visual-export staging acceptance:** Main SHA 4c3c63bc5749 passed full CI #43535065013 and paired multiarch Docker publication. Added a secret-safe, no-persistence opt-in smoke for anonymous 401 and all four authenticated presenter/participant PDF/PPTX downloads, plus MIME, UTF-8 filename, size and visual slide checks. Four offline Python regressions passed locally; live deployment and pixel-level comparison remain pending. Independent readiness is still 85.25% (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See docs/RC339_STAGING_EXPORT_SMOKE_IT_EN.md.


**RC338 (14 November 2026) — Accessible rating field in Chromium participant CI:** The RC337 CI run 43531911477 passed API/frontend regressions, but independent real Chromium participant acceptance failed on a less-than-44px rating-comment textarea in mobile reading mode. A legacy `min-height:3em!important` CSS rule outranked `44px` when the inherited font was small. Added a higher-specificity minimum 44px limited to `stage-reading`, preserving authored 16:9 geometry. Added regression; real browser and full CI plus paired multiarch Docker publication remain mandatory. Visual export SQL/auth fix of RC337 remains unchanged; independent acceptance remains 85.25%.


**RC337 (14 November 2026) — Visual export 500 and authentication UX:** Fixed the unconditional PostgreSQL `page_reactions.widget_id` lookup (column does not exist). Export now expands the existing page-scoped anonymous reaction aggregates to authored reaction widget IDs with bounded, validated mapping. Kept PDF/PPTX presenter and participant exports, visual converter isolation, secure cookie policy and GD­PR boundaries. Downloads use the shared authenticated fetch wrapper, preserve the dashboard on HTTP errors and offer valid filename and magic-byte checks. Worker failures return sanitized HTTP 502. Added regressions and bilingual operator notes. Full CI, publication and real deployment smoke test still required; independent readiness remains 85.25%.


**RC336 (13 November 2026) — RC335 CI fixes and diagnostic cleanup:** Reconciled obsolete RC332 export tests with all four real presenter/participant PDF/PPTX actions. Removed the PostgreSQL extra bind argument from the expired debug-bundle SELECT (which has no placeholders); preserved transactional locking and rollback. Added tests for successful purge, rollback on filesystem errors, and missing-file idempotence, plus bilingual notes. The source SHA-256 inventory is updated in the same commit. Full CI and paired native Docker publication are required before RC336 is accepted. Official product readiness remains 85.25% (43 accepted, 17 partial).


**RC335 (13 November 2026) — Visual exports of presenter vs participant decks:** Added four dedicated PDF/PPTX session downloads (`presentatore` / `partecipante` in the session-derived filenames). The exported pages use isolated Chromium captures of the existing 1280×720 React slide renderer, include the presenter-hidden participant mapping, master styles and source media, and store the same pixels in PPTX and PDF. These *visual-fidelity* decks have raster-backed slides (unlike the older editable OOXML format); dynamic videos and ongoing interaction cannot be interactive in static files. An ephemeral job-only token protects capture data, and external browser navigation is blocked. Local Python/Node smoke tests pass; full CI, native container build and visual end-to-end comparison are pending. Earlier overall product completion 85.25% unchanged. See `docs/RC335_VISUAL_EXPORT.it.md`.


**RC334 (13 November 2026) — New result charts:** Added Line, Area, Donut and Radar SVG result visualizations, shared by editor, rehearsal and live presenter screens; widget-format controls for smoothing, points and values, line thickness, opacity, donut hole/percentages and radar grid levels; validated persistence, source inheritance and sorted aggregate results. Geometry and API regression tests added; full GitHub CI, Docker Hub native AMD64/ARM64 publication and external acceptance are separate gates. See `docs/RC334_RESULT_CHARTS_IT_EN.md`. Previously reported overall readiness **85.25%** remains unchanged until a formal updated gate inventory.


**RC332 partial development (2026-11-13, PR #55):** Named multi-LDAP backends; selectable login and admin provider workflows; 30-day configurable temporary cleanup; user-consented .quo debug bundle storage, 24-hour privacy-minimized incidents, admin-only download, email/Pushover/Telegram/WhatsApp settings and channels. Added visible PDF/PPTX export actions and first-pass native background images, shape outlines and gradient OOXML in the PPTX worker. All 6 manuals now explain in-person, remote and hybrid meetings, theoretically up to 500 concurrent attendees (not a proven load benchmark), plus configuration and retention. **IMPORTANT:** exact pixel parity with live presentation is not yet proven; tests, security review and real notification provider checks are required. Official readiness remains **85.25% (43 accepted / 17 partial)** pending signoff. Extended illustrated IT/EN brochures delivered as separate six-page PDFs in Library; repository's compact brochure generator updated in wording, not yet replaced by this six-page publication. Retention applies regardless of SMTP delivery.

**RC331 publishing hotfix (2026-11-12):** The RC330 full main CI #43316352106 failed mandatory Chromium server-tab contrast because the global 200ms CSS background transition briefly produced a low-contrast selected tab. The seven server settings tabs now explicitly disable transitions and Chromium asserts zero transition duration. On an authorized `[publish-docker]` main push, both the pre-publish image gate and each native app image build fetch the current six PDFs generated by the same run's validation job, rejecting missing, duplicate or truncated manuals. This removes the stale-published-PDF gap without changing ordinary PR/manual-dispatch behavior. All full CI and Docker publication gates must pass before announcing release. RC readiness stays **85.25% (43 accepted, 17 partial)**.

**RC330 SSO and presenter identity (2026-11-12, PR pending):** Admin-only JSON parsing allows 64 KiB for the 32 KiB Base64 raster icon while keeping the 32 KiB general request cap.  Added prepared OIDC backends (Google/Microsoft/Okta/Keycloak/Authentik), separate branded login buttons (including GitHub/Facebook OAuth), private raster custom-logo upload with strict backend validation, and per-provider button colours. Profile widget exposes independent name/email typography, black default text, proportional portrait and fonts on resize. Admin guides IT/EN §12.1–12.4 now contain provider tables, exact issuer, client credentials, redirect path, external-console instructions and GDPR checks. Preserved exact issuer including trailing slash for Authentik. **RC acceptance remains 85.25%** until external validation; new CI and Docker publication still pending.

**RC329 server-settings tab accessibility (2026-11-12):** Corrected the seven platform-admin server settings tabs, whose inactive controls inherited pale text on an almost-white strip and used transparent borders. A scoped navy/teal palette now provides explicit visible buttons and WCAG-AA foreground/background contrast for inactive, hover and selected tabs, plus distinct keyboard focus, 44px touch targets and mobile horizontal scrolling. Added IT/EN documentation, Node regression and Chromium CSS geometry/contrast fixture to the opt-in browser gate. Base is merged RC328 commit `1b1544debf2fed201ad507a6d87cbd1075d7f6c0`. Do not claim new CI or Docker success before verifying this branch. Official RC score stays **85.25% (43 accepted, 17 partial)**.

**RC328 results auto-fit layout and formatting (2026-11-12, PR #51 in progress):** Includes a native Chromium synthetic pie fixture using the complete shipped stylesheet to assert wrapped labels and lower-widget row placement. Restores multiline answers in autoFit instead of forced max-content one-line rows. Linked results now use full width, natural wrap and vertical distribution; pie graphic remains bounded. The auto-fit switch is also editable from «Formato widget → Contenuti» through the existing persisted autoFit property. Predictive fit counts only displayed rows and does not over-reserve existing ones. Updated browser-source regressions and IT/EN notes, with fail-closed SHA-256 source inventory. PR CI/visual acceptance must be rechecked after this change. External RC readiness remains **85.25% (43 accepted / 17 partial)**.

**RC327 extreme widget fit hardening (2026-11-12, PR pending):** The RC326 proportional-fit routine could overflow for very long natural content because a forced minimum scale superseded the actual width/height fit. It now honors both measured and predicted bounds without an arbitrary upscaling ceiling, immediately shrinks after live growth, and preserves authored widget geometry/explicit scroll mode. Expanded regression coverage and bilingual RC326/RC327 guide. Mandatory CI, full live collaborator acceptance and mobile maximum-content screenshots remain pending. Official external RC readiness stays **85.25% (43 accepted / 17 partial)**; do not claim Docker release until green CI and explicit publication.

**RC326 session viewer, fast open, proportional widget content fit and login cover (2026-11-12; PR pending):** Sidebar “Chiudi sessione” now leaves the editor/workspace without POSTing session status; “Termina” remains the exclusive explicit live-end control. Authenticated, short-lived per-user prefetch on hover/focus/touch coalesces reads and delays the loading panel by 550 ms, with server permission revalidation and no persistent session snapshots. “Formato widget” automatic fit (default on) now scales entire chart/text/legend/percentage/answer subtree proportionally in editor/presenter/rehearsal/audience (including mobile) and anticipates result row height; old independent auto-height/geometry growth checkbox removed. Manual resize/font changes retain auto fit. Login uses the **existing manual cover image with Quorivio logo** and a readable dark overlay. New RC326 unit contracts and bilingual guide docs/RC326_SESSION_FIT_LOGIN_IT_EN.md. **RC readiness unchanged 85.25% (43 accepted, 17 partial); Docker publication depends on full green acceptance.**

**RC325 server-settings tabs and IT/EN UI localization (2026-11-12, development PR):** The server settings page is split into seven accessible tabpanels (general, authentication, email, disk, converter, backup and audit) without unmounting inactive forms, retaining unsaved LDAP/OIDC/social and backup drafts. Header language toggle now uses a locally persisted IT/EN setting and updates existing navigation, editor/context menus, administration panels, dropdown labels, accessible names, placeholders and many status texts with a privacy-safe local UI catalog and DOM text-node observer; no external translation service or user content transfer. Explicit tests cover stable panel IDs, keyboard navigation, hidden-but-mounted forms and catalog mappings. **PR CI and merge still pending. Official RC readiness remains 85.25% (43 accepted, 17 partial).** See docs/SERVER_SETTINGS_TABS_I18N_IT_EN.md.

**RC324 auth-backend draft verification (2026-11-12, development PR):** Server-admin authentication settings can now test unsaved LDAP/OIDC/social backend drafts (including newly added OIDC providers) without saving or activating them. Saved configurations retain their existing persistent test timestamp semantics, while draft probes never persist credentials or mark the stored version as tested. UI retains other providers’ drafts after save/test, distinguishes saved vs draft tests, and confirms before a destructive manual refresh. Shared server-side validation enforces the same whitelist, mandatory HTTPS/TLS, local-backend and MFA rules as Save; test route is restricted to approved platform administrators. Added RC324 Node source contracts and bilingual operator guidance. **PR CI and merge not yet verified; do not publish Docker images until full gated CI succeeds. Official RC readiness unchanged at 85.25% (43 accepted, 17 partial).**

**RC323 TypeScript 7 Chromium harness hotfix (2026-11-12):** The RC322 PR #47 passed its PR CI (43234526209) and merged to main as 9ffa65adc38a6e2ce7a1022209c7446f951b06c5. The first full publish campaign 43236473013 failed the real Chromium rehearsal portal test because TypeScript 7 no longer provides ts.ScriptTarget/ts.transpileModule. Updated only the test harness to use built-in Node 22 erasable TypeScript stripping; it continues to run the actual DOM logic in real Chromium. Fail-closed publisher skipped both images; the new commit retriggers the complete gated paired multiarch Docker publication. Verify all publisher jobs/digests before claiming success. RC acceptance stays 85.25% pending external operator gates.


**RC322 authentication backend settings and MFA (2026-11-12):** Database-backed, AES-256-GCM encrypted configuration for internal, LDAP(S), multiple independent OIDC and GitHub/Facebook OAuth backends. All external backends disabled by default; explicit platform-admin enable/test UI. MFA enrollment available for local/LDAP; existing factors remain enforced for password sign-ins; SSO delegates MFA to IdP without Quorivio second-factor challenge. See docs/AUTH_BACKENDS_CONFIGURATION_IT_EN.md. PR #47 passed CI 43234526209 and merged to main at 9ffa65adc; main campaign 43236473013 identified the TypeScript 7 Chromium harness failure now fixed in RC323; RC acceptance remains 85.25%.


**RC321 follow-up — reaction bubble result limit (2026-11-12):** The number of visible bubble reactions is always governed by the result widget’s persisted `resultTopCount`, editable in both widget properties and «Formato widget» (default 5, range 1–20). The resize/no-scroll algorithm fits exactly those selected items; it no longer expands the selection to every reaction or shows a different default when bubble mode is chosen. Added regression coverage for top-N, sort order, both controls and frame fitting. PR #46 succeeded in CI 43224293260 and merged into main 2026-11-12 (a87f507); RC322 has a separate validation gate.

**RC321 gauge and reaction layout (2026-11-12):** Gauge statistics now render on a white canvas with dark/high-contrast labels, numbers and tick marks; the new `gaugeTransparent` switch in «Formato widget» allows a fully transparent chart instead. Reaction bubble results now use per-frame `ResizeObserver` measurements and a grid layout that adapts column count, emoji diameter and count/percentage typography to the saved widget size. `bubbleNoScroll` defaults to enabled, and the explicit «Adatta le bolle al riquadro senza scorrimento» switch restores the previous scrollable mode when disabled. Shared `LinkedResultChart` rendering ensures consistent editor, rehearsal and live layouts. Validation, regression tests and fail-closed SHA256 inventory are updated. Implemented as a stacked PR on RC320; merge and Docker publish remain gated on combined CI success and independent RC acceptance remains at 85.25%.


**RC318 follow-up after CI 43142951211 (2026-11-12):** TypeScript compiled and RC318-specific tests passed, but the full frontend Node suite found stale RC305/RC307 assertions expecting retired sort labels and one legacy question-frequency-cloud contract. The contextual per-widget sort remains intact; RC305 and RC307 now assert its actual persisted selector and the supported multi-row chart types (excluding Gauge). The legacy question results route once again restricts its chart list to bars/pie/table/cloud/gauge; reaction bubbles are exclusive to reaction sources. RC318 regression coverage and source SHA-256 manifest updated. **Further CI validation pending; do not merge or publish Docker images until green.**


**RC318 functional TypeScript correction (2026-11-12):** Full production typecheck in PR CI 43142548062 flagged an undefined `sort` JSX variable inside the new contextual widget format ribbon. Replaced placeholder with a real, persisted result ordering selector (original/reverse, count ascending/descending) for bar, pie, table, word-cloud and emoji-bubble result charts. Bound to selected result widget `resultSortOrder`; new regression rejects the orphaned JSX placeholder. Updated source/test manifest. **Await full CI; no merge or Docker publication claim.**


**RC318 RC269 follow-up (2026-11-12):** The no-reload assertion introduced in the RC269 historical test accidentally searched the entire application, matching unrelated intentional navigation calls. CI 43142267768 failed on this overbroad test. Narrowed only the negative assertion to the `redirectExpiredPresenterAuth` function, preserving separate positive assertions for in-app login signal and HTTP request suppression. Does not alter runtime navigation. **Pending CI; external readiness remains 85.25%.**


**RC318 historical RC269 auth regression update (2026-11-12):** The RC269 Node static test expected a full-document `window.location.replace` on expired presenter auth, contradicting the fix for the authentication-required reload/rate-limit loop. Ownership transfer, LDAP, sidebar and mobile-option assertions remain. Updated expiry assertion to require the new in-app login signal, history replacement without reload and an authenticated-request suppression guard. CI 43141627966 failed specifically on the stale assertion. **Next CI pending; external RC readiness unchanged.**


**RC318 CI historical regression reconciliation (2026-11-12):** RC222 old Python and Node source-contract tests still required the former result-panel title ("Stile indipendente delle opzioni e delle barre"), despite the live panel intentionally supporting titles, options, bars, pies and gauges under the new heading ("Stile indipendente di titoli, opzioni e risultati"). Updated both tests to verify the modern heading while retaining typography, wrapping, content-persistence and dedicated results-format controls. This resolves the specific failure seen in workflow 43138983580 without reverting contextual formatting. **CI must be rerun before merge; no claim of green or Docker publication.**


**RC318 additional network and chart hardening (2026-11-12):** Protected authenticated upload/download HTTP calls from repeated network requests after expiry, while leaving public join and re-login available. The request wrapper now returns a synthetic 401 for stale authenticated transfers. Reaction bubbles are constrained to reaction sources and fall back to bars if a linked source changes; API schema rejects bubbles on incompatible source widgets. Regression coverage and checksum manifest updated. **Full CI remains to be confirmed; no external RC acceptance or Docker publication claimed.**


**RC318 — Expired session, emoji reaction bubbles, contextual widget format (2026-11-12):** Added single-transition, in-app return to sign-in on expired/revoked presenter credentials, avoiding rapid full-document reloads and suppressing stale authenticated background calls until re-login. Added a new accessible, percentage-and-count reaction bubble visualization with size proportional to anonymized aggregate counts, configurable ranking and Top N, shared across editor, rehearsal and presenter. The results widget format ribbon resolves the linked chart, including cross-page sources; pie-only controls appear on pie, bar-gradient controls only on bars, Gauge controls only on Gauge, and Top N (1–20) is available directly in Formato widget for applicable chart types. Existing public profile privacy boundaries remain unchanged. **Pending CI and Docker publication. Official RC score remains 85.25% (43 accepted / 17 partial external gates).**

**RC317 — Presenter profile editor parity (2026-11-12):** Profile widgets in the authenticated editor now resolve the actual session owner or selected presenter from `/api/sessions/:id/presenter-profiles`, even before a page is published, instead of relying on the public join endpoint. The shared profile card renders saved photo (when present), display name, optional email, and description. `Formato widget` has independent photo/name/email/description visibility switches. Email disclosure remains explicit opt-in for public profiles; existing anonymous endpoint privacy gate remains unchanged. Added backend widget schema validation and regression tests. **Pending PR CI. Official RC 85.25% / 43 accepted / 17 partial unchanged.**

**RC316 — Luminous Gauge and compact results widget (2026-11-12):** Redesigned the shared Gauge SVG with a continuous optional green/yellow/red gradient, 0–100-style graduated ticks scaled to configured min/max, luminous needle with numeric center value, accessible SVG label and responsive dark dial. Automatic results-widget fitting now reduces excessive height for Gauge without changing manually sized widgets. Added UI source contracts for needle/compact sizing. **Pending PR CI, no release or external gate promotion.** Official score remains 85.25% (43 accepted / 17 partial).

**RC315 — Operator evidence hardening (2026-11-12):** Recovered previously unmerged PR #26 evidence-bundle verification code on top of latest main. Includes `--init-evidence`/`--verify-evidence`, exact commit binding, safe relative evidence artifact paths, SHA256 integrity, and rejection of unauthorized independent sign-off. Regression tests retained. External RC gate score unchanged (85.25%, 43 accepted / 17 partial).

# Quorivio 0.1.0-dev — RC313 — Grafana-style semicircular Gauge (2026-11-11)

New persisted Gauge chart for all statistical widgets: auto/manual limits (ratings 0–9), weighted mean/min/max, configurable color (black default), optional min/max gradient, optional numeric value, shared accessible SVG rendering for live/editor/rehearsal and legacy widget results. Validation and regression tests added. **Pending PR CI; do not promote external RC gates. Official score 85.25%, 43 accepted and 17 partial.**


**RC302 development (2026-11-10):** Joint explicitly authorized native AMD64/ARM64 Docker Hub publication for `desalvo/quorivio` and `desalvo/quorivio-converter`, with identical SHA/latest labels, preflight digest validation before any mutable tag, separate post-publication manifest checks, and fail-closed regression coverage. Prior app-only publication run 42897981990 and RC301 full CI 42901855073 were green; joint publication requires this PR CI and a separate authorized successful main run. See `docs/RC_CYCLE302_JOINT_DOCKER_HUB.en.md`. Official **85.25%** (43 accepted / 17 partial); strict RC still awaiting external reviews.


**RC301 development checkpoint (2026-11-10):** Fix long mobile results pie legend names to wrap instead of ellipsizing. Extend CI with production TypeScript geometry rendered against shipped CSS on native Chromium, Firefox and WebKit for desktop, phones and editor-phone, including tiny-slice percent legibility and percentage-disabled privacy. See `docs/RC_CYCLE301_CROSS_ENGINE_PIE_LEGENDS.en.md`. This is browser automation, **not** A4/B3 independent physical sign-off. Score **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**RC300 full-CI hotfix (2026-11-10):** Expanded run 42887563358 exposed a Python syntax error in the older opt-in RC295 Chromium R-layout script. Fixed triple-quoted JavaScript, added an early inventory-wide full-browser Python syntax preflight and made native R-layout smoke mandatory on PRs. New full CI required; no Docker Hub publication. **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**RC300 checkpoint (2026-11-10):** Presenter live-result polling is now single-flight; the most recent authenticated counts survive transient errors while late callbacks are suppressed after a page/source change. RC300 adds Node regressions and portable, checksum-verified Docker amd64 archives only on an explicit `[full-ci]` main commit, which also triggers the extended RC/OCI suite. See `docs/RC_CYCLE300_LIVE_RESULTS_FULL_CI_OCI.en.md`. Base RC299 `6f48a9de9f2c`; certified **85.25%** (43 accepted / 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**RC299 checkpoint (2026-11-10):** Started from merged RC298 (`9df7c1ce48e1`, post-merge CI 42874569129 green). Implemented real Chromium participant votes with a mandatory PostgreSQL-to-live-presenter pie check and private aggregate denial, plus source-name/count SVG tooltips. New RC299 CI pending; external A4/B3 approvals not signed. **85.25% (43 accepted, 17 partial)** unchanged; no strict RC, tag or publish. See `docs/RC_CYCLE299_REAL_VOTES_PIE_ACCEPTANCE.en.md`.

**Development checkpoint RC298 (2026-11-10):** RC297 was merged with the suggested one-line commit title, and main mandatory CI [42830750852](https://github.com/desalvo/quorivio/actions/runs/42830750852) is green (production and container gates). RC298 adds a real compiled React + PostgreSQL + Chromium test for persisted linked pie results, desktop/phone accessibility, presenter/participant privacy and disabled-percentage behavior; see [RC298 evidence](RC_CYCLE298_REAL_REACT_PG_PIE_ACCEPTANCE.en.md). New PR validation pending. This is **not** a newly approved physical screen-reader/participant gate. Gate ledger **85.25%** (43 accepted, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Documentation release inventory remains RC293 until a separately verified promotion.

**RC293:** Six illustrated IT/EN manuals repaginated to remove compulsory chapter gaps; original 20-icon editor toolbar atlas from real Chromium evidence; additional archived screenshots and explicitly synthetic photographs on each page; two product brochures in IT/EN (two A4 pages each) with official product metadata. No runtime code changed. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC293 pending; prior RC292 full CI green. No commit/push/tag.

---

# Quorivio 0.1.0-dev — RC292 — Screenshot/PDF provenance pairing in full CI

**RC292:** [Full CI 42677602865](https://github.com/desalvo/quorivio/actions/runs/42677602865) captured all **25 authentic Chromium screenshots** and generated correct six new PDFs (9 participant, 17 presenter, six administrator image captions in each language), but the broad Kubernetes/integration unittest discovery mixed the active 25-image capture with the older checked-in RC291 PDFs (five/six captions). Restored strict pairing: the default published PDF gate validates the latest **archived RC291 screenshots** while the dedicated CI `--require-real` gate validates current screenshot evidence and its current output directory. Preserved original RC283 archive, added all 25 checksum-verified RC291 screenshots as a separate historic collection, and republished six RC292 manuals with the enlarged gallery. Added negative regression tests and an early CI preflight. No application runtime changes. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. Full downstream CI remains to be verified.

The archive manifest retains its exact originating commit for integrity checks; no commit string is printed in public manuals. The full native OCI, Kubernetes HA, and publication tests are still gated on the next passing quality job.

---

# Quorivio 0.1.0-dev — RC291 — Real rehearsal Smartphone screenshot contract

**RC291:** [Full CI 42674623251](https://github.com/desalvo/quorivio/actions/runs/42674623251) passed RC290 resizing and captured 15 real app screens, then stopped because the side-by-side rehearsal displays two independent Smartphone buttons (preview mode and participant device). Scoped both selectors to their respective accessible groups, captured both states and added strict regression checks plus bilingual catalog captions. [Details](RC_CYCLE291_REHEARSAL_SMARTPHONE_CI.en.md). No runtime changes; full downstream CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag.

---

# Quorivio 0.1.0-dev — RC290 — Real screenshot format-window resize acceptance

**RC290:** [Full CI 42670034364](https://github.com/desalvo/quorivio/actions/runs/42670034364) advanced through PDF inspection but stopped in real screenshot capture after ten frames. The capture compared naturally auto-sized Format widget tabs without resizing; corrected to explicitly resize via the real keyboard-accessible handle, verify both dimensions increase, then check dimensions stay stable after changing tabs. Added fail-closed regression tests and an extra authenticated screenshot; no runtime changes. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. Full CI pending.

---

# Quorivio 0.1.0-dev — RC289 — PDF inspector CI dependency ordering

**RC289:** [Full CI 42666096697](https://github.com/desalvo/quorivio/actions/runs/42666096697) failed in the RC287 manual-PDF contract because `fitz` (PyMuPDF) was installed later than the early pre-npm tests. Pinned PyMuPDF 1.26.7 and provisioned it before the RC287 and RC286 gates, retaining strict image and PDF checks. Added five ordering and mutation tests; no application runtime changes. Six manuals republished for RC289. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. Full CI unverified.

---

# Quorivio 0.1.0-dev — RC288 — Historical RC221 R-button contract hotfix

**RC288:** [Full CI 42662034657](https://github.com/desalvo/quorivio/actions/runs/42662034657) failed at the stale RC221 assertion for the removed footer-overlapping “highlight true answers below results” strip. The R button remains in the results widget with answer-key gating, and the formatting switch remains inside Widget Formatting. Reconciled historical contract without weakening PDF conversion/privacy assertions, added negative-case RC288 regression tests and early CI gate. No runtime changes. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. Full CI unverified.

---

# Quorivio 0.1.0-dev — RC287 — Result answer frames, formatting geometry and menu polish

**RC287:** Stronger spacious correct/incorrect outlines with gap-safe typography; removed the editor's footer-overlapping «Highlight correct» strip while retaining the R control. Widget Formatting preserves explicit user resizing and tab-scoped scrolling (legacy 390 px cap removed); bar gradients expose persisted start/end colours with strict API validation. Dashboard/sidebar and context menus use the mock-inspired midnight-blue/teal styling and actual accessible Lucide icons. Local web/API tests and isolated Chromium layout verification; full live-browser pixel comparison remains pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag.

---

# Quorivio 0.1.0-dev — RC286 — Rich authoring thumbnails and visual manuals

**RC286:** Switched portable session files and endpoints to `.quo`; collapsed session dashboard attachments by default; render real authored widget contents in thumbnails (including active unsaved page); fixed independently scrollable context menu with compact V/F labels; expanded real Chromium captures and six bilingual manuals with diagrams, verified archived screenshots and synthetic editorial photo inserts. PDF build RC286 has no printed commit IDs. Local web 473/473 and API 652/652; extended CI and new live captures pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. `docs/RC_CYCLE286_AUTHORING_VISUAL_MANUALS.en.md`.

---

# Quorivio 0.1.0-dev — RC285 — Local session export/import in the sidebar

**RC285:** Added **Export locally (.quo)** for the currently opened session and **Import locally (.quo)** in the sidebar (also available with no open session). The portable bundle now includes all presenter-owned session library assets, even unused files, plus slide/widget/master and calendar definitions. Import creates a fresh draft with new IDs and credentials, never overwriting the source; participant identities, answers, statistics and credentials remain excluded. Limits: 100 MiB archive, 80 MiB media, 300 assets; content integrity and fail-closed antivirus checks retained. Added Node regressions and expanded PostgreSQL HTTP smoke plus English/Italian presenter workflows and regenerated RC285 manuals. Full CI [42632517672](https://github.com/desalvo/quorivio/actions/runs/42632517672) and publish run [42638566933](https://github.com/desalvo/quorivio/actions/runs/42638566933) passed for RC284; RC285 full CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE285_LOCAL_SESSION_TRANSFER.en.md`.

# Quorivio 0.1.0-dev — RC284 — Docker runtime build fix for OCI/Kubernetes

**RC284:** [Full CI 42624246307](https://github.com/desalvo/quorivio/actions/runs/42624246307) passed Production quality gate, ClamAV, Firefox/WebKit and Kubernetes manifest validation. Docker/Podman/OCI/KIND builds all failed because a literal `\n` in the runtime Dockerfile passed an invalid `n` package to Alpine `apk`. Fixed the continuation and added four early regression tests. Downloaded and verified the GitHub artifact with **13 genuine screenshots** (commit `0bb89e6ac79e`, synthetic users and SHA-256), then discovered another bug: the PDF renderer printed literal `<figure>` markup rather than embedding screenshots. Fixed trusted Markdown HTML rendering and mobile figure sizing, preserving authenticated RC283 captures with explicit historical provenance in all six local **RC284 manuals (214 pages total)**. CI still requires **new** captures matching the current commit. Additional tests verify embedded PDF images, captions and strict historical/current separation. Historical RC283 unchanged, RC284 active. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE284_DOCKER_RUNTIME_BUILD.en.md`.

# Quorivio 0.1.0-dev — RC283 — Real screenshot capture preview selector CI hotfix

**RC283:** [Full CI 42620942921](https://github.com/desalvo/quorivio/actions/runs/42620942921) acquired seven authentic PNGs (login, workspace, server, backups, audit, users, editor), then a broad `Anteprima` selector clicked a disabled answer-submit demo button instead of the actual editor rehearsal toolbar opener. Fix with strict `.editor-preview-open.preview-presenter[aria-haspopup=dialog]` selector and verified dialog; explicitly open the real widget properties inspector. Four new positive and negative contract tests run before npm. Runtime unchanged, historic inventories immutable, RC283 current. Complete screenshot gallery and six verified PDFs remain to be certified in the next full CI. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. `docs/RC_CYCLE283_MANUAL_SCREENSHOT_SELECTOR.en.md`.

# Quorivio 0.1.0-dev — RC282 — Participant/rehearsal answer-option ordering CI hotfix

**RC282:** Full CI [42619153721](https://github.com/desalvo/quorivio/actions/runs/42619153721) passed prior lockfile and pre-install stages but stopped in the full Node web suite: the historical editor-cycle38 test expected a static `widget-answer-option` class and failed against RC274 inline truth-feedback classes. The real JSX retains the input before the caption for both participant and rehearsal. Updated that source contract to assert the two graded JSX variants separately, verify input-first markup, caption and verdict icon; added negative mutation tests for reversed order, missing graded class and missing icon. Added the complete interaction suite as an early CI gate before npm and promoted RC281 to immutable historical inventory with RC282 current. Application runtime unchanged. Rebuilt bilingual PDF manuals with RC282 metadata; authentic Chromium screenshots and full CI are still pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag.

# Quorivio 0.1.0-dev — RC281 — CI negative-assertion source scan hotfix

**RC281:** The RC280 full CI [42612111250](https://github.com/desalvo/quorivio/actions/runs/42612111250) failed in the RC274 pre-install gate: a historical raw-text test incorrectly flagged a *negative assertion* in the new RC280 lockfile test as a prohibited npm install command. Expressed the same forbidden command with split source literals, keeping the regression assertion fully functional and leaving the RC274 fail-closed scanner unchanged. Added a dedicated early compatibility regression and promoted immutable RC280 to historical inventory with a new RC281 manifest. No application runtime changes. Bilingual manuals rebuilt for RC281; screenshot acquisition and complete GitHub CI remain pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag.

# Quorivio 0.1.0-dev — RC280 — Deterministic LDAP dependency lockfile fix

**RC280:** Fix committed RC279 full CI [42605580476](https://github.com/desalvo/quorivio/actions/runs/42605580476), which passed earlier preflight checks but failed npm ci because the LDAP dependencies were missing from `package-lock.json`. The lock now pins `ldapts@9.2.0` and `strict-event-emitter-types@2.0.0` with verified SHA-512 integrity, plus the API workspace dependency. Add fail-closed pre-install tests, keep historical inventories immutable, and regenerate all six bilingual manuals with RC280 build labels. Real Chromium screenshots and full GitHub CI are not yet verified. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE280_NPM_LOCK_SYNC.en.md`.

# Quorivio 0.1.0-dev — RC279 — OAuth HA manual contracts and CI repair

**RC279:** Fix GitHub Actions run [42599356568](https://github.com/desalvo/quorivio/actions/runs/42599356568): RC126/RC59 expected OAuth PostgreSQL one-use state text in an obsolete manual generator, even though the manuals are now sourced from bilingual Markdown. The test now checks published manual sources and the real PostgreSQL single-use OIDC/social callbacks. Also reconcile RC154 load-test/Gravatar manual checks with the Markdown sources, add authorized 500-participant CLI workflow and safety restrictions, update six bilingual PDFs, and retain RC278 as immutable historical inventory. No application runtime changes. The real-screenshot CI step was not reached and remains unverified; **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE279_MANUAL_CI_OAUTH_HA.en.md`.

# Quorivio 0.1.0-dev — RC278 — Evidence-backed live screenshot manuals

**RC278:** six IT/EN manuals with centrally sourced app/build, logo, creator/email, EUPL-1.2, indicative supported platforms/hardware; additional scaling and disaster recovery runbooks. Actual running-app Chromium/PostgreSQL screenshots embed in the PDFs only with verified source commit and SHA-256. GitHub CI publishes a separate screenshot/PDF artifact without mutating committed manuals. No real screenshots have been captured locally (npm registry unavailable); full CI screenshot acceptance remains pending. **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE278_LIVE_MANUALS.en.md`.

# Quorivio 0.1.0-dev — RC277 — Expanded bilingual operational manuals

**RC277:** Six fully rewritten guides, 164 total PDF pages, editable Markdown sources, 21 widget types, administrator Helm/Kubernetes/backup/LDAP/audit procedures, clearly labelled illustrative figures, and identical published PDF checks. Live screenshots and independent review remain pending. **85.25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; No commit/push/tag. `docs/RC_CYCLE277_EXPANDED_MANUALS.en.md`.

# Quorivio 0.1.0-dev — RC276 — RC191 live result toggle preflight

**RC276:** committed RC275 GitHub full CI [42565597725](https://github.com/desalvo/quorivio/actions/runs/42565597725) failed at stale RC191 assertions requiring a separate `showCorrectLive` state instead of the shared `LinkedResultChart` local R toggle. Updated RC191 to verify live source page routing, centrally gated truth visibility and button interaction. Added five negative/positive RC276 tests and a pre-npm gate. No application runtime change. RC275 historical receipt intact; RC276 current. **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`; GitHub full CI and browser testing pending. No commit/push/tag. `docs/RC_CYCLE276_LIVE_RESULTS_TRUTH_CI.en.md`.

# Quorivio 0.1.0-dev — RC275 — Shared result renderer CI contract

**RC275:** GitHub CI RC274 [42551661125](https://github.com/desalvo/quorivio/actions/runs/42551661125) failed at RC192 source renderer textual contract (`result={widget}` versus the intentional `result={viewWidget}` bridge to the green R toggle). Updated historical RC192/RC196 checks, added negative mutation tests, preserved the app runtime. RC274 historical inventory, RC275 current. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full RC275 CI and browser verification pending; no assistant commit/push/tag. `docs/RC_CYCLE275_LINKED_RESULTS_UI_CONTRACT.en.md`. 

# Quorivio 0.1.0-dev — RC274 — Inline grading and CI integrity

**RC274:** green/red framed ✓/✕ choices after participant submission, round green R toggle beside results in editor/live/previews, truth config in Format Widget. GitHub CI [42548617989](https://github.com/desalvo/quorivio/actions/runs/42548617989) exposed lockfile mutation from npm install; switch to npm ci, update 33 pre-install ordering tests, scope asset-erasure privacy test to its own route. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full RC274 CI and browser acceptance pending; no assistant commit/push/tag. `docs/RC_CYCLE274_TRUTH_FEEDBACK_CI_FIX.en.md`.

# Quorivio 0.1.0-dev — RC273 — Backup and audit TypeScript fix

**RC273:** fix four API TypeScript errors in the RC272 full CI [42547239843](https://github.com/desalvo/quorivio/actions/runs/42547239843): convert S3 payloads to web-compatible `Uint8Array` for `fetch`, preserve streaming Node WebDAV uploads and `duplex: 'half'` with a narrowly scoped Node/DOM boundary cast, and safely type and validate Express route parameter `id` for audit logging. RC272 becomes an immutable historical inventory, RC273 is current. Local RC270 transport tests and isolated API module typecheck passed; full API build and GitHub CI still need validation. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE273_API_TYPECHECK_HOTFIX.en.md`.

# Quorivio 0.1.0-dev — RC272 — RC241 source contract and inventory gate hotfix

**RC272:** fix strict RC241 per-result style guard to allow RC270 composed pie-color style, retain negative row-format removal detection; archive RC271 inventory, promote RC272 source/ZIP receipt; generalize historical promotion test. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full GitHub CI pending, no assistant commit/push/tag. `docs/RC_CYCLE272_UI_CONTRACT_CI_HOTFIX.en.md`.

# Quorivio 0.1.0-dev — RC271 — Fix release inventory promotion

**RC271:** fix committed RC270 full CI [42535872914](https://github.com/desalvo/quorivio/actions/runs/42535872914) blocked by current inventory referencing RC269. Preserve immutable RC269 historical receipt and create RC271 current inventory + pre-npm regression tests for RC270 backup/audit and Kubernetes wizard. No RC270 runtime changes. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI and storage restore validation pending; no assistant commit/push/tag. `docs/RC_CYCLE271_INVENTORY_CI_PROMOTION.en.md`.

# Quorivio 0.1.0-dev — RC270 — Full backup, LDAP, audit and result charts

**RC270:** PostgreSQL+assets full archive, download and scheduled POSIX/NFS/S3/WebDAV targets, LDAP approval, searchable audit retention and chart options. Its first full CI was blocked at inventory promotion, before new feature testing. **85.25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

# Quorivio 0.1.0-dev — RC269 — Authentication, LDAP, housekeeping and ownership

**RC269:** RC268 full CI [42525045176](https://github.com/desalvo/quorivio/actions/runs/42525045176) and Docker Hub publication [42527052932](https://github.com/desalvo/quorivio/actions/runs/42527052932) green. Auto-login redirect for expired bearer cookies, 12-hour safe stale conversion/orphan cleanup, audited primary owner transfer, opt-in LDAP/LDAPS TLS login/linking and Kubernetes Secret config; sidebar blank-area right-click only; readable mobile editor answers. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; RC269 full CI and live LDAP acceptance pending. No commit/push/tag. `docs/RC_CYCLE269_LDAP_OWNERSHIP_HOUSEKEEPING.en.md`.

# Quorivio 0.1.0-dev — RC268 — Fullscreen, page ordering and phone presentation fidelity

**RC268:** After RC267 green full CI [42516844646](https://github.com/desalvo/quorivio/actions/runs/42516844646) and manual multiarch publication [42518673212](https://github.com/desalvo/quorivio/actions/runs/42518673212), native fullscreen fits the real 16:9 canvas to both viewport axes, keyboard arrows navigate preview, empty thumbnail rail supports page menus and insertion drop zones, QR/results smartphone sizing is bounded, and static/PDF-imported slides automatically stay 16:9 on participant phones on a per-page basis (explicit manual choice and accessible reading preserved). **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full RC268 GitHub CI and cluster validation pending; no commit/push/tag. `docs/RC_CYCLE268_PREVIEW_SIDEBAR_PHONE_FIDELITY.en.md`.

# Quorivio 0.1.0-dev — RC267 — Node CI shell invocation hotfix

**RC267:** Fix committed RC266 full CI [42511888604](https://github.com/desalvo/quorivio/actions/runs/42511888604): a missing shell line continuation executed a `.test.ts` file directly (`Permission denied`, exit 126). Restore one Node command for all three tests; a new dependency-free preflight executes the actual early CI shell block. Editor runtime and Kubernetes wizard are unchanged. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; GitHub RC267 full CI pending; no commit/push/tag. `docs/RC_CYCLE267_CI_NODE_RUNNER_CONTINUATION.en.md`.

# Quorivio 0.1.0-dev — RC266 — Participant canvas legacy CI hotfix

**RC266:** Full CI RC265 [42506410487](https://github.com/desalvo/quorivio/actions/runs/42506410487) failed in an RC173 historical selector under the RC227 pre-npm gate. The current stage background `...slideBackgroundCss(...)` is retained; only outdated tests and an early guard were corrected. All RC265 full-bleed PDF/PPTX import and thumbnails remain. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; GitHub RC266 full CI pending; no commit/push/tag. `docs/RC_CYCLE266_PARTICIPANT_BACKGROUND_CI_FIX.en.md`. **Additional RC266 runtime fix:** allow floating format, page and widget-properties panels to dock at viewport edges with a reachable title strip, and resize them with an accessible pointer/keyboard corner grip. Real Chromium desktop/mobile CSS regression and early CI preflight added. Kubernetes/database/converter unchanged.

# Quorivio 0.1.0-dev — RC265 — Full-canvas raster PDF/PPTX import

**RC265:** The raster PDF/PPTX import dialog now offers `cover` (default, crop edges), `contain` (white letterbox if necessary) and `fill` (forced stretch), default-on suppression of inherited schemes, titles, footers and page numbers, session-scoped page-background image and real thumbnails. RC264 full CI green [42498365156](https://github.com/desalvo/quorivio/actions/runs/42498365156), manual Docker publication succeeded. New full CI RC265 pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE265_PDF_FULL_BLEED_IMPORT.en.md`.

# Quorivio 0.1.0-dev — RC264 — Pillow-independent PDF converter preflight

**RC264:** Committed RC263 full CI [42496843522](https://github.com/desalvo/quorivio/actions/runs/42496843522) stopped at pre-npm converter regression: mocked Poppler, but the synthetic PDF mount tests still invoked Pillow on an intentionally dependency-free runner. RC264 checks exact deterministic fixture PNG bytes in the mount tests without relying on Pillow, while production retains mandatory `Image.verify()` and `Image.load()`; absent Pillow now fails explicitly instead of `UnboundLocalError`. Added early RC264 gate, retained CVE/Trivy security checks. No wizard RC263 or Kubernetes mutation. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; GitHub full CI RC264 pending, no commit/push/tag. `docs/RC_CYCLE264_PILLOW_CI_FIX.en.md`.

**RC263:** Fixed the RC261 CI fixture to simulate Poppler availability while mocking subprocess conversion, independent of host packages. Reconciled Kubernetes API-defaulted `terminationMessagePath`/`terminationMessagePolicy` without weakening strict image, command, secrets, volumes, or security drift validation. Existing probe deployments can use `--sync-disk-monitor` without another PostgreSQL restart. Self-updating standalone wizard RC263. Local tests; GitHub full CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE263_CI_KUBERNETES_DEFAULTS.en.md`.

**RC262:** Added *Server configuration → Disk space and alerts* for asset PVC, conversion scratch and PostgreSQL data volume. App metrics use `statfs`; the read-only `db-disk-probe` monitors the database PVC with actual `df` data. `pg_database_size` is informational, never used for disk-alert percentages. SMTP notifications to approved platform admins trigger at 90% and rearm at ≤85%, with DB-locked cross-replica deduplication and stale samples shown as unavailable. Standalone Kubernetes wizard RC262: new generated internal DB workloads include the probe; existing deployments receive an explicit plan/apply workflow (PostgreSQL restart requires operator acknowledgment), persistent Kustomize overlay and private backups. Focused tests, builds and SHA-256 evidence; GitHub full CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE262_DISK_CAPACITY_MONITORING.en.md`.

---

# Quorivio 0.1.0-dev — RC261 — Converter mount boundary and Trivy

**RC261:** Reproduced RC260 `OSError errno=18` (`EXDEV`) across separate Kubernetes `/tmp` and `/conversions` mounts; atomic conversion stage/output now share one filesystem. Real PDF and PPTX passes locally. GitHub [42486677344](https://github.com/desalvo/quorivio/actions/runs/42486677344) had green production quality and a failed converter Trivy gate from `zlib1g` CVE-2026-76844/CVE-2026-85091; converter Dockerfile requires fixed `deb13u1` with no scanner exemptions. API/UI return a sanitized `conversion_failed` instead of `internal_error`. Standalone wizard safely synchronizes converter-image-only live changes into original Kustomize, with private backups. New RC261 tests and inventory; **RC261 full CI pending**. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE261_CONVERTER_CROSS_MOUNT_AND_ZLIB_CI.en.md`.

# Quorivio 0.1.0-dev — RC260 — Kubernetes `generated` synchronization

**RC260:** Standalone self-updating wizard adds `--generated-dir` and `--sync-generated`: binds converter rollout plans to original Kustomize manifest hashes, synchronizes private token and strategic merge overlay only after successful rollout, supports local-only reconciliation of already-deployed converter, preserves the overlay and token during future regeneration, and leaves DB/PVC/Ingress/Service unchanged. Historical RC259 receipt retained; current inventory RC260. Full CI pending; **85.25%** (43 accepted/17 partial). No commit, push or tag. `docs/RC_CYCLE260_KUBERNETES_GENERATED_RECONCILIATION.en.md`.

# Quorivio 0.1.0-dev — RC259 — Self-updating standalone wizard and PPTX CI guard

**RC259:** RC258 full CI [42480854048](https://github.com/desalvo/quorivio/actions/runs/42480854048), commit `64744e1bb3aec55ba7de4482ed9a05640b4a5376`, failed only one of 2,325 Python tests: a stale text assertion for PPTX-imported projection font. Updated to verify `explicitWidgetFontFamily`, preserving the invalid-font guard. The standalone Kubernetes wizard now updates itself from official `desalvo/quorivio` over HTTPS at startup, exposes `--version`, atomically replaces its own file and re-execs original CLI arguments. Explicit `--no-self-update` for offline operation; RC258 embedded features and rollout guards unchanged. Historical RC258 inventory immutable; new RC259 inventory. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; GitHub full CI pending; no assistant commit/push/tag. `docs/RC_CYCLE259_WIZARD_GITHUB_AUTOUPDATE_AND_PPTX_CI.en.md`.

# Quorivio 0.1.0-dev — RC258 — Standalone Kubernetes wizard and safe rollout

**RC258:** Built on cumulative RC257. Fixed the overly strict `maxUnavailable: 25%` rejection for Kubernetes Deployments with 1–3 replicas (percentage rounded down); actual availability loss and Recreate remain blocked. A single copy of `k8s_wizard.py` now includes its inspected converter upgrade and cluster inspection helpers: new-install manifests, read-only live inventory, token provisioning, sidecar plan and guarded apply require no other Quorivio modules. No database Secret/PVC/Ingress replacement. Standalone fake-cluster integration tests, early CI gate, new RC258 inventory and immutable RC257 historical inventory. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC258 pending; no commit/push/tag. `docs/RC_CYCLE258_STANDALONE_K8S_WIZARD.en.md`.

# Quorivio 0.1.0-dev — RC257 — RC193 font tests and existing Kubernetes converter wizard

**RC257:** RC256 [full CI 42479602496](https://github.com/desalvo/quorivio/actions/runs/42479602496) on commit `9023bff41adf05863b7c2c508f836b012c3e2416` failed in RC193 requiring the obsolete raw `style?.fontFamily||'Arial'` expression. Migrated the historical check to `safeWidgetFontFamily(...)` for answers and submit, retaining editor focus tests. Added an early RC257 preflight scanning historical font assertions and running Node runtime font coverage. No production-code edits. Added an operator guide for the existing-cluster PDF/PPTX sidecar wizard, with token, reviewed plan, server dry-run and explicit patch. Historical RC256 inventory unchanged. **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. GitHub full CI pending; no assistant commit/push/tag. `docs/RC_CYCLE257_K8S_CONVERTER_RC193_CI.en.md`.

# Quorivio 0.1.0-dev — RC256 — Historical Arial CI compatibility

**RC256:** RC255 full CI [https://github.com/desalvo/quorivio/actions/runs/42478213918](https://github.com/desalvo/quorivio/actions/runs/42478213918), commit `22ced8d3f9bd09e228fa63e1034d7f57837867de`, failed in the RC242 historical check that required obsolete `fontFamily:style?.fontFamily||'Arial'`. Updated five historical Python test suites (RC145, RC161, RC194, RC195 and RC242), including footer font and negative mutations, to require validated `safeWidgetFontFamily(...)` instead. Added an early RC256 CI gate also exercising actual RC254 Node font behavior; production RC254 protection unchanged. Historical RC255 inventory immutable; new RC256 receipt. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE256_HISTORICAL_ARIAL_CI.en.md`.

# Quorivio 0.1.0-dev — RC255 — Standalone TypeScript ESM CI correction

**RC255:** Full CI RC254 [42476782314](https://github.com/desalvo/quorivio/actions/runs/42476782314) (`45bf2bea9ed09c82684012ffcaa0925dbaf48dd2`) failed at the RC197 pre-npm Python contract due to `TS5097`: its standalone strict `tsc --noEmit` invocation had not enabled `--allowImportingTsExtensions`, which became required after the RC254 slide-master import of the shared font guard. The actual app and Node's native ESM tests intentionally use explicit `.ts` imports. Updated only the strict test compiler invocation to allow those imports without relaxing `--strict`, and added an early CI regression that executes the exact standalone RC75 compile and Node runtime test for Arial/widget/slide masters. RC254 visual typography safety code remains unchanged; its inventory is historical and RC255 has a fresh source/ZIP checksum closure. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. See `docs/RC_CYCLE255_STANDALONE_TS_ESM_CI.en.md`.

**RC254:** RC253 full CI [42432817088](https://github.com/desalvo/quorivio/actions/runs/42432817088) (`93d029100ef09af4e3fe88119e83db38abc62960`) is green (14 successful jobs). Fixed the residual path for literal `font-family: undefined` in imported/malformed text styles by validating the face before the CSS property reaches any widget renderer: main typography, question answer options, submit, footer number, result overrides, and each inline text mark. Kept intentional Arial/Georgia/Verdana/Tahoma/Trebuchet MS/monospace overrides. The common rich-text component is used by both the page editor and slide-master editor. CI now tests all 20 new-widget style defaults in Node and 14 live text-bearing widgets in each compiled React editor at smartphone and desktop widths. RC253 historical inventory unchanged; RC254 inventory renewed. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE254_ALL_WIDGET_SCHEMA_ARIAL.en.md`.

---

# Quorivio 0.1.0-dev — RC253 — Offline WebSocket isolation for the compiled Chromium editor

**RC253:** Committed RC252 [full CI 42431610890](https://github.com/desalvo/quorivio/actions/runs/42431610890) (`6af6db7e6ad812e20548fba8ce9c0451c26df2fe`) failed only in the compiled React Chromium browser gate: its offline page tried to connect to synthetic `ws://live/` and emitted `net::ERR_NAME_NOT_RESOLVED`. Confined the synthetic WebSocket to an in-memory test-only open/close fixture, explicitly refusing unexpected hosts while retaining strict console/React error assertions and actual title/answer Arial glyph checks. Production code unchanged. TypeScript/Vite and both mobile/desktop Chromium viewports passed locally; GitHub full CI RC253 pending. RC252 historical checksum inventory untouched; fresh cumulative RC253 SHA-256 inventory. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE253_OFFLINE_CHROMIUM_SOCKET.en.md`.

---

# Quorivio 0.1.0-dev — RC252 — Default Arial for new widget questions and answers

**RC252:** Fix the recurring initial Arial face defect at its source: the React rich-text DOM renderer wrote `font-family: undefined` to every unmarked span, which the browser treats as a literal font family and which overrides correct parent Arial styling on new titles and answer choices. The DOM CSS serializer now omits absent properties while preserving independently authored Verdana/Tahoma base faces, Georgia/Trebuchet MS per-character marks and font sizes. Added Node tests and production-compiled React Chromium at 390×844 and 1440×940 covering a real question-widget insertion, title/answer computed fonts, marked overrides and compact studio zoom. Maintainer-committed RC251 passed full CI [42416170735](https://github.com/desalvo/quorivio/actions/runs/42416170735); main multiarch image [42417768823](https://github.com/desalvo/quorivio/actions/runs/42417768823) and converter [42417918195](https://github.com/desalvo/quorivio/actions/runs/42417918195) were published. RC251 historical SHA inventory remains byte-identical; RC252 awaits full CI after maintainer commit. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE252_WIDGET_ARIAL_DOM.en.md`.

---

# Quorivio 0.1.0-dev — RC251 — Public native-scale touch targets and CI recovery

**RC251:** Full GitHub CI [42412981696](https://github.com/desalvo/quorivio/actions/runs/42412981696) for committed RC250 `63e877449bb4821be14292f3f4cf8cc8770922a0` failed in real participant Chromium: root-level 80% zoom reduced authored 44px touch choices to 35.2px physically. Preserve compact studio/editor/master zoom but use native 100% document scale for public `/join/*` and `/screen/*`, hiding the studio zoom controller there. Added Node route tests, Python negative guards and Chromium physical measurements; genuine React/PostgreSQL integration and historical gates remain mandatory. RC250 inventory untouched; full CI rerun is needed. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE251_PUBLIC_LIVE_TOUCH_ZOOM.en.md`.

---

# Quorivio 0.1.0-dev — RC250 — CSS-zoom-aware thumbnail portal

**RC250:** GitHub full CI [42410387603](https://github.com/desalvo/quorivio/actions/runs/42410387603), committed RC249 `cf0a1e45048ad49e6d320eddf610f205e4d4bc53`, passed early guards and independent Chromium CSS checks but failed `ci_browser_editor.py:266` when an expanded thumbnail menu overlapped its own toggle under the 80% root CSS zoom. `getBoundingClientRect()` gives zoomed *visual* coordinates, but fixed-position body portals apply the CSS zoom again. Corrected menu layout coordinates by dividing the final clamped result by the computed document zoom on open, scroll, resize, and root zoom changes; no forced clicks and original compiled React UI acceptance remains mandatory. Added negative Node reproducer, pre-npm contract and 8 real Chromium tests with expanded menu at zoom 64%, 80%, 100%, 120%. RC249 historical; full RC250 GitHub CI pending. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE250_THUMBNAIL_CSS_ZOOM.en.md`.

---

# Quorivio 0.1.0-dev — RC249 — Thumbnail menu trigger-safe anchoring

**RC249:** GitHub full CI [42405687692](https://github.com/desalvo/quorivio/actions/runs/42405687692) for committed RC248 `9027af34f0d8182d12bda366a89e239286b63a41` failed the real Chromium editor because the expanded portaled thumbnail menu intercepted its own toggle. Menu now anchors beside the actual trigger rectangle and repositions after scroll/resize/zoom, preserving keyboard/escape and accessible scroll. Added pre-npm negative guard, Node geometry and real Chromium hit-target acceptance with no forced clicks. RC248 immutable, full RC249 CI pending. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE249_THUMBNAIL_MENU_ANCHOR.en.md`.

---

# Quorivio 0.1.0-dev — RC248 — Actual editor-stage canvas bounds

**RC248:** GitHub full CI [42401914583](https://github.com/desalvo/quorivio/actions/runs/42401914583) for committed RC247 `6a7f8e5eae6a972a218fca4b45348067ef58307d` failed real Chromium editor geometry at 1440×900: canvas ended 15px below the editor stage because RC247 used overall viewport height, ignoring wrapped toolbar/palette rows. Desktop stage is now a size container and canvas width is computed from actual remaining content height (`100cqh`), with both rulers and margin accounted for. Preserve large 16:9 canvas, correct physical viewport coverage and independent mobile scrolling; new pre-npm and multi-zoom Chromium acceptance. Historical RC247 remains immutable; RC248 GitHub CI pending. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE248_EDITOR_STAGE_FIT.en.md`.

---

# Quorivio 0.1.0-dev — RC247 — Editor typography, canvas-first zoom and converter tags

**RC247:** Fix stage-relative independent result font sizes, explicit whole-widget font propagation including nested questions and persistent marks, Arial inheritance for all 20 widget kinds in both editors and correct fullscreen viewport compensation for compact 80%-base app chrome. The 16:9 canvas expands into freed space; dashboard remains full-width. Manual-only converter image publication tags main as `latest` and Git tags as their exact names; the safe wizard accepts both. RC246 retained as historical. Full GitHub CI RC247 pending; no Kubernetes changes. **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. See `docs/RC_CYCLE247_EDITOR_FONT_ZOOM_CONVERTER.en.md`.

---

# Quorivio 0.1.0-dev — RC246 — Existing Kubernetes converter wizard

**RC246:** RC245 source commit c108694705d2bd0d8d8444f7840a944b5913e25d passed full CI GitHub 42382296263 (11/11 mandatory jobs, 14 successful). The primary app image was published with amd64/arm64 in workflow 42385404670 under desalvo/quorivio:sha-c108694705d2 and latest. RC246 extends the live Kubernetes wizard with read-only Deployment discovery, a non-destructive scoped JSON Patch plan for a sidecar PDF/PPTX worker, an explicitly initiated token addition to the existing Secret, separate deliberate apply/rollout with context/UID/resourceVersion validation, and a separate manual-only converter image publisher. No database/PVC/Ingress/Service recreation, credential resets or original Kustomize overwrite. The isolated converter Docker image is NOT included in the prior app publication and must be published explicitly; no real cluster upgrade performed. RC246 full CI and operator sign-off pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE246_EXISTING_K8S_CONVERTER_UPGRADE.en.md`.

---

# Quorivio 0.1.0-dev — RC245 — Compact public phone question acceptance

**RC245:** GitHub full CI [42380437684](https://github.com/desalvo/quorivio/actions/runs/42380437684), committed RC244 `9af6cb4c99f8347c386b59f58ec1eced903928d3`, passed preflight, strict TypeScript, Chromium editor and prior tests, then failed real participant/PostgreSQL Chromium on a stale RC207 minimum question height of 278px. RC241 had intentionally reduced its redundant header by 40px while preserving 44px touch targets. The real participant browser now checks the live response count, touch heights (44px), answer text (18px), compact planner height, exact public stage geometry and presenter-only filtering. Historical RC217 fail-closed mutations updated; new RC245 pre-npm negative contract, Node planner and real Chromium fixture at 320/390/760px added. Production UI unchanged; RC244 immutable, RC245 current, full CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE245_COMPACT_PHONE_QUESTION.en.md`.

---

# Quorivio 0.1.0-dev — RC244 — Enforced Arial root on editor and slide-master widgets

**RC244:** GitHub full CI [42377514266](https://github.com/desalvo/quorivio/actions/runs/42377514266), committed RC243 `a0e7dbcf22b6f73ce8a04caa028ef4745825698e`, passed strict TypeScript but failed RC224 Chromium because slide-master widget descendants still inherited DM Sans. Root widget default is now Arial on both page and master editors; authored custom font overrides remain valid. RC242 browser fixture no longer sets Arial inline on every default widget. Added fail-closed RC244 early regression tests and kept real Chromium RC224/RC242 gates. RC243 immutable historical, RC244 current; GitHub full CI RC244 pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE244_EDITOR_ARIAL_BASELINE.en.md`.

---

# Quorivio 0.1.0-dev — RC243 — React global zoom effect cleanup / strict TypeScript

**RC243:** Full GitHub CI [42376234500](https://github.com/desalvo/quorivio/actions/runs/42376234500) for RC242 commit `f2899cc76320667a442b504d9e89f38c6f1611ff` stopped at the strict React TypeScript check because the global zoom `useEffect` destructor returned the string from `CSSStyleDeclaration.removeProperty`. Replace the expression-bodied cleanup with a void-returning block while preserving global zoom behavior, persistence, and accessibility. New fail-closed RC243 negative guard runs before npm, full TypeScript remains mandatory. RC242 historical, RC243 current; RC243 full GitHub CI pending. Certified **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. See `docs/RC_CYCLE243_ZOOM_EFFECT_TYPECHECK.en.md`.

---

# Quorivio 0.1.0-dev — RC242 — Arial widget defaults, compact slide-master ribbon and global zoom

**RC242:** Starting from RC241, all text descendants on the page and slide-master canvases inherit Arial by default, preserving authored custom typefaces. The scheme Save and status action is kept in one sticky compact row with reduced buttons, while other commands can scroll horizontally on narrow devices. A persistent global zoom controller (70–150%, 10% steps, reset to 100%) is displayed across login, public pages, dashboard, presenter and both editors, including portaled windows. Added early CI tests and real Chromium fixture at 390/760/1440px. RC241 becomes historical, RC242 is current. GitHub full CI pending; certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE242_WIDGET_ARIAL_ZOOM.en.md`.

---

# Quorivio 0.1.0-dev — RC241 — Result typography, phone editor parity and numeric format controls

**RC241:** Building on the RC240 cumulative package, implemented independently persisted result-row typeface/size/colour, uniform final-word typography, more compact automatic phone question height and identical 390px insets in edit/rehearsal, a common 1280×720 presenter preview stage, and editor cut/copy/paste/info/undo/redo toolbar actions. All numeric inputs in **Formato widget**, including independent result rows, retain a keyboard-editable draft until Enter/blur and expose explicit increment/decrement buttons. Added tests and fail-closed early CI gate. RC240 immutable historical. The verified full GitHub RC239 campaign is the last acknowledged green run; RC241 integrated Chromium/TypeScript checks still pending. Certified **85.25%** (43 accepted/17 partial); independent operator sign-offs remain outstanding. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. See `docs/RC_CYCLE241_EDITOR_RESULT_FORMAT_PHONE.en.md`.

---

# Quorivio 0.1.0-dev — RC240 — Verified full-CI reconciliation and safe operator evidence

**RC240:** Maintainer-committed RC239 `0594b72806a7b6bf27de07a5fb2856747c8fd68d` has **full GitHub CI green** [42284582481](https://github.com/desalvo/quorivio/actions/runs/42284582481): 14 jobs succeeded, 3 publication jobs skipped as intended, 11/11 required RC campaign jobs green. The ledger's latest-verified pointer now references an auditable job receipt while the old Oct 2026 evidence remains pinned as historical. Hardened private independent-review evidence import with NOFOLLOW pinned regular inodes, mutation/replacement detection, destination hash verification and atomic cleanup; added fail-closed pre-npm negative regressions. No application UI or API behavior changed. **External independent sign-offs are still absent: 85.25% certified (43 accepted/17 partial)** and formal RC remains blocked. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE240_FULL_GREEN_EVIDENCE.en.md`.

---

# Quorivio 0.1.0-dev — RC239 — Explicit widget-format Chromium lifecycle

**RC239:** GitHub full CI [42274460486](https://github.com/desalvo/quorivio/actions/runs/42274460486) for RC238 commit `e1f7d2f234a712a112f98b23e3774905825a28d8` passed real Chromium/PostgreSQL editor autosave, merge, and JSON export, but next RC193 fixture timed out seeking `Ambito della formattazione` in the inspector instead of RC223's explicit contextual format window. RC239 closes the inspector, uses the widget context menu to open **Formato widget**, scopes all font operations to the visible toolbar, adds pre-npm fail-closed regression and retains live browser acceptance. Production app unchanged; RC238 historical, RC239 current, full GitHub CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. `docs/RC_CYCLE239_CONTEXTUAL_FORMAT_CHROMIUM.en.md`.

---

# Quorivio 0.1.0-dev — RC238 — Participant smartphone default / Chromium lifecycle

**RC238:** GitHub full CI [42269302109](https://github.com/desalvo/quorivio/actions/runs/42269302109), committed RC237 `4c4b7ee0451e0a20abb791da2a0ea585eddc8f63`, failed in real Chromium participant/PostgreSQL acceptance: the historical browser fixture expected faithful 16:9 by default on the 390px touch device, while RC227 correctly defaults to smartphone mode. RC238 checks the real device default, explicitly selects 16:9 for desktop/mobile authored-coordinate comparison, and repeats both checks after mobile reload. Reconciled historic RC176 mode-order detection, added fail-closed early RC238 negative regressions, and kept real Chromium/PostgreSQL acceptance mandatory. No application runtime changes; RC237 historical, RC238 current. GitHub full CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE238_PARTICIPANT_PHONE_CHROMIUM.en.md`.

---
# Quorivio 0.1.0-dev — RC237 — Scoped rename action CI regression

**RC237:** GitHub full CI [42256926397](https://github.com/desalvo/quorivio/actions/runs/42256926397), commit `910c60216d9e18c7602a47070a5d822588f1194f`, failed in the early RC218 negative mutation guard: the locator `actions=` was accidentally satisfied by RC236 `export_actions=`. The check now requires the complete assignment line. Added mandatory RC237 negative tests, retaining title-only persistence and PostgreSQL/Chromium acceptance. No application runtime changes, no tests disabled. RC236 becomes historical, RC237 is current. Integrated GitHub CI pending. **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE237_RENAME_ACTION_SCOPE.en.md`.

---
# Quorivio 0.1.0-dev — RC236 — Browser page-action disclosure reconciliation

**RC236:** Full CI [42252842551](https://github.com/desalvo/quorivio/actions/runs/42252842551), commit `98a3a39c15aa83deaab722f1ed872f0f7ff9883e`, failed in the authenticated Chromium editor because it queried `Nuova pagina prima` in a closed native `<details>` group. Updated the browser's create/import/export disclosure interactions and a second export after reload, plus PostgreSQL Chromium export. The application source is unchanged. Added mandatory pre-npm RC236 mutation tests; RC224 native Chromium menu fixture passes all four viewport cases. RC235 historical receipts unchanged. GitHub integrated CI pending; **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE236_THUMBNAIL_MENU_DISCLOSURES.en.md`.

---
# Quorivio 0.1.0-dev — RC235 — Cross-cycle responsive browser compatibility

**RC235:** Full CI [42249042835](https://github.com/desalvo/quorivio/actions/runs/42249042835), commit `774c8431972fdff1a73ad780352c1cf6550e17ad`, passes the former RC233 palette-overflow test but fails the historical RC226 Chromium assertion at 320 px: it demands horizontal widget scrolling, explicitly superseded by RC234's vertically wrapped palette. Reconciled the historical browser fixture with production-like icon wrappers and required single-column geometry, horizontally scrollable page thumbnails, bounded horizontally overflow-free palette, vertical scrolling and last-tool reachability. Browser RC226 4/4, RC171 3/3 and RC234 9/9 locally pass. Also reconciled RC143's pre-tabbed formatter fixture with its actual `role=tabpanel` semantics and RC178's desktop-only left-filmstrip assertion with RC226's mobile top filmstrip; both historical browser tests now pass. Pre-npm mutation-tested RC235 guard added, and historical receipts preserved. Application CSS/TypeScript unchanged. RC235 full CI pending. Certified **85.25%** (43 accepted/17 partial), unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. Details: `docs/RC_CYCLE235_RESPONSIVE_BROWSER_COMPAT.en.md`.

---
# Quorivio 0.1.0-dev — RC234 — Responsive editor palette Chromium correction

**RC234:** Full GitHub CI `42245983528` at RC233 commit `d744de0eac508c5e6196e97315c09aa388c55985` failed real Chromium at 620 px: the palette overflowed 1198 px within a 608 px container. Resolved RC226/RC171 CSS cascade conflict by restoring vertical wrapping, bounded height and no horizontal overflow in the one-column mobile editor. Added RC234 real Chromium regression at nine widths (320–1440 px), mutation-tested CSS/source contract, and mandatory workflow verification. RC233 is historical, RC234 current. RC234 full CI pending; certified **85.25%** (43 accepted/17 partial), unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE234_PALETTE_RESPONSIVE.en.md`.

---
# Quorivio 0.1.0-dev — RC233 — Linked-results TypeScript compile gate fix

**RC233:** GitHub CI `42241665883` for RC232 (`68391862f85036cf0327e511afbfd5ff0db5da2e`) reached the strict frontend TypeScript gate and failed on seven TS2339 references to `showSourceTitle`, `showSourceAnswers` and `showCorrectAnswers` in `apps/web/src/main.tsx`, because the typed editor history omitted these existing canonical `PageDesign` keys. RC233 adds them to the narrow `Pick<>`, retaining strict typing and preserving presenter-only answer truth. Added RC233 pre-npm type contract regression; RC232 remains historical and RC233 is current. CI integration pending; last confirmed all-green RC219 `42197607753`. Certified **85.25%** (43 accepted / 17 partial), unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE233_LINKED_RESULTS_TYPECHECK.en.md`.

---
# Quorivio 0.1.0-dev — RC232 — Native converter CI dependency order correction

**RC232:** Full GitHub CI run `42237834439` for RC231 (`86721afdd9ebed4ee9158d5770d7e4535c3b77a8`) stopped at the RC229 pre-npm legacy consolidation stage: the 35-case real PDF/PPTX converter boundary module ran before installing Poppler, ReportLab and LibreOffice, producing 6 errors and 3 failures in the 101-test step. RC232 keeps pure-source tests before npm, moves the real conversion boundary suite after native/Python dependencies and adds a fail-closed ordering preflight. Historical RC231 remains pinned; RC232 is current. No application logic or policy change. Integrated CI RC232 pending; last confirmed full-green RC219 `42197607753`. Certified **85.25%** (43 accepted/17 partial), unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. Details: `docs/RC_CYCLE232_CONVERTER_CI_DEPENDENCIES.en.md`.

---
# Quorivio 0.1.0-dev — RC231 — Python CI import path preflight repair

**RC231:** GitHub full CI run `42233651517` on RC230 commit `3f8aa5b3111cd5990bf3a6dc953eac27789656cf` failed before dependencies because `tools.verify_rc_current_inventory` imported its sibling helper as an unqualified module while unittest was invoked from the repository root without `PYTHONPATH`. The importer now adds its own tools directory to `sys.path` before loading sibling verifiers, in both module and script invocation modes. Added independent no-PYTHONPATH subprocess regression checks before npm, promoted RC231 as the sole current manifest and preserved RC230 as historical; no runtime application behavior changed. Full GitHub CI RC231 pending, last verified full green RC219 `42197607753`. Certified **85.25%** (43 accepted/17 partial), unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. Details: `docs/RC_CYCLE231_IMPORT_PATHS.en.md`.

---
# Quorivio 0.1.0-dev — RC229 — Global Python discovery reconciliation

**RC229:** After RC227 commit, CI run `42226572219` failed the historical RC225 gallery assertion (fixed in RC228). Additional ZIP-only full Python discovery (2,168 tests) revealed 9 failing historic checks and 20 missing-Git-related errors. Updated six stale frontend contracts and one converter fake-fixture check; restored actionable sanitized background upload errors in the shared named-upload route. New pre-npm 101-test gate passes locally; 29 Python gallery/editor tests, 101 Python RC229 acceptance tests, 398 web Node and 628 API Node tests pass after consolidation. Integrated GitHub CI RC229 not yet run. Last complete green RC219 `42197607753`; **85.25%** certified (43 accepted, 17 partial), no advancement. `rc_strict=false`, `publish_image=false`, `publish_latest=false`, no assistant commit/push/tag. `docs/RC_CYCLE229_GLOBAL_DISCOVERY_RECONCILIATION.en.md`.

---
# Quorivio 0.1.0-dev — RC228 — Historical gallery CI hotfix

**RC228:** User committed RC227 (`ec9de12e8f7e39cbc90d573bc2758b7fdf034ce2`); full CI run `42226572219` fails the RC225 pre-npm test because the old schema `label` prop no longer exists in the committed RC227 portaled gallery. Fixed the historical test to assert accessible modal structure and selection instead, added negative-mutation compatibility tests and an early CI step. No production behavior changed. Full GitHub CI RC228 pending; last full green RC219 `42197607753`. Certified **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. `docs/RC_CYCLE228_CI_GALLERY_CONTRACT.en.md`.

---
# Quorivio 0.1.0-dev — RC227 — Accessible master backgrounds and phone rotation

**RC227:** The slide-master ribbon now has a single icon+caption+tooltip **Backgrounds** command, opening a named-thumbnail gallery in a keyboard-accessible, viewport-bound dialog with Escape/focus restoration. Participant smartphone mode tracks viewport/pointer changes until one of the three explicit view modes is manually selected. All 398 frontend Node tests, 34 focused Python tests, four representative Chromium modal viewports and TSX syntax parsing pass. Compiled React, PostgreSQL integration and GitHub full CI RC227 remain pending. Last full-green CI RC219 `42197607753`; certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. See `docs/RC_CYCLE227_MASTER_BACKGROUND_PHONE_ROTATION.en.md`.

---
# Quorivio 0.1.0-dev — RC226 — Mobile studio and master ribbon

**RC226:** Master Insert/Align/Distribute controls use icon+caption+tooltip; master widgets match page editor icons and accents. Participant phone layout is selected automatically on phone-size devices, with manual override. Mobile-only responsive administration/session list/dashboard/presenter, one-column page editor and bounded master ribbon; desktop unaffected. Local API 628, web 394, Python 30 and four Chromium CSS viewport fixtures pass; full React/CI still required. Last all-green RC219 `42197607753`, certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. `docs/RC_CYCLE226_RESPONSIVE_STUDIO.en.md`.

---
# Quorivio 0.1.0-dev — RC225 — Named attachments and visual background pickers

**RC225:** Attachment and background uploads preserve original filenames, detect case-insensitive collisions, request explicit confirmation for numbered copies, and support rename/delete with correct HTTP 204 refresh. The master canvas now renders its global background; all background selection flows use named image thumbnails. Portable sessions retain referenced file labels and background copies survive library deletion. API 628, web 390, targeted Python and Chromium CSS tests green. Last all-green CI RC219 `42197607753`, RC220–225 pending. Certified **85.25%** (43 accepted, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`, no commit/push/tag. See `docs/RC_CYCLE225_ASSET_LIBRARY_AND_SCHEME.en.md`.

---
# Quorivio 0.1.0-dev — RC224 — Viewport-safe thumbnail menu and Arial defaults

**RC224:** Redesigned the portaled page thumbnail context menu with accessible collapsible action groups and a dynamic viewport-relative height that remains reachable from every thumbnail. Audited Arial defaults for all 20 widget kinds in page and schema editors, preserving custom master/widget fonts. Local 625 API, 390 web, 54 Python, 4 viewport Chromium fixtures green. Last full-green CI RC219 `42197607753`; RC220–224 await integrated CI. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE224_THUMBNAIL_MENU_AND_ARIAL.en.md`.

---
# Quorivio 0.1.0-dev — RC223 — Contextual widget formatting and layout fixes

**RC223:** Format opens only from the widget context menu and uses compact Text/Borders/Effects/Content/Links tabs; footer respects authored left/center/right and top/middle/bottom alignment; QR URL stays on one scrollable line; connected-participant counter scales to its own box. Verified local API/frontend tests and Chromium geometry fixtures. Last all-green full CI RC219 `42197607753`; RC220–223 pending. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE223_CONTEXT_FORMAT_AND_STAGE_LAYOUT.en.md`.

---
# Quorivio 0.1.0-dev — RC222 — Compact widget formatting and editor answer parity

**RC222:** The floating widget-format panel is compact (real Chromium CSS checks ~101px at 1440/390px) and scrolls horizontally on phones; per-result text options are accessible in an expandable section. Editor single/multiple answer options now wrap across lines, use Arial by default and inherit whole-widget font selections, including independent subquestions and existing rich-text marks. RC219 is last full-green GitHub CI (`42197607753`); RC220–222 await integrated validation. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE222_EDITOR_FORMAT_PARITY.en.md`.

---
# Quorivio 0.1.0-dev — RC221 — Private result grading and partial PDF editing

**RC221:** RC221 adds presenter-only truth switches, per-question/option/result text styles, and pre-import choice of image-fidelity versus partial editable PDF/PPTX conversion. Last full green RC219 run `42197607753`; RC220/221 await full CI. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE221_RESULTS_GRADING_AND_PDF_IMPORT.en.md`.

---
# Quorivio 0.1.0-dev — RC220 — PDF converter administration and linked-results formatting

**RC220:** RC219 fully green on GitHub run `42197607753`: 14 successful jobs (three final-image/publication jobs skipped). RC220 adds a platform-admin panel for an isolated PDF/PPTX worker with readiness checks, deployment prerequisites and persistent enable/disable control; separately configurable linked source title and answers, with bullet-prefixed bold responses and distinct customizable question colour. New full RC220 CI still pending. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push or tag. See `docs/RC_CYCLE220_PDF_WORKER_AND_LINKED_RESULTS.en.md`.

---
# Quorivio 0.1.0-dev — RC219 — Full Python discovery and historical contract reconciliation

**RC219:** RC218 full CI (`42194028262`) reached the global `unittest discover` suite (2,115 cases: four failures and two import errors). Fixed two RC214 helper imports that broke under bare-module discovery and four stale contracts for unsaved page navigation, shared footer-number formatting, and independent answer underline/strikethrough. Added fail-closed negative mutations and early pre-npm testing in both import modes; application runtime unchanged. Full RC219 CI pending; last fully green RC203. Certified **85.25%** (43 accepted, 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE219_FULL_DISCOVERY_RECONCILIATION.en.md`.

---
# Quorivio 0.1.0-dev — RC218 — Real PostgreSQL thumbnail rename browser recovery

**RC218:** The RC217 full CI (run `42191917542`) passed earlier checks but failed in real Chromium/PostgreSQL editor acceptance: the script expected `Rinomina pagina` exactly, while RC206 shows `Rinomina pagina (R)` or the selected-pages variant. The browser now matches the anchored accessible name **inside the portaled page-menu group**. Added early negative-mutation contract checks; no runtime modifications. Full RC218 CI pending; last fully green RC203 (`42110429701`). Certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag. See `docs/RC_CYCLE218_REAL_EDITOR_THUMBNAIL_RENAME_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC217 — Dynamic public mobile page geometry

**RC217:** RC216 full CI `42150766799` failed real Chromium participant phone acceptance because its 998px fixed height predates RC207 44px answer rows (new legitimate height 1028px). Browser acceptance now uses computed bounds of seven visible public widgets and checks margins, gaps, footer and absence of phantom private-widget space. RC168/169/177 historical assertions reconciled, pre-npm negative Python/Node checks and local 390/1440 Chromium pass; integrated RC217 CI pending. No app runtime changes; last green RC203; certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag. See `docs/RC_CYCLE217_PUBLIC_PHONE_DYNAMIC_HEIGHT.en.md`.

---
# Quorivio 0.1.0-dev — RC216 — Chromium auth-recovery login

**RC216:** Run `42145939288` failed a compiled browser recovery check after a mock 401: the actual sign-in form was present but the historical selector `main.narrow` was obsolete. Replaced with accessible login heading/input/button assertions; preserved protected-editor exclusion and restoration after authentication without cookie clearing. Early pre-npm negative-mutation gate, no application runtime changes. Full RC216 CI pending; last full-green RC203. Certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE216_AUTH_RECOVERY_BROWSER_LOGIN.en.md`.

---
# Quorivio 0.1.0-dev — RC215 — Chromium result glyph alignment

**RC215:** Full RC214 run `42144060435` failed an RC141 Chromium false positive comparing an `output` element box to a text glyph range (2.076 px difference). Fixed glyph-to-glyph alignment checks while preserving wrapping and accessibility. Added negative Chromium offset assertion and pre-npm contract test. Application code unchanged. RC215 full CI pending; last full-green RC203. Certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE215_CHROMIUM_RESULT_GLYPH_ALIGNMENT.en.md`.

---
# Quorivio 0.1.0-dev — RC214 — Thumbnail selection CI and Escape focus

**RC214:** RC213 full CI `42142002249` failed RC106 obsolete inline thumbnail click assertion. Reconciled three historical tests with Ctrl/Cmd multi-selection and single-click navigation; fixed restoring keyboard focus to the thumbnail trigger after Escape. New RC214 pre-npm regression and negative mutations, with historical checks preserved. Full RC214 CI pending; last full-green RC203 `42110429701`. Certified **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE214_THUMBNAIL_SELECTION_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC213 — Frontend page-order hook typecheck recovery

**RC213:** RC212 full CI `42140973603` stopped at strict TypeScript TS2448/TS2454: `pageOrderPending` was read in a thumbnail-keyboard effect dependency before initialization. Moved the existing React state hook into unconditional `App()` state declarations, kept all page actions unchanged, added pre-npm fail-closed mutation coverage, and retained the mandatory strict TypeScript gate. Integrated RC213 full CI pending; last green RC203 `42110429701`. Certified **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE213_PAGE_ORDER_TYPESCRIPT_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC212 — Private participant snapshot CI reconciliation

**RC212:** RC211 full CI `42140039942` failed RC185 preflight: a historical assertion confused internal `presenter_activity_id` use for shared footer numbering with exposing that ID to participants. Repaired the test and the function boundary, added fail-closed Python mutations and four Node behavioral tests executing the actual public snapshot function. No runtime or authorization changes. Full RC212 CI pending; last full-green RC203 `42110429701`. Certified **85.25%** (43 accepted, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE212_PARTICIPANT_PROJECTION_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC211 — Presenter numbering CI reconciliation

**RC211:** RC210 full CI `42139200296` stopped at the RC195 Python preflight: two historical tests expected the audience page ordinal rather than the current visible presenter page ordinal for the footer. Also repaired the related RC91 contract; introduced fail-closed RC211 mutation tests and an early preflight. No app-runtime, DB, or authorization changes. Version `0.1.0-dev`; certified **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC211 full CI pending; last fully green RC203 `42110429701`. No commit/push/tag. See `docs/RC_CYCLE211_PRESENTER_NUMBERING_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC210 — Historical thumbnail rename CI reconciliation

**RC210:** The RC209 full CI (`42138018546`, quality job `127630992928`) failed in early RC197 Python preflight because an October source-contract test expected obsolete `void renameCanvasPage(a)` instead of the RC206 selection-aware `renameSelectedPages(a.id)`. Updated the historic test to assert that menu, keyboard and ordered multi-selection paths delegate to the original authorized title-only API. Added a fail-closed RC210 regression with negative mutation, and registered it before expensive CI. The previously failing CI group now passes locally (35 Python tests); 3 new RC210 tests also pass. Application runtime, DB, security policy and version unchanged; full RC210 CI pending, most recent complete green RC203 `42110429701`. Certified **85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. Details: `docs/RC_CYCLE210_THUMBNAIL_RENAME_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC209 — Reset/delete sessions from Open Session list

**RC209:** Continuing from RC208, primary owners can reset active, paused or closed sessions to ready and permanently delete sessions directly from the Open Session list, without loading the dashboard. Confirmation and single-flight execution, server authorization, navigation-only state cleanup without cookie deletion, retained authored pages, rotated access code and wiped statistics. Disposable PostgreSQL lifecycle coverage now includes closed-to-ready reset. Node API 616/616, web 368/368, Python RC71/208/209 18/18 green. Integrated React typecheck and full CI RC209 pending; last complete green RC203 run `42110429701`. Certified **85.25%** (43 accepted/17 partial gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE209_SESSION_LIST_ACTIONS.en.md`.

---
# Quorivio 0.1.0-dev — RC208 — Active-session restoration and nonblank dashboard recovery

**RC208:** Starting from the RC207 cumulative, addressed the blank/frozen owner dashboard when reopening an already-running session. Authentication is checked before owner live WebSocket or session requests; the initial `/auth/me` and owner session snapshot have 12-second bounds, with a visible retry/return-to-sessions UI and automatic capped retry for transient failures. Expired authentication returns to the login view without erasing cookies; inaccessible or deleted sessions clear only the tab-local workspace route. Invalid/cross-session WebSocket snapshots cannot poison the dashboard, and missing optional statistics are normalized. A single unexpected React rendering crash automatically clears stale workspace routing and remounts once, with a visible non-destructive recovery fallback. QR polling remains live but has a 9-second per-request timeout and retains cache invalidation on URL rotation. Added Node tests, Python preflight and Chromium fixture scenarios for active-session restore, rotated code, 503 recovery, and 401 reauthentication. Chromium, integrated PostgreSQL and full GitHub CI for RC208 remain to be certified. Last independently verified full-green baseline: RC203, run `42110429701`; RC204–RC207 cumulative changes remain included. Certified **85.25%** (43 accepted/17 partial gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push or tag. Read `docs/RC_CYCLE208_SESSION_RECOVERY.en.md`.

---
# Quorivio 0.1.0-dev — RC207 — Smartphone question readability

**RC207:** Fixed 390px smartphone question typography across editor, rehearsal and public participant view: default 22px title, 18px choices/free-text/buttons, minimum 44px interactive rows/buttons, authored overrides retained, 255-character options reserve wrapped space. Inline rich-text marks no longer shrink to 390/1280 of desktop. Source and live Chromium fixture, 616 API, 360 web and 40 focused Python tests pass. Full Vite typecheck missing local `vite/client`, full CI RC207 pending; most recent verified full-green RC203 `42110429701`. Certified **85.25%** (43 accepted/17 partial gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push or tag. Details: `docs/RC_CYCLE207_SMARTPHONE_READABILITY.md`.

---
# Quorivio 0.1.0-dev — RC206 — Page selection, numbering, results and image library

**RC206:** continuing from cumulative RC205, presenter footer page numbers count only presenter-visible pages and are shared by all synchronized audience views, eliminating gaps. Ctrl/Cmd+click permits multiple thumbnail selection; **D** duplicates, **R** renames and **Backspace** deletes selected pages with a single confirmation for group deletion, while text fields and the canvas are protected from shortcut interception. The thumbnail context menu uses a viewport-bounded, independently scrollable document portal, so every action remains accessible. Question choices accept up to 255 characters in UI/API. Results bar rows have clearer spacing and count badges. Canvas contextual library controls rename user-owned background images and allow deletion only when no slide/master references remain, including legacy copies identifiable by SHA-256; controls are also present in the scheme editor. Local Node API 616/616, frontend 356/356 and 24 focused Python regressions passed; TypeScript syntax parsing passed; full React/TypeScript build, Chromium/PostgreSQL, visual editor/preview typography parity and RC206 GitHub full CI remain unverified. Latest fully green CI: RC203 (`42110429701`) including verified multiarch Docker Hub publication. Certified completion **85.25%** (43 accepted/17 partial gates). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, or tag. Details: `docs/RC_CYCLE206_PAGE_SELECTION_AND_NUMBERING.md`.

---
# Quorivio 0.1.0-dev — RC205 — Editor and master widget consistency

**RC205:** Starting from RC204 cumulative (last full GitHub CI verified green for committed RC203, run `42110429701`), restored shared Arial font-family/face/size/color editing in the canvas and scheme editor for titles, questions, answer options, send buttons and footer page numbers. One common typography selector changes the chosen scope; removed redundant answer/submit/page-number font size selectors. Fixed free-text reversal after switching to single/multiple choice, multiline answer wrapping, true/false selection guidance and cross-page source question/sample results in the editor. Made the footer format palette compact and scrollable. PDF/PPTX thumbnail imports now save a full-slide image canvas widget rather than an invisible legacy media-only page, open the first imported page after confirming pending edits, report conversion errors visibly and maintain image fidelity in PPTX export without duplicate raster pixels. Conversion requires a configured isolated worker (no unsafe fallback). Targeted tests and TypeScript syntax parsing pass; full React/Chromium/PostgreSQL CI is pending. **85.25%** remains certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE205_EDITOR_WIDGET_CONSISTENCY.en.md`.

---
# Quorivio 0.1.0-dev — RC204 — Anonymous export cohort safeguards

**RC204**: Starting from committed full-CI-green RC203 (GitHub run `42110429701` with native multiarch Docker Hub publication), anonymous CSV/XLSX exports now suppress answer buckets with fewer than five distinct participants, count unique respondents instead of repeat submissions, never treat missing subject IDs as independent evidence, and use filenames that do not expose session join codes. UI explains the suppression rule; identifiable export remains primary-owner-only. Node API 615/615 and frontend 352/352 locally passed including the final focused XLSX test. Full RC204 GitHub CI pending; external GDPR/operator sign-offs remain required. **85.25%** certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. Details: `docs/RC_CYCLE204_ANONYMOUS_COHORTS.en.md`.

---
# Quorivio 0.1.0-dev — RC203 — Editor palette grid track recovery

**RC203**: Maintainer CI run `42107111552` / job `127524721412` passed Python dependency staging, frontend/API builds and Node suites, but failed at Chromium editor mock: RC200 compact header override replaced the required three-row editor grid with two tracks, yielding a 140px widget catalog inside a 122.77px rail and a desktop canvas exceeding the viewport. Restored three grid tracks across desktop/tablet/phone, reserved extra canvas height, expanded Chromium breakpoints and added pre-npm RC203 negative-mutation regression. Full RC203 CI pending; last full green RC199 `42096705867`. **85.25%** certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE203_EDITOR_GRID_RECOVERY.en.md`.

---
# Quorivio 0.1.0-dev — RC202 — Python dependency staging CI repair

**RC202:** The maintainer committed RC201 (GitHub Actions run `42105427044`, production-quality job `127518865236`), which failed in the early release-header step because two native RC200 PowerPoint tests imported `pptx` and `PIL` before Python conversion dependencies were installed. Split the four dependency-free source checks from the two real image/PPTX roundtrip checks; run native checks after explicit `python-pptx`/Pillow installation and import verification, add RC202 staging regression. No application/QR runtime changes. Local targeted tests pass; full RC202 CI pending, last full green RC199 `42096705867`. **85.25%** certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE202_CI_DEPENDENCY_STAGING.en.md`.

---
# Quorivio 0.1.0-dev — RC201 — Live QR synchronization

**RC201:** From RC200 cumulative, fixed automatic participant QR/link refresh after session URL rotation: owner live sockets survive reset, invalid public sockets close, dashboard and widgets fetch canonical URLs with 12-second polling, focus/online refresh, revisioned images and fail-closed behavior; shared configured origins stay consistent across replicas. Local 4 executable QR state tests and 21 QR/lifecycle Python checks green. RC200/RC201 integrated CI pending; last verified full green RC199 `42096705867`. **85.25%** certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE201_LIVE_QR_SYNC.en.md`.

---
# Quorivio 0.1.0-dev — RC200 — Editor import/export and portable session

**RC200:** Starting from RC199 (full GitHub Actions CI green, run [42096705867](https://github.com/desalvo/quorivio/actions/runs/42096705867)), reorganized the editor title and primary owner beneath the action row, removed the duplicate scheme button, added thumbnail-menu PPTX/PDF insertion after selected page, improved standalone cross-owner `.quo` including raster slide assets, introduced PDF export and privacy-scoped CSV/XLSX statistics. Focused Node/Python checks passed; RC200 integrated CI pending. **85.25%** certified (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE200_EDITOR_PORTABILITY.en.md`. 

---

# Quorivio 0.1.0-dev — RC199 — Early release-header and cumulative package preflight

**RC199:** CI run [#299](https://github.com/desalvo/quorivio/actions/runs/42094437419), job `127480690817`, stopped at the early active release-header check: RC198 English and Italian development-status summaries omitted explicit release safety flags. Restored the required flags in all four RC199 active bilingual headers, preserved RC198 as historical text, added an early regression fixture for exactly this omission, and made the RC199 ZIP verifier reject an archive whose embedded headers are stale/incomplete. Source and ZIP checks are required before uploading. No application/runtime behavior changed; full GitHub CI pending. Certified **85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE199_RELEASE_HEADER_CI_FIX.en.md`.

---

# Quorivio 0.1.0-dev — RC198 — Answer underline and strikethrough

**RC198:** independently validated API/editor answer decoration in whole-widget and answers scopes, backward-compatible with existing project styles. **605/605** API and **348/348** frontend Node tests green. RC197 GitHub #298 still in progress at last check; RC198 CI not started. Certified **85.25%** (43 accepted/17 partial); version and release settings unchanged. No commit/push/tag. `docs/RC_CYCLE198_ANSWER_DECORATION.en.md`.
---

# Quorivio 0.1.0-dev — RC197 — Kubernetes Python integration contract reconciliation

**RC197:** GitHub run #297 (`42085779348`) failed in the Kubernetes Python step after 2,024 tests (six stale historical assertions). Reconciled and moved early before npm the independent rehearsal page, smartphone, reaction, typography and typed subquestion checks. No runtime changes. Full Python `2,027` run: `2,026` passed (1 skipped), targeted `35/35`, API Node `603/603`, frontend Node `345/345` green; full CI pending. Certified **85.25%**, 43 accepted/17 partial; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Last published baseline RC190. No commit/push/tag. `docs/RC_CYCLE197_KUBERNETES_PYTHON_RECONCILIATION.en.md`.

---

# Quorivio 0.1.0-dev — RC196 — React compilation and cross-page results typing

**RC196:** GitHub run #296 (`42081815639`) failed during React/TypeScript compilation after passing early checks and 345 frontend tests: missing `linkedResultQuestion` import (`TS2552`) and omitted `showSourceQuestion` editor field type (two `TS2339`). Fixed both, introduced frontend strict typecheck immediately after npm and a pre-npm regression contract. Local frontend/API Node suites pass; integrated Vite/Chromium/PG CI pending. No new gate promotions, **85.25% certified**, 43 accepted/17 partial; last published green RC190. No commit/push/tag. See `docs/RC_CYCLE196_FRONTEND_RESULTS_TYPES.en.md`.

## Previous cycle RC195

# Quorivio 0.1.0-dev — RC195 — Centralized master font CI reconciliation

**RC195:** reconciles the RC161 historical source-string check with centralized Arial title/footer defaults and authored font override paths after RC194. Adds early RC195 Python/Node behavior and negative-mutation guards; no runtime changes. Additional outdated historical checks of dual-page rehearsal, mobile typography, audience timer and page numbering were also reconciled. GitHub run `42074647393` failed at step 14 RC161, before npm; ClamAV passed. Latest full green and published baseline RC190 (`42027634427`/`42032833536`). Certified **85.25%**, 43 accepted/17 partial; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag. See `docs/RC_CYCLE195_CENTRALIZED_FONT_CI_RECONCILIATION.en.md`.

## Previous cycle RC194

# Quorivio 0.1.0-dev — RC194 — Question defaults, long choices and text continuity

**RC194:** Fixed question/quiz Arial default with bold 22 title vs regular 16 choices, long-answer multi-line wrap in all surfaces, whole-widget font family propagation through answer and independent-question runs, preserved highlighted DOM selection after formatting, and inherited previous-character typography on subsequent insertion. Frontend 342/342 and API 603/603 Node tests green; Chromium computed-style proof at 1440/390 px. Post-commit integrated React/PostgreSQL CI pending. Last fully green and published source remains RC190 (runs `42027634427` and `42032833536`). Certified **85.25%** (43 accepted, 17 partial); no commit/push/tag. See `docs/RC_CYCLE194_QUESTION_TEXT_TYPOGRAPHY.en.md`.

## Previous cycle RC193

# Quorivio 0.1.0-dev — RC193 — Resilient editor focus and whole-widget font fidelity

**RC193:** RC193 fixes intermittent input focus jumps without requiring browser reload: a rich-text field only restores its own selection while focused, clears old caret positions on blur, and skips unnecessary DOM replacement on sibling edits. Widget Format now offers a directly editable numeric font size (10–96) with explicit up/down arrows in all scopes; answer options and independent questions honor the authored Arial default and whole-widget font styles despite legacy CSS overrides. Frontend/API Node and targeted Python regressions green; real compiled React/PostgreSQL/Chromium focus acceptance runs in CI, not certified locally. RC192 cumulatively retained, last full green RC190 run `42027634427`, Docker Hub publish run `42032833536`. Certified **85.25%** (43 accepted, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE193_EDITOR_FOCUS_FONT.en.md`.

## Previous cycle RC192

# Quorivio 0.1.0-dev — RC192 — Optional source question in Results and confirmed page deletion

**RC192:** Implemented optional source title/answers above a Results chart using source formatting and cross-page/subquestion references. Fixed confirmed Delete Page when referenced by another slide: atomically detach audience and result links, revision-bump, cascade delete and reload the editor. Starting from RC191 cumulative (CI not yet verified); the last complete green GitHub Actions is RC190 run `42027634427`, with multiarch Docker Hub publish run `42032833536`. Local suites and RC192 preflight; React/Chromium/PostgreSQL CI pending. Certified **85.25%** (43 accepted, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE192_SOURCE_RESULTS_AND_DELETE.en.md`.

## Previous cycle RC191

# Quorivio 0.1.0-dev — RC191 — Cross-page result routing and split-screen rehearsal parity

**RC191:** Based on published RC190, full green GitHub Actions run `42027634427` and successful Docker Hub multiarch publish run `42032833536` (commit `bb80a3ce`). Fixed cross-page Results widgets in rehearsal with a source-activity resolver shared with the live presenter view, removed full-WebSocket-snapshot cancellation of HTTP statistics requests (3s polling), and aligned side-by-side/participant/mobile rehearsal with hidden presenter pages and per-page audience routing. Updated historical assertions and added dependency-free CI regression preflight. Local frontend Node 326/326, API Node 599/599, targeted Python checks PASS. Full post-commit React/Chromium/PostgreSQL CI for RC191 pending. Certified completion **85.25%** (43 accepted gates, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, or tag. Details: `docs/RC_CYCLE191_CROSS_PAGE_RESULTS_REHEARSAL.en.md`.

## Previous cycle RC190

# Quorivio 0.1.0-dev — RC190 — Chromium MFA fixture and cookie dialog

**RC190:** GitHub run `42023471301` (job `127231773092`) passed the RC189 TypeScript build but stopped inside `tools/ci_rc186_mfa_enter_chromium.py`: the “Informativa cookie funzionali” dialog never appeared. The test mounted compiled React on `about:blank`, an opaque origin, without the in-memory `localStorage`, `sessionStorage`, and `document.cookie` fixtures already used in recovery and preview tests. React reads storage while mounting and could not render the initial dialog. RC190 installs those isolated mocks before loading the compiled bundle, with no change to production cookies, consent, or MFA behavior. The isolated Chromium fixture passed at 1440/390px and Python regression checks passed. The compiled-React E2E and whole RC190 CI must still run on GitHub (npm dependencies unavailable offline here). Last fully green CI: RC184 run `41993094578`. Certified readiness **85.25%** (43 accepted gates, 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, or tag. See `docs/RC_CYCLE190_MFA_FIXTURE_CHROMIUM.en.md`.

## Previous cycle RC189

# Quorivio 0.1.0-dev — RC189 — Strict portable page map typing and early API CI build

**RC189:** GitHub run `42021367453`, job `127224676741`, passed RC92 but the API build failed with `TS2345` (`Map<unknown,unknown>` instead of `ReadonlyMap<string,string>`) in `createFromPortable`. A typed string-only portable ID map preserves legacy imports and cross-page links. Added a negative TypeScript regression and an early mandatory `tsc --noEmit -p apps/api/tsconfig.json` just after npm, before expensive browser/PostgreSQL checks. Local Node suites: 599 API + 321 frontend; full RC189 GitHub CI remains to be verified. Certified completion **85.25%** (43 accepted, 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE189_PORTABLE_IMPORT_TYPECHECK.en.md`.

# Quorivio 0.1.0-dev — RC188 — Separate presenter/audience first-page CI reconciliation

**RC188:** reconciled the legacy RC92 assertion expecting `ORDER BY position,id LIMIT 1`. Since RC185, starting a projection must load ordered pages, choose the first **presenter-visible** page (`firstPresenterPage`), resolve its audience target (`audienceForPresenter`), and atomically update both projection pointers under the session row lock without rewinding an existing presentation. Added an early RC188 fail-closed preflight with negative mutations and a real TypeScript routing behavior test. No runtime changes. RC187 GitHub run `42011405908` stopped at RC92 before npm; ClamAV passed. Last fully green CI remains RC184 `41993094578`. Certified completion **85.25%** (43 accepted gates, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE188_PRESENTER_START_CI.en.md`.


**Completed local checks:** 87/87 dependency-free CI preflight commands, 599/599 API tests, 321/321 frontend tests, RC92/RC185/RC188 contracts and SHA-256 source inventory. Post-commit GitHub CI for RC188 remains required.

---

# Quorivio 0.1.0-dev — RC187 — Optional true/false answer keys

**RC187:** Added per-choice opt-in True/False answer keys for ordinary single/multiple choice questions and independent subquestions, with controls in widget properties and canvas context menu. The grading response is returned only after a successful participant submission; keyed answers are excluded from public snapshots. Keys participate in answer revisions, and idempotent retries use stored answers. Based on RC186; latest GitHub-green baseline RC184 `41993094578`. Certified **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE187_QUESTION_ANSWER_KEYS.en.md`.

---

# Quorivio 0.1.0-dev — RC186 — Keyboard TOTP confirmation

**RC186:** replaced the second-factor panel with a native form: Enter submits TOTP/email/recovery via the same handler as Verify, non-submit method buttons remain safe, and in-flight verification is guarded against duplicates. Added early Python and compiled React Chromium CI checks. RC185 cumulative baseline still needs its CI; latest verified fully green campaign RC184 `41993094578`. Certified completion **85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE186_MFA_ENTER.en.md`.

---
# Quorivio 0.1.0-dev — RC185 — independent presenter/audience routing

**RC185:** Based on GitHub-green RC184 run `41993094578` (14 successful jobs). Implemented independent presenter/audience live page pointers, per-page audience destination and presenter navigation skip from canvas menu, cross-page authenticated Results widget, same-session server validation, CAS-safe navigation, portable source-ID remapping and editor autosave/merge. New Node/Python regressions and early CI guard. **85.25% certified (43 accepted/17 partial)**; this functional development does not promote independent gate signoffs. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC_CYCLE185_DUAL_PROJECTION.en.md`.

---
# Quorivio 0.1.0-dev — RC184 — converter APT security update

**RC184:** GitHub Actions run `41988947593` passed Production quality gate, Chromium/PostgreSQL, ClamAV and Kubernetes/Podman/OCI checks; the only RC failure was the converter Trivy scan: `apt`/`libapt-pkg7.0` 3.0.3 vulnerable to CVE-2026-109518 (fixed in 3.0.4). Added early fail-closed APT upgrade and installed-version check in the Dockerfile, plus a security/Trivy preflight before expensive tests, preserving the blocking HIGH/CRITICAL scan. **85.25% certified (43 accepted/17 partial)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; the next CI must validate the actual Trivy scan. No assistant commit/push/tag. See `docs/RC_CYCLE184_CONVERTER_APT_SECURITY.en.md`.

---

# Quorivio 0.1.0-dev — RC183 — full Python discovery CI reconciliation

**RC183:** GitHub run `41952294082` reached the final 1,948-test Python discovery after successful build, React/Chromium and PostgreSQL acceptance. Four historic RC139/RC141/public-stage source-string assertions failed; reconciled with real shared title, three-mode public presentation and activity-scoped media contracts. Added early CI guard and negative mutation tests. No application runtime changes. Certified **85.25% (43 accepted/17 partial)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full post-commit CI pending. No assistant commit/push/tag/deploy. See `docs/RC_CYCLE183_FULL_PYTHON_DISCOVERY_RECONCILIATION.en.md`.

---
# Quorivio 0.1.0-dev — RC182 — editor conflict status layout fix

**RC182:** GitHub run `41944096707` reached PostgreSQL browser acceptance but failed on editor conflict status clipping at 1100px (140px box vs 152px text). The RC171 `!important` width cap overrode RC120 error protection. Fixed error-only wrapping and responsive width, leaving ordinary status compact. Chromium stress tests pass at 1440/1100/960/390px, including long error text; original RC181 CSS fails the new negative guard. Early CI browser and Python preflights added. Certified **85.25% (43 accepted/17 partial)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full post-commit CI pending. No assistant commit/push/tag/deploy. See `docs/RC_CYCLE182_CONFLICT_INDICATOR_FIDELITY.en.md`.

---
# Quorivio 0.1.0-dev — RC181 — accessible disclosure dock CI reconciliation

**RC181:** run `41931287829` reached Chromium editor after successful earlier checks, then failed on stale `assert overlap` in `ci_accessible_disclosure_chromium.py` after RC180 removed overlap by docking controls. The real Chromium CSS test now demands non-overlapping accessible disclosure and retains native click/tap, checkbox, toolbar dismissal and contextual layer action. Historical unittest updated, early CI guard added; no application runtime edits. Local focused tests PASS; full CI/React/PostgreSQL still pending. **85.25% certified (43 accepted, 17 partial)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag/deploy. See `docs/RC_CYCLE181_ACCESSIBLE_DISCLOSURE_DOCK_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC180 — simultaneous editor toolbar and insert rail pointers

**RC180 after committed RC179:** GitHub Actions `41913987787` (job `126868661600`) passed the RC179 native selection pointer test and Node compilation, but the next authenticated Chromium editor test timed out on **Aggiungi widget: Linee**: `.canvas-editor-tools` intercepted pointer events above the insertion rail. Fixed the root bidirectional collision: the selection and alignment panels now dock in normal flow inside the stage, below the responsive rail, instead of being viewport-fixed with competing z-indices. Added a red-before/green-after Chromium regression that alternates duplicate, graphic Linee and alignment clicks while tools remain open at 1440×940, 960×800 and 390×844. Kept original RC179 checks and historical SHA-256 receipts unchanged. Source and native Chromium checks pass locally; full compiled authenticated browser/DB GitHub acceptance awaits the user commit. **85.25% certified (43 accepted / 17 partial)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag/deploy. See `docs/RC_CYCLE180_EDITOR_TOOLBAR_RAIL_POINTERS.en.md`.

---
# Quorivio 0.1.0-dev — RC179 — contextual editor pointer and CI

**RC179 after RC178:** diagnosed GitHub Actions `41878608401` editor Chromium timeout: wrapped insertion palette captured native clicks on the visible `Duplica selezione` action because `.editor-stage` had a lower stacking context. Raised stage z-index only while contextual selection tools are open; kept the normal insertion rail usable afterward. Added actual Chromium pointer hit-testing and native duplicate/alignment clicks at 1440/960/390px, plus early CI structural preflight. Previous run passed npm installation, unit tests and TypeScript/Vite build before this browser failure; postcommit full CI remains pending. **85.25% certified (43 accepted, 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no assistant commit/push/tag/deploy. See `docs/RC_CYCLE179_EDITOR_SELECTION_STACKING_CI.en.md`.

---

# Quorivio 0.1.0-dev — RC178 — Chromium editor palette and canvas visibility

**RC178 after RC177:** GitHub run `41871700136` passed npm installation, unit tests and frontend/backend compilation but failed in legacy RC101 Chromium assertion (`overflowX=auto`). Confirmed real RC171 wrapped catalog was clipped by the fixed 80px desktop rail; replaced the effective grid row with bounded auto sizing, preserved vertical scroll and recapped the 16:9 desktop canvas. Updated actual Chromium check and added negative RC178 CI preflight. **85.25% certified (43 accepted / 17 partial)**, no independent gate promotion. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. Details `docs/RC_CYCLE178_EDITOR_PALETTE_CI.en.md`.

---
# Quorivio 0.1.0-dev — RC177 — Live presentation historical CI contracts

**RC177 after RC176:** fixed the first failure in CI run `41865155281` (RC167 two-mode live selector assertion) and reconciled RC144/168/169 historical checks with the true RC176 three-mode participant selector and 998px phone fixture. No runtime changes: live stage privacy/accessibility contracts remain verified. Added an early regression gate and new cumulative integrity receipt. **85.25% certified (43 accepted, 17 partial)**. Local: 589/589 preflight tests (one skipped), 313/313 web tests, 588/588 API tests; 1770-file ZIP checksum verified. TypeScript/Vite/React/PostgreSQL authenticated and post-commit GitHub CI remain pending. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commit/push/tag/deploy. Details: `docs/RC_CYCLE177_HISTORICAL_LIVE_CI_RECONCILIATION.en.md`.

---
# Quorivio 0.1.0-dev — RC176 — Accessible DOM order and participant modes

**RC176 after RC175:** corrected actual keyboard/screen-reader DOM order in public accessible reading (footer last, no decorative graphic or presenter-only widgets), with the authored 16:9 stage unchanged. Fixed the authenticated Chromium fixture that conflated phone and accessible views; independently assert all three display modes and desktop/mobile normalized slide geometry. Shipped real TypeScript policy + Chromium CSS checks. **313/313 Web Node, 588/588 API, 25/25 targeted Python and Chromium CSS PASS.** Current Vite/React+PostgreSQL/CI not yet run. **85.25% certified (43 accepted, 17 partial)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. See `docs/RC_CYCLE176_ACCESSIBLE_DOM_AND_MODE_PARITY.en.md`.

---
# Quorivio RC175 — Live media rectangle parity (2026-11-04)

RC175 builds on RC174 without changing `0.1.0-dev` or EUPL. Real Chromium reproduced an image regression: a 390px public 16:9 viewport kept the authored image box width but changed the rendered image to its natural 4:1 aspect ratio, unlike the desktop view. Public image/logo/video containers now have a definite height and keep the rendered media box aligned with the authored frame; no content distortion (`object-fit: contain`). Added standalone Chromium media fidelity acceptance (1280/390/320px) plus regression tests and CI preflights. Local results: **309/309 web Node**, **588/588 API Node**, targeted Python/Chromium passes. TypeScript/Vite build and authenticated PostgreSQL/React screenshots require CI; these are not claimed to have passed. **85.25% certified / 43 accepted, 17 partial.** No commit/push/tag/release.

---
# Quorivio 0.1.0-dev — RC174 — Single participant stage and true 16:9 scaling

**RC174:** remove duplicated outer branding and legacy media in active participant slides; proportionally scale fixed-size input CSS in narrow-screen faithful 16:9 mode. Real Chromium DOM/CSS probe at 1280/390/320 px, 307 web Node tests, 588 API tests and 23 targeted Python tests pass. Full Vite build and authenticated end-to-end acceptance pending; **85.25% certified (43 accepted / 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. See `docs/RC_CYCLE174_PARTICIPANT_SINGLE_STAGE.en.md`.

---
# Quorivio 0.1.0-dev — RC172 — Collision-safe mixed phone authoring

**RC172:** reserved geometry for manually positioned phone widgets, collision-aware automatic placements and the same stage height across editor and public participant stage; auto-compacting no longer erases custom phone typography. **296 web Node tests pass** and a Python structural preflight is included; full Vite CI and authenticated real-device acceptance remain outstanding. **85.25% certified (43 accepted / 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. See `docs/RC_CYCLE172_PHONE_MIXED_AUTHORING.en.md`.

---
# Quorivio 0.1.0-dev — RC171 — Visible mobile editor and responsive graphics

**RC171:** moved Desktop/Smartphone toggle to editor top toolbar; content-aware automatic compact phone geometry retains manual placements. Line/Shape now use normal bounded palette wrappers and a responsive wrapping palette, with right-click, long-press, keyboard and ellipsis preset access. Node/Python/Chromium local tests and inventory; full GitHub CI still pending. **85,25% certificato / 85.25% certified (43 accepted / 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. Vedi / See `docs/RC_CYCLE171_EDITOR_PHONE_PALETTE.it.md`.

---
# Quorivio 0.1.0-dev — RC170 — Master-aware phone footer numbering parity

**RC170:** fixed unreadably small phone page numbers and conflicting 5px/10px preview/live margins; editor, preview and public phone use authored logical pixel sizes and independent padding, including manual number anchors, while 16:9 desktop sizing is unchanged. The standard page editor displays the inherited master footer number without materializing the master widget into the page draft. Node/Python and local Chromium 390/1440 checks added; authenticated Chromium/PostgreSQL validation awaits CI. **85.25% certified (43 accepted / 17 partial gates)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE170_PHONE_FOOTER_NUMBER_PARITY.en.md`. No commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC169 — Shared rating and master-aware phone fonts

**RC169:** remove duplicate rating comment in editor; share rating title, rich description, white comment, 0–9 scale and authored button size in editor, rehearsal, projection and live audience. Master title size is resolved before phone sizing. Disposable Chromium/PostgreSQL fixture now includes an authored rating. Full CI and independent physical-device parity remain pending. **85.25% certified (43 accepted / 17 partial gates)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE169_RATING_PHONE_RENDER_PARITY.en.md`. No commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC168 — No phantom gaps on participant phones

**RC168:** fixed real participant/rehearsal parity: invisible presenter-only widgets previously reserved automatic phone stacking slots and inflated the stage. Shared visible-only phone geometry handles master inheritance and existing mobile overrides; Chromium and authenticated PostgreSQL acceptance verify footer, responsive 16:9 and accessible reading. Certified completeness remains **85.25% (43 accepted / 17 partial)** pending GitHub CI and independently approved real-device visual inspection. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE168_PHONE_VISIBLE_GEOMETRY.en.md`. No commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC167 — Live/preview parity and safe browser evidence

**RC167:** GitHub run 41808754419 on RC166 passed the complete automatic campaign and multiarch Docker publication. The operator marked the GitGuardian Generic Password incident «ignore»; that is not proof of a false positive. Fixed actual live/preview differences: no legacy graphic captions and no empty presenter-only widget shells in audience slides; title policy is shared across rendering surfaces. Extended disposable PostgreSQL/Chromium checks and loopback-only, secret-redacted failure diagnostics. Physical-device and independently reviewed visual parity remain pending. **Certified completion 85.25% (43 accepted / 17 partial).** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE167_LIVE_PREVIEW_FIDELITY.en.md`.

---
# Quorivio 0.1.0-dev — RC166 — Ephemeral CI credentials and GitGuardian triage

**RC166:** full RC165 GitHub run `41802327982` passed. Preventive hardening for external GitGuardian "Generic Password" report: remove fixed credentials in primary CI; use ephemeral run-scoped values. **The actual incident still requires its file/line from the GitGuardian portal**; do not classify it without evidence. Certified completion 85.25% (43 accepted / 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE166_GITGUARDIAN_TRIAGE.en.md`.

---
# Quorivio 0.1.0-dev — RC165 — Authored participant browser acceptance

**RC165:** GitHub `41764378267` failed at authenticated participant Chromium/PostgreSQL because the old fixture expected standalone voting UI on a Title-only legacy poll. The disposable browser acceptance now provisions explicit Question and Topic Question widgets, verifies actual widget answers and topic privacy, and preserves independent legacy moderation acceptance. Runtime unchanged; real CI confirmation pending. **85.25% certified** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE165_AUTHORED_PARTICIPANT_BROWSER.en.md`.

---
# Quorivio 0.1.0-dev — RC164 — Chromium graphic rail catalog repair

**RC164:** GitHub run `41760453415` exposed an outdated browser palette assertion: graphic insert triggers use `data-graphic-palette` while ordinary widget icons use `data-widget-kind`. Chromium acceptance now enumerates both and checks the Linee/Forme right-click preset menus without inserting a widget. Runtime unchanged, RC163 inventory immutable. **85.25% certified** (43 accepted / 17 partial). Full new CI remains pending; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE164_GRAPHIC_PALETTE_CHROMIUM.en.md`.

---
# Quorivio 0.1.0-dev — RC163 — TypeScript widget history and graphic rail build fix

**RC163:** fixed four GitHub TypeScript build errors (run `41756050958`): the local editor history type now includes the persisted `showQrUrl` option; unreachable shape/line comparisons were removed from the non-graphic widget rail, preserving the dedicated graphic preset branch. Added early negative-mutation CI checks. Local regressions verified; complete GitHub TypeScript/Vite build, authenticated browser checks and Docker still pending. **85.25% certified** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE163_TYPESCRIPT_BUILD_HOTFIX.en.md`.

---
# Quorivio 0.1.0-dev — RC162 — Smartphone editing slider and QR display preferences

**RC162:** the standard page editor exposes a keyboard-accessible sliding switch between desktop 16:9 and editable 390px smartphone layouts. Phone positions remain generated automatically until a widget is deliberately moved/resized; independent phone typography (font, size, color) can be customized in widget properties, with per-widget and whole-page reset; desktop positions and shared content are preserved. QR defaults to no title (including legacy QR widgets), supports an opt-out destination URL property and uses responsive grid rows to keep enabled URL visible when resized. Data validation refuses QR-only settings on other widgets. Local source, runtime Node, and Chromium fixture checks; full GitHub CI and authenticated QR rendering still pending. **85.25% certified** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE162_SMARTPHONE_QR.en.md`.

---
# Quorivio 0.1.0-dev — RC161 — Arial defaults, master background and graphic presets

**RC161:** Arial is the effective default across master/standard desktop and phone editors without replacing explicit typography. Master image backdrops are inherited by desktop slides and previews, uploaded through authenticated media, protected from deletion and preserved by portable exports. Lines and shapes render without captions and offer right-click/long-touch/keyboard insertion presets with stroke, dashes, arrowheads, shapes and fill, still editable in properties. Independently authored phone backdrops remain isolated. Local regression tests performed; full CI and authenticated live browser acceptance pending. **85.25% certified** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. See `docs/RC_CYCLE161_MASTER_GRAPHIC_PRESETS.en.md`.

---
# Quorivio 0.1.0-dev — RC160 — Authored audience widgets, accessible footer and rating

**RC160:** the participant page no longer mounts automatic word/question and reaction controls outside the authored slide; widgets remain interactive. Accessible footer is last and default smartphone footer is bottom-aligned; the shared rating comment is visible with white background on editor, previews and live views. Local Node, source contracts and computed Chromium fixture validated; full new CI and authenticated server screenshots pending. RC159 inventory frozen as historical. **85.25% certified** (43 accepted / 17 partial). See `docs/RC_CYCLE160_WIDGET_OWNERSHIP_FOOTER.en.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC159 — Live presentation UI and visual parity

**RC159:** GitHub runs `41730792802` and `41739841860` succeeded against RC157 (latter published multiarch images). Implemented session action colors, common optional rating comment, standardized answer submission, database-backed presenter read/navigation rate budgets, and authored 16:9 live participant slide plus title/background parity with the preview; presenter title respects saved master typography. Local Node and focused Chromium/Python checks pass; complete new CI, authenticated live screenshots and 500-user server acceptance pending. RC158 immutable historic. **85.25% certified** (43 accepted / 17 partial). See `docs/RC_CYCLE159_LIVE_PREVIEW_UI_RATE_PARITY.en.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC158 — Manual Docker Chromium prerequisite repair

**RC158 after RC157:** manual GitHub workflow `41737243981` passed 833 Node tests and TypeScript/Vite build, but failed mandatory Chromium JPG/Logo PostgreSQL acceptance because `playwright` had only been installed by an optional browser stage. The image build was skipped; the Dockerfile did not fail. Introduced mandatory Playwright/Chromium smoke immediately before JPG/Logo acceptance and a fast early regression guard. Historical RC157 inventory remains immutable; RC158 current. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI, actual container build and 500-user server load remain pending. No assistant commit/push/deployment. See `docs/RC_CYCLE158_MANUAL_DOCKER_BROWSER_DEPENDENCY.en.md`.

---

# Quorivio 0.1.0-dev — RC157 — Deterministic Python imports for grouped CI evidence

**RC157 after committed RC156:** GitHub Actions `41723978345` passed quality checks through the full Python suite, but failed the late grouped SHA-256 evidence step because `tools.verify_rc_release_status` could not import its sibling `verify_rc_current_inventory` when invoked as a unittest package without `PYTHONPATH=tools`. Fixed both invocation contexts, set the grouped CI step's Python path and added an early clean-environment import regression. RC156 inventory preserved historically; RC157 current. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub CI and real authorized 500-user run still pending; no assistant commit/push/deployment. See `docs/RC_CYCLE157_PYTHON_IMPORT_PATH_CI_FIX.en.md`.

---

# Quorivio 0.1.0-dev — RC156 — Full-suite legacy editor contracts synchronized

**RC156 after committed RC155:** GitHub Actions `41720825704` passed Node/frontend build, Chromium and integration checks but its final 1,798 Python tests exposed three obsolete literal assertions for device-aware background upload, per-device WidgetCanvas identity and unsaved rehearsal snapshot. Updated the historic tests without changing runtime, added RC156 positive/negative regressions and moved the three contracts to early CI; RC155 inventory preserved as historical. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full new CI and independent real 500-user validation still pending. No assistant commit/push/deployment. See `docs/RC_CYCLE156_LEGACY_EDITOR_CONTRACTS.en.md`.

---

# Quorivio 0.1.0-dev — RC155 — Revision-conflict ribbon regression CI fix

**RC155 after committed RC154:** GitHub Actions run `41719228484` passed early inventory and CI preflight, but failed the frontend Node editor autosave suite: the historical RC139 source-contract test still matched `active&&!ribbonDismissed&&widgets.some`, while the RC153 runtime correctly added `!suspendFormattingRibbon` to prevent a selected-widget toolbar from intercepting the revision-conflict reconciliation button. Updated the historical RC139 assertion to check both the suspend flag and the parent `suspendFormattingRibbon={pageConflict}` binding. Added four Node and four Python RC155 checks, including negative mutations for the missing guard, broken wiring and accidental loss of active selection. Added an early CI Python guard ahead of npm and preserved RC154 as immutable historical evidence. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub CI, authenticated Chromium/PostgreSQL and real 500-person load test still require independent confirmation. No assistant commit/push/deployment. See `docs/RC_CYCLE155_RIBBON_CONFLICT_CI_FIX.en.md`.

---

# Quorivio 0.1.0-dev — RC154 — Live test presence and opt-in Gravatar

**RC154 after RC153:** the test presentation now includes connected-participant counters, two independent questions, 0–9 ratings, reactions and results. Added explicitly authorized reset/start, 500 independent widget answers and WebSocket presenter-observed peak validation to the Git-tracked CLI; optional opt-in Gravatar image import/refresh on successful login with local storage, antivirus and privacy safeguards; administrator manuals regenerated in IT/EN. The prior RC153 inventory remains immutable. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub CI, authenticated browser/PostgreSQL and actual server 500-user rehearsal remain pending. No commit/push/deployment by assistant. See `docs/RC_CYCLE154_LIVE_LOAD_GRAVATAR.en.md`.

---

# Quorivio 0.1.0-dev — RC153 — Live 500-answer CLI and conflict-safe editor

**RC153 after committed RC152:** GitHub CI run `41711064819` passed the build, 825 Node tests and preliminary Chromium checks but failed when the selected-widget floating ribbon intercepted an enabled revision-conflict recovery button. The ribbon is now suspended during a conflict without losing the draft. Added a private, idempotent 500-participant test presentation to new/existing accounts with automatic clean recreation after deletion, and a guarded operator-run CLI for 500 independently joined, server-confirmed votes on one fixed poll. Added regressions, documentation and current inventory; kept RC152 evidence immutable. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full authenticated GitHub CI, production-like PostgreSQL and real 500-response test remain pending. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC152 — Chromium wrapped result-count parity hotfix

**RC152 after committed RC151:** GitHub Actions run `41708756081` passed all 825 Node tests and frontend TypeScript/Vite build, then stopped at historical RC141 Chromium parity: its whole-label `white-space:nowrap` expectation contradicted RC143 long-row wrapping. The browser fixture now renders the real prefix + final-word/count grouping, tests actual multi-line wrapping and atomic `[28]` tail across editor/presenter/rehearsal/participant at 1440px and 390px, and sets the explicit authored widget font size to avoid a false 3.8px participant fallback. Dedicated RC152 negative-mutation browser tests reject either regression. No application runtime/CSS changes. Historical RC151 inventory is immutable; RC152 current receipt and CI synchronized. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. GitHub full CI, database/browser integration and external acceptance still pending. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC151 — Strict TypeScript mutation test and CI preflight hotfix

**RC151 after committed RC150:** GitHub Actions run `41706075530` stopped at historical RC115 because its negative source mutation no longer matched the extended widget-permission union, producing a no-op rather than removing required fields. Updated the RC115 source contract to parse the actual `Pick` and assert each negative mutation really edits the source; added dedicated RC151 regressions, historical RC150 inventory continuity, synchronized release status. Editor runtime unchanged. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Complete GitHub CI and browser acceptance pending. See `docs/RC_CYCLE151_STRICT_TYPE_MUTATION_CI_FIX.en.md`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC150 — Frontend widget history type alignment

**RC150 after committed RC149:** GitHub Actions run `41700222536` passed the early editor preflights and Node unit tests but failed the frontend TypeScript build (TS2339 at `src/main.tsx:1551` and `:2069`): editor widget history omitted the persisted `position` and `resultTopCount` keys. The canonical `PageDesign.widgets` model already declared both. The history intersection now selects these keys from the canonical domain type; four new regression tests and an early preflight enforce this. No functional changes to Undo, mobile layout, results, or backend. Historical RC149 inventory remains immutable. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub build, browser and external acceptance are pending. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC149 — Device-aware background contract CI regression

RC149 after committed RC148: GitHub Actions run `41690976927` stopped in the historical RC110 background upload contract. That contract matched only the older unconditional desktop `backgroundAssetId` binding and two-argument upload call, while current editor intentionally routes phone background selection and upload independently. RC110 checks now require the desktop fallback and isolated phone branch, with negative regression mutations. Runtime editor code is unchanged. RC148 historical manifest remains immutable. Local CI validation does not substitute for npm, browser or external acceptance. **Certified 85.25%** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC148 — Phone-aware atomic Undo CI preflight fix

**RC148 cumulative after committed RC147:** GitHub Actions run `41688028731` stopped at the historical RC117 source contract because the desktop-only auto-fit callback is now disabled in phone mode. Corrected the stale test to verify phone-aware wiring *and* unchanged atomic Undo semantics, added RC148 regression/CI preflight, and retained immutable RC147 inventory. **Certified completion remains 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub CI and browser acceptance remain pending. See `docs/RC_CYCLE148_ATOMIC_UNDO_CI_PRECHECK.en.md`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC147 — Reproducible clean-checkout CI inventory hotfix

**Cumulative RC147 after RC146:** GitHub Actions run `41678059398` failed because RC146 bundled a locally generated `.pyc` under `__pycache__` absent from clean Git checkouts. Excluded generated paths from future cumulative source archives and active inventory, kept the immutable RC146 manifest as historical, added fail-closed regression tests and verified Git index parity. **Certified completion remains 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI, Docker and real-device acceptance remain pending. Details: `docs/RC_CYCLE147_CI_INVENTORY_REPRODUCIBILITY.en.md`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC146 — CI release-header consistency hotfix

**RC146 cumulative after RC145:** GitHub Actions run `41674561888` stopped at `Validate active RC release headers against the current inventory` because `COMPLETION_HANDOFF.md` remained at RC144 and `COMPLETION_HANDOFF.it.md` at RC143 despite current inventory RC145. Updated all four IT/EN active status/handoff headings to the same RC146, preserved historical sections and immutable RC145 inventory, added explicit regression test and promoted RC145 receipt to historical verification. **Certified completion remains 85.25%** (43 accepted / 17 partial): `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Preflight and local packaging checks do not certify full GitHub CI, Docker publication or real-device acceptance. Details: `docs/RC_CYCLE146_CI_RELEASE_HEADER_FIX.en.md`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC145 — Smartphone background isolation and Arial fidelity

**RC145 cumulative after RC144:** fix new-image uploads from phone canvas context menu targeting the wrong desktop background; color choice now reveals its solid mobile backdrop; remove duplicated phone-library routing condition. Verify Arial computed font metrics in native Chromium and guard widget headings from global Outfit styles. Node suite **825/825 PASS**; focused Python and fresh package integrity to be verified separately. **Certified 85.25%** (43 accepted/17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No external acceptance promotion; CI and real-device upload remain pending. Details: `docs/RC_CYCLE145_MOBILE_BACKGROUND_FONT_PARITY.en.md`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC144 — Independent smartphone layouts and 0–9 rating parity

**Cumulative RC144 after RC143:** ten-slot rating 0–9; portrait 390px phone editor, per-page mobile geometry and optional separate background; real participant and rehearsal parity without forced tiny scaling; mobile draft saved with collaborative CAS and secure active-slide asset access; explicit Arial default. **Local evidence:** 821/821 Node tests, 22/22 focused legacy Python cases, 6/6 RC144 Python contracts and Chromium CSS preflight at 1225px and 390px. **Certified completion remains 85.25%** (43 accepted / 17 partial): `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full Python sweep timed out; Vite production TypeScript compilation blocked by absent local `vite/client` package; GitHub CI, real devices and external approvals pending. No assistant commit/push/release. Details: `docs/RC_CYCLE144_INDEPENDENT_PHONE_RATING_FONT.en.md`.

---

# Quorivio 0.1.0-dev — RC143 — Formatting window, ranked results and scaled smartphone stage

**Cumulative RC143 after RC142 TypeScript hotfix:** floating format window closes visibly and exposes all controls; linked Result widget shows a configurable stable top 5 (1–20) with wrapped labels and attached counts; smartphone rehearsal scales the 1280×720 desktop stage as one unit with no page background image. Details `docs/RC_CYCLE143_RIBBON_CLOUD_MOBILE_PARITY.en.md`. Existing RC142 hotfix retained. **Certified 85.25%** (43 accepted / 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full npm/Vite CI and actual phone acceptance remain pending; no assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC142 — Cross-page clipboard, mobile preview and footer styling

**RC142 cumulative after RC141:** copied widgets persist across page switches within the same session, Backspace/Delete works on selection, formatting supports vertical alignment and independent footer number styling/padding (default 5 px), reactions and rating button sizes, a responsive smartphone preview from dashboard/editor and a participant device toggle in side-by-side preview, and a fully visible top ruler. Details: `docs/RC_CYCLE142_EDITING_MOBILE_FOOTER.en.md`. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. This is local validation, not a GitHub CI success; no assistant commit/push/release.

**CI correction:** Run `41624931068` failed at frontend `tsc` (`TS2353` and `TS2304`); RC142 hotfix corrects Footer CSSProperties and shared clipboard paste button. Full CI pending.

---

# Quorivio 0.1.0-dev — RC141 — Shared reaction/choice visuals and resilient results

**RC141 cumulative after committed RC140:** fixes RC140 TypeScript errors and adds replaceable 0–10 ratings (one DB row), a default-off results-only option, atomic result/count rows, automatic live-result fit, shared eight-emoji reactions, and aligned multiple-choice editor inputs. Local checks must still be corroborated by GitHub CI and a real deployment. Details: `docs/RC_CYCLE141_WIDGET_RESULTS_RATING_PARITY.en.md`. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC140 — Typography scopes and view parity

**RC140 committed** (commit `2612d704ac9ea886a3770e7eab9148a3f2186876`); GitHub CI run `41501239826` failed at TypeScript build on five nullable `toolbarRange` accesses, one implicitly typed text mark and four answer-style property assignments. This corrective cumulative retains the RC138–RC140 widget and formatting changes and fixes those compile-time types without changing their behavior. The complete 221-test frontend Node suite and strict standalone TypeScript check for `widget-text-marks.ts` pass locally. Full npm/Vite build and browser acceptance still require GitHub CI because the local offline npm cache is incomplete. Details: `docs/RC_CYCLE140_FORMAT_SCOPE_PARITY.en.md`. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC139 — Unified rating and text editing

**Baseline: RC137 committed and CI-green** (run `41475936282`), **RC138–RC139 cumulative remains uncommitted**. One visual 0–10 rating control is now reused on editor/rehearsals/presenter/participant, editor double heading removed, text cursor/selection respects pointer events, and the formatting ribbon closes without deselecting a widget. Uniform internal padding replaces the old editor-only right gutter; no change to authored widget coordinates. RC139 documentation: `docs/RC_CYCLE139_RATING_CARET_AND_CANVAS_PARITY.en.md`. **Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. GitHub CI and real browser verification pending; no assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC138 — Intentional widget layers, result widget fidelity and Kubernetes inspection

Baseline: **RC137**, GitHub CI `41475936282` green, commit `4b33e67ec2ee22973b557ab3ec6759bad356dedc`.

- All widgets can overlap intentionally via mouse, touch, keyboard, copy/paste, and eight-edge resizing. The canvas bounds still apply and Undo/Redo remains functional.
- Results live in their authored slide widget on the presenter screen, showing aggregates only; participant projections never render results or mirror participants' inputs into the presenter answer fields.
- Results now offer an auto-resize/scale toggle. Manual resizing disables scaling, maintaining chosen text/chart size and allowing scrolling within the widget, without a misleading downscale indicator.
- Presenter/participant rehearsal uses intrinsic submit-button width, matching the authored editor layout.
- Short free-text answer frequency data are aggregated into anonymous 1–2 word labels (max 48 characters); long responses contribute only to counts.
- The wizard accepts `--inspect-cluster` with `--output` and `--set namespace=... --set name=...`, writing a nonsecret read-only cluster inventory to `quorivio-cluster-discovery.json`. It does not read Secret values, mutate Kubernetes, or regenerate credentials in inspection mode. It is a discovery foundation **not** an auto-apply or complete reconciliation feature; never apply full generated installation manifests to an existing cluster without manual approval and Secret/PVC preservation.

CLI example: `python3 tools/k8s_wizard.py --inspect-cluster --output ./quorivio-inspection --set namespace=quorivio --set name=quorivio`.

**Certified 85.25%** (43 accepted / 17 partial); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC138 remains uncommitted with new GitHub CI and independent acceptance pending. No assistant commit/push/release.

---

# Quorivio 0.1.0-dev — RC137 — Presenter result privacy and canvas background feedback (2 November 2026)

**RC135 ultima baseline CI completa verde** (`41437489546`); **RC136+RC137 committati** (`f2dd75030c07e3d948b14b2ec4c51e9c2cf9e34a`), ma GitHub CI `41473679963` fallita alla compilazione frontend: test Node collocato erroneamente sotto `apps/web/src`. Questo hotfix RC137 sposta il test in `apps/web/test`, lasciando invariato il codice applicativo. Risposte partecipanti isolate da widget e domande sullo schermo reale e nella prova affiancata; risultati e statistiche mostrati soltanto su richiesta esplicita del presentatore. Migliorata segnalazione del motivo HTTP del fallimento nel caricamento background e compatibilità MIME JPEG, senza bypass di antivirus o controllo formati. Nuovo preflight RC137; CI GitHub hotfix da verificare dopo la correzione. **Certificato 85.25%** (43 accepted /17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Dettagli in `docs/RC_CYCLE137_PRESENTER_PRIVACY_BACKGROUND.en.md`. Nessun commit/push/pubblicazione.

---

# Quorivio 0.1.0-dev — RC136 — Independent evidence closeout and strict release safeguard (2 November 2026)

**Committed and full-CI-green baseline: RC135**, GitHub Actions run `41437489546`, commit `6c1118e93076c5d2eb8d60e96a43f8c663178053` (17 jobs passed, explicit multiarch publication passed). **RC136 is a local cumulative review-tool improvement; no commit/push/release is performed.** Added 17-gate offline evidence packets, automatic SHA-256 attachment import and verification, commit binding, independent reviewer fields, missing-facet detection, documented IT/EN review workflow, new automated contract tests, and strict RC gate that cannot be satisfied by changing ledger statuses alone. Existing product runtime and approved RC135 CI baseline remain unchanged. **Certified 85.25%** (43 accepted /17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Only independent real-world signoffs can unblock formal RC; CI RC136 still pending. See `docs/RC136_EXTERNAL_ACCEPTANCE_EN.md` and `docs/RC136_EXTERNAL_ACCEPTANCE_IT.md`.

---

# Quorivio 0.1.0-dev — RC135 — Early CI source-contract reconciliation (2 November 2026)

**GitHub RC134 commit:** `3c75a548b277d179db49f1293fef3d5da5926f8b`, workflow `41435798792` **failed** in the early RC89 preflight because legacy assertions expected obsolete labels. **Last full-CI-green baseline remains RC130**, run `41420021082`. **RC131–RC134 have now been committed; RC135 is locally patched but not committed.** RC135 refreshes RC89, RC109, pointer-capture and projected-option contracts to verify actual accessible textarea, keyboard resize handle, first-contact collision geometry, disabled native presenter choices, and manual-resize autoFit transition. Application code remains identical to RC134. A consolidated early preflight checks these source contracts before npm. See `docs/RC_CYCLE135_LEGACY_CI_EDITOR_CONTRACTS.en.md`. **Certified 85.25%** (43 accepted / 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. New GitHub CI remains required; no assistant commit/push/release.


**RC135 local verification:** 1,689 Python tests (1,688 passed, 1 skipped, 0 failures); 209/209 frontend Node tests; no TSX/TypeScript parse errors. Source/ZIP SHA-256 inventory validated. npm/Vite compilation and GitHub CI remain unverified.
---

# Quorivio 0.1.0-dev — RC134 — Actual presenter question/submit parity (2 November 2026)

**Latest committed and full-CI-green baseline RC130:** workflow `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Uncommitted RC131–RC134 cumulative:** RC131 continuous collision and participant fonts; RC132 keyboard movements/accessibility; RC133 collision-safe resizing; RC134 real presenter screen now renders authored read-only question/answer/submit UI with styled choices, matches the rehearsal topic-question and preserves mobile 16:9 proportions. Local Node 209/209 PASS, RC134 Chromium 1440/390px PASS, TypeScript syntax 0 errors; full npm/Vite/GitHub CI pending. See `docs/RC_CYCLE134_PRESENTER_QUESTION_PARITY.en.md`. Certified **85.25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

# Quorivio 0.1.0-dev — RC133 — First-contact collision-safe resizing (2 November 2026)

**Last committed/CI-green baseline RC130:** GitHub run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Uncommitted cumulative RC131–RC133:** RC131 continuous collision-safe drag and audience font parity; RC132 keyboard movement and accessible free-answer resizing; RC133 collision-limited pointer/keyboard widget resizing with seven new Node tests and early CI controls. Local RC133 frontend Node: 209/209 PASS; targeted Python: 11/11 PASS. See `docs/RC_CYCLE133_BOUNDARY_RESIZE_PARITY.en.md`. GitHub full CI still pending. Certified score **85.25%** (43 accepted/17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

# Quorivio 0.1.0-dev — RC132 — Keyboard collision safety and free-text response sizing (2 November 2026)

**Last committed/CI-green baseline RC130:** GitHub run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Uncommitted cumulative RC131–RC132:** RC131 analytic continuous drag collision and authored audience typography parity; RC132 unified keyboard nudge with first-contact limits, accessible keyboard response-height slider for ordinary free answers and topic questions, with undo/redo contracts. **RC132 local evidence:** frontend Node 202/202 PASS, targeted Python 27/27 PASS, TypeScript parser 0 errors; complete Python suite timed out locally during converter tests and is not claimed green. Details in `docs/RC_CYCLE131_CONTINUOUS_DRAG_AND_AUDIENCE_PARITY.en.md` and `docs/RC_CYCLE132_KEYBOARD_COLLISION_AND_ANSWER_RESIZE.en.md`. Full GitHub CI for these changes pending. **Certified RC 85.25% (43 accepted, 17 partial)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

# Quorivio 0.1.0-dev — RC131 — Continuous collision-safe movement and authored participant fonts (2 November 2026)

**Verified GitHub baseline RC130:** run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`: full campaign SUCCESS including Chromium/PostgreSQL and native AMD64/ARM64; explicit Docker Hub publication succeeded. **New RC131 local changes:** continuous first-contact collision algorithm for grouped drags; authored font sizes preserved in the participant 16:9 stage at desktop/mobile; native Chromium normalized geometry/font parity preflight and Node regressions. See `docs/RC_CYCLE131_CONTINUOUS_DRAG_AND_AUDIENCE_PARITY.en.md`. **No RC131 GitHub proof yet. Certified 85.25% (43 accepted /17 partial), unchanged; strict RC pending external approvals.** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/release.

**RC131 local verification:** 1,677 Python tests (1 skipped, zero failures), 192/192 frontend Node tests, Chromium stage fidelity PASS at 1440/390px, TSX syntax diagnostics 0. Full build and GitHub CI still pending. 

---

# Quorivio 0.1.0-dev — RC130 — Authenticated Chromium editor reentry and JPG/Logo acceptance CI fix (2 November 2026)

**RC130 CI update (GitHub run `41417000544`, commit `b6e3f2e0181478682beaa9b06e2831d9b4decaa3`):** RC129 passed the browser reload regression and reached real PostgreSQL JPG background/Logo acceptance, where the shared `open_editor` helper still tried to click a dashboard `Apri sessione` behind the already restored editor. RC130 now checks the exact tab-local session/page identifiers, confirms the session title and page with authenticated PostgreSQL API, and asserts that the restored editor, selected thumbnail and canvas are visible. First-time session opening remains unchanged; mismatched recovery fails closed. Both real browser acceptance scripts use the same recovery check after reload. Added five dependency-free executable regression cases to the early CI preflight. No force-click, mocked HTTP in actual browser acceptance, production UI changes, Docker publication or relaxed gate.  Local full-suite reruns exposed a 5-second subprocess timeout in the RC125 fake-Docker simulation under parallel host load; its isolated security assertions passed. RC130 raises this **test harness** timeout to 15 seconds without changing Docker publisher logic or acceptance checks. Live Chromium/media persistence acceptance and complete GitHub CI must still be rerun after commit. **Certified completion 85.25%**, 43 accepted / 17 partial. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Local RC130 verification:** full Python suite 1,674 executed, 1,673 passed, 1 skipped, 0 failures (after increasing the fake-Docker subprocess test timeout). Five RC130 regression cases passed. Frontend application code unchanged; real GitHub Chromium/PostgreSQL acceptance and full CI remain pending.

# Quorivio 0.1.0-dev — RC129 — Chromium editor reload acceptance recovery (2 November 2026)

**RC129 CI update (GitHub run `41389141345`, commit `9411373f644f1e4fdc1246a02a1c3bd4c8be28ac`):** RC128 source-contract preflights, frontend build and unit checks progressed, but `Chromium editor UI acceptance` failed after a successful autosave and browser reload. RC128 restores the active authenticated session and editor automatically; the historical acceptance script attempted to click `Apri sessione` behind the already open editor, which correctly intercepts pointer events. RC129 updates the real Chromium regression to require the restored editor, selected page and four saved widgets and verify the per-tab persisted session/page identifiers. No forced clicks, product CSS/JS behavior, publish permissions or security gates changed. Local contract tests passed; GitHub Chromium/complete CI must be rerun. **Certified 85.25%** (43 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Current local hotfix verification:** Full Python suite 1,666 tests: 1,665 passed, 1 skipped, 0 failed; 185/185 frontend Node tests passed. Corrected RC89, RC91 and RC124 legacy source contracts; app logic, Docker publication and current release gate scoring unchanged. GitHub still requires a fresh successful run. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**RC128 CI smart-guide regression hotfix (GitHub run `41387175909`, commit `3c01b88f994cd28d88c43330170dc21a737e4109`):** The release-header preflight passed, but RC124 source-contract preflight failed 2/4 assertions because it still expected drag-on-collision to revert fully to origin and the older alignment-guide expression. RC128 deliberately stops dragged widgets at the first collision boundary and only draws magnetic guides if the proposed snap is reachable. Updated `tools/tests/test_rc124_smart_guides.py` to require actual first-contact sweep and no-tunnelling guards, guide visibility at the accepted snapped position, and the RC128 Node regression suite in CI. Full-suite checks also identified outdated RC91 footer font-unit and RC89 free-text presenter-label assertions; both now validate the current authored typography and read-only presenter submit controls. No production widget geometry or release-security logic was changed in this hotfix. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. GitHub full CI and live browser visual parity must still be rerun on the corrected commit.


**Implemented since RC127:** removed erroneous presenter-only answer demonstrations inside the question; shared disabled presenter/interactive participant question layout; preview dimensions and typography derive from authored slide geometry; independent free-text answer height handle; visible top ruler; authenticated per-tab session/page restoration after browser reload; drag stops at first collision edge without tunnelling. Updated old presenter test and added RC128 Node/Python tests and early CI preflight. Detailed evidence: `docs/RC_CYCLE128_EDITOR_PREVIEW_RECOVERY.en.md`.

**CI correction:** GitHub run `41385372942` failed at the early RC release-header preflight because the active documentation omitted explicit publication safety flags; no editor build or runtime jobs executed. The four current bilingual release headers now enumerate all three disabled release controls. No application or workflow behavior was changed.

**Local tests:** 185/185 frontend Node tests and 5/5 RC128 Python contract tests passed. Source TypeScript parses; full npm/Vite compile and visual Chromium checks remain unverified locally. RC127 native OCI runtime gates remain to be verified by GitHub. **Certified completion 85.25%** (43 accepted, 17 partial /60), engineering estimate 85.75% provisional; strict RC not accepted. Keep `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/release. **Cumulative commit since confirmed RC126:** `Add native OCI runtime gates and fix editor-preview parity, reload recovery and collision boundaries [full-ci]`.

---

# Quorivio 0.1.0-dev — RC127 — Real native ARM64 runtime and external RC acceptance plan (2 November 2026)

**Verified GitHub baseline:** run `41377221623`, commit `d5cff85367a8e906d6e0d59a41ecf82477245b99`: all RC126 full CI jobs completed successfully, including separate native AMD64/ARM64 builds and Docker Hub `latest`/`sha-d5cff85367a8` publication. **RC127 local development:** replace the QEMU-based ARM64 OCI *runtime* test with independent native ARM64 and AMD64 runners, disposable PostgreSQL 18, CPU/UID/runtime and HTTP/CSP probes. Added a deterministic action plan for the 17 outstanding external gate approvals. No operator evidence is fabricated. **Local RC127 Python suite: 1,661 tests passed (1 skipped)**; source/archive inventories verified. Native Docker runtime/Node/TS/GitHub CI for RC127 still require the next run. See `docs/RC_CYCLE127_NATIVE_RUNTIME_AND_EXTERNAL_ACCEPTANCE.en.md`.

**Certified completion: 85.25%** (43 accepted / 17 partial, 60 gates); provisional local estimate 85.75%. **Strict RC not ready** without independent review. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit, push or release performed. **Suggested commit after RC126:** `Run native ARM64 and AMD64 OCI runtime acceptance and track external RC approvals [full-ci]`.

---

# Quorivio 0.1.0-dev — RC126 — CI regression compatibility with native Docker pipeline (2 November 2026)

**Actual GitHub result:** run `41371521619` at commit `d0aa86bd9efe12180e418344aabd9255e5056a3a` completed **failure**. Production quality gate passed TypeScript/Vite build, real PostgreSQL/Chromium checks and ClamAV, then failed in the late Kubernetes wizard/worker Python suite: 8 obsolete CI-workflow assertions out of 1,656 tests (1,648 passing). The final RC campaign summary failed as a consequence; Docker native image jobs were skipped (not executed). This is not evidence of a repeat QEMU hang or a completed Docker Hub publication.

**RC126 change:** update seven historical Python test suites containing eight obsolete expectations about single-job Docker build/tagging and legacy release job names. Assertions now inspect parsed GitHub Actions job boundaries, verify manual opt-in vs explicitly marked `[publish-docker]` push, require the full RC campaign for commit publication, preserve image-build/Trivy prerequisites, and prohibit credentials/publishing in rootless Podman smoke. Keep real `linux/amd64` and `linux/arm64` runners and fail-closed manifest checks from RC125 untouched. Run these eight suites in the early pre-npm preflight, alongside existing RC125 native digest failure tests; late full suite remains mandatory. See `docs/RC_CYCLE126_CI_NATIVE_PUBLISH_CONTRACTS.en.md`.

**Evidence:** 57 targeted tests executed locally: 56 passed, one environment-dependent skip, historical receipts and current SHA-256 inventory verified. A local attempt at the entire Python suite exceeded the execution limit; this is not a full-suite pass. The revised GitHub workflow, Docker Hub authentication, actual native ARM64 push and manifest still require GitHub execution. **Certified product completion: 85.25%** (43 accepted / 17 partial out of 60); engineering estimate **85.75%** remains provisional. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit, push, Docker publication or release by assistant.

**Suggested commit after confirmed RC125:** `Align legacy CI contracts with native multiarch publication and gate both digest builds [full-ci]`.

---

# Quorivio 0.1.0-dev — RC125 — Native multiarch Docker publication (2 November 2026)

**Root cause:** GitHub Docker Hub job `41361426087/attempts/2` reports `qemu: uncaught target signal 4 (Illegal instruction)` during ARM64 `npm install`; AMD64 finishes successfully. **Fix:** separate native Ubuntu AMD64 and ARM64 GitHub runners, push by digest only, validate both architectures and assemble/tags the manifest in a later protected job. Per-platform 35-minute and manifest 10-minute timeouts; no implicit publishing with `[full-ci]`. All previous authorization and CI acceptance conditions are retained. See `docs/RC_CYCLE125_NATIVE_DOCKER_PUBLISH.en.md`.

**Evidence:** local workflow contracts and simulated Docker failure-injection PASS. Native hosted ARM64 build, authenticated Docker Hub push and final registry index **not yet verified**. **Certified completion: 85.25%** (43 accepted, 17 partial gates / 60). RC124 provisional **85.75%** engineering estimate remains unpromoted. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push or publication.

**Cumulative commit since RC122 (RC123–RC125):** `Fix native multiarch Docker publication and improve editor media uploads and magnetic grid guides [full-ci]`.

---

# Quorivio 0.1.0-dev — RC124 — Smart alignment guides and absolute grid (2 November 2026)

**CI baseline:** RC122 run `41350047731`, all 11 automatic campaign jobs succeeded; overall run was cancelled due to a stuck Docker publication. RC123 cumulative has not been committed yet.

**RC124 functional work:** transient independent-axis magnetic alignment guides for page and master/scheme editing, visible absolute 5% grid and correct group bounding-box snapping, collision rejection, pointer transparency and no persisted guide state. See `docs/RC_CYCLE124_SMART_GUIDES_AND_GRID.en.md`.

**Certified completion: 85.25%**, 43 accepted and 17 partial gates out of 60. **Local engineering estimate: 85.75% (+0.50 provisional)** only if the proposed narrow A1-SMART-GUIDES subgate passes the full CI and is formally accepted; the certified ledger is unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Cumulative commit RC123–RC124:** `Unify safe editor image uploads, bound Docker publication, and add PowerPoint-like alignment guides with absolute grid snapping [full-ci]`. No commit, push or publication by the assistant.

---

# Quorivio 0.1.0-dev — RC123 — Editor media lifecycle and bounded Docker publication (2 November 2026)

**Verified baseline:** GitHub run `41350047731`, commit `a97b80b8d09ebd1a6054111bf88326581e2cc80f`: **11/11 automatic RC jobs passed**, but the overall run ended cancelled because its Docker publication job stalled. Automated quality is verified; Docker Hub publication is not.

**RC123:** unify safe filename-based MIME fallback for five editor media flows (Logo, backgrounds, asset library, fill images, converted image import). Add real browser file-chooser + disposable PostgreSQL persistence acceptance to CI, not yet GitHub-certified. Bound the explicit `[publish-docker]` job to 45 minutes while `[full-ci]` remains non-publishing. Details: `docs/RC_CYCLE123_MEDIA_PICKER_AND_PUBLISH_BOUNDARY.en.md`.

**Certified completion:** **85.25%**, 43 accepted / 17 partial gates of 60; unchanged pending GitHub confirmation. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, release or external publication.

**Suggested commit since RC122:** `Unify safe editor image uploads and bound authorized multiarch Docker publication [full-ci]`.

---

# Quorivio 0.1.0-dev — RC122 — Historical CI contract alignment (1 November 2026)

**Previous full CI:** GitHub Actions `41347115255` on commit `993189dd67cd555825afdbbf77e7352e5148cde4` passed frontend compilation, Chromium and PostgreSQL browser acceptance, and backup JSON export. It failed in the late Python integration suite, where two historical tests asserted adjacent browser commands and scanned only the first 1,300 characters of the English handoff for progress.

**RC122 fix:** retain real browser and conflict-visibility preflights, validate their execution order within the same workflow job independent of additional preflights, and check the first handoff section against the live gate ledger without arbitrary byte limits. Added five positive/negative source contracts and an early CI step running both historical suites before npm. Application code unchanged. Previous inventory preserved immutable; no attempt to hide failures.

**Certified completion:** **85.25%**; 43 accepted / 17 partial gates out of 60, unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC122 GitHub full CI not yet executed; no assistant commit, push, or publication.

**Suggested commit since RC121:** `Align historical browser ordering and handoff progress checks with current CI contracts [full-ci]`.

---

# Quorivio 0.1.0-dev — RC121 — Safe page-draft JSON export (1 November 2026)

**Previous full CI:** GitHub Actions `41341765759` at commit `494416c3cc3c20db6c3da6330ba69d42df51196c` passed the React/TypeScript build, early Chromium editor acceptance, PostgreSQL audience tests, and the real editor's autosave/conflict/merge flow, then failed on `page.expect_download()` in `tools/ci_browser_editor_postgres.py`. The downloaded failure artifact reported `JS errors: ['invalid_draft_value']`; the page-thumbnail context menu remained open with no export. Downstream RC jobs were skipped.

**RC121 fix:** the export path now removes `undefined` *optional object properties* from in-memory widget models before strict validation and JSON serialization, for both the draft and its baseline. Required page fields are still validated; array holes, non-finite numbers, unsupported values, cyclic objects, duplicate widget IDs and prototype pollution remain rejected. Exports do not mutate live editor state and keep the v2 format and revision/merge invariants. A failed export leaves the menu open with an accessible error instead of a silent click. Five API Node regressions and five Python preflight contracts were added. The full PostgreSQL browser test still requires an actual downloaded JSON file and its original `format` and `base_revision` assertions.

**Certified completion:** **85.25%**, 43 accepted and 17 partial gates out of 60, unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC121 full GitHub CI is pending; no assistant commit, push or publication.

**Suggested commit since RC120:** `Handle optional widget props safely in page draft JSON exports and preserve strict backup validation [full-ci]`.

---

# Quorivio 0.1.0-dev — RC120 — Visible editor revision-conflict status (1 November 2026)

**Previous CI:** GitHub Actions `41338170505`, commit `273196b30ab24f0e71d198c1dda1a75f24a08023`, passed TypeScript build, initial Chromium editor acceptance and Chromium PostgreSQL audience acceptance. It failed at `Chromium editor PostgreSQL persistence and conflict acceptance`: the text `Conflitto di revisione` existed in the DOM but was not visible. Dependent campaign jobs were skipped.

**RC120 fix:** the actual CI DOM shows the preview toolbar flex layout shrinking the conflict status until it becomes visually clipped. The status now has a non-shrinking readable width; on narrow screens error status is positioned directly below the header, without disabling conflict detection, PostgreSQL version checks or reconciliation. Conflict styling applies whenever `pageConflict` is true, even without a separate save error. Chromium regression uses the production stylesheet at widths 1440, 1100, 960 and 390 px; existing real PostgreSQL conflict visibility and merge checks remain mandatory.

**Certified completion:** **85.25%**, 43 accepted and 17 partial gates out of 60, unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full RC120 CI not run yet. No assistant commit, push or publication.

**Suggested commit since RC119:** `Prevent editor revision conflict status from collapsing and test real Chromium visibility [full-ci]`.

---

# Quorivio 0.1.0-dev — RC119 — Content-only autofit and stable group duplication (1 November 2026)

**Previous CI:** GitHub Actions `41336263788`, commit `68b82e3846e1ba62db28495ecc431b09c49ab0b5`, passed release documentation checks and React build, then the Chromium editor test reported 3 widgets after group duplicate (expected 5). The attached browser screenshot shows short text widgets extended to the bottom of the canvas. Downstream RC jobs were skipped.

**RC119 root cause and fix:** the auto-fit effect used the outer widget `scrollHeight`, including resizing controls extending past its borders; this triggered repeated layout expansion for short labels and exhausted collision-free duplication room. Auto-fit now measures inner content scroll height versus its bounded frame, explicitly excluding resizing chrome. The Chromium test checks short-fixture geometry before duplication and asserts immediately on native placement-rejection dialogs, retaining exact two-widget selection, five after duplication and three after one Undo.

**RC certification:** 85.25% (43 accepted, 17 partial / 60), unchanged; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full GitHub CI including real compiled React/Chromium is still required. No assistant commit/push/publication.

**Commit suggestion since RC118:** `Prevent resize handles from causing runaway widget autofit and restore Chromium group duplication [full-ci]`.

---

# Quorivio 0.1.0-dev — RC118 — Localized release-documentation preflight correction (1 November 2026)

**Verified status:** RC117 full CI GitHub Actions run `41332909058` (commit `90cef44a8e32cca63c08b9d9e6374e100ff4284b`) failed early on historical documentation checks: four tests require the decimal-comma Italian percentage `85,25%` but the RC117 active Italian headers used `85.25%`. Frontend compilation and the Chromium editor tests did NOT run, so the previous Undo bug remains unverified end-to-end. ClamAV passed.

**RC118 fix:** current localized release headers now display the certified score **85,25%** in Italian and **85.25%** in English. The early `verify_rc_release_status.py` guard computes the score from the actual `RC_GATE_MATRIX.json` ledger through `rc_gate_audit`, and verifies exact locale-specific percentages in the CURRENT sections only. Negative tests reject missing scores, stale scores, and wrong decimal separators; the existing flags and exact cycle verification remain. The audit ledger is untouched: 43 accepted and 17 partial gates out of 60.

**Further full-suite regression repairs:** the historical browser-contract test now checks the exact accessible selection helper instead of two obsolete `.check()` calls; Chromium requires Shapes and Lines in the palette and rejects legacy Separator. Strict 5→3 widget counts, selected accessible rows and one-step Undo remain mandatory.

**Limitations:** GitHub full CI, especially real Chromium group duplication / single Undo / Redo, remains to be verified. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, Docker publication, or promotion to final RC.

**Suggested commit since RC117:** `Fix locale-specific RC completion headers and enforce ledger-matched release documentation [full-ci]`.

---

# Quorivio 0.1.0-dev — RC117 — Atomic auto-fit Undo (1 November 2026)

**Status:** RC116 full CI GitHub run `41330955017`, commit `086274a5725a6e8b5d852aabb9cab463057882d4`, compiled TypeScript successfully and created exactly 5 widgets after two-widget duplication, but a single Ctrl+Z left 5 widgets instead of restoring the original 3. ClamAV passed; downstream campaign jobs were skipped.

**Fix:** `WidgetCanvas` previously recorded DOM-computed `autoFit` layout corrections as independent user-edit history entries. The page editor now uses `reconcileWidgetAutoFit` to incorporate a derived geometry update into the same history step. It rejects stale-render updates, changed widget identities, and active pointer gestures. The real Chromium browser gate focuses a non-editable toolbar control before sending Ctrl+Z and keeps its strict count assertions: 5 after duplication, 3 after exactly one undo; no multi-undo masking. New Node tests assert duplicate -> auto-fit -> single undo -> redo and stale-effect rejection. A fail-closed RC117 source preflight runs before npm.

**Limits:** Full GitHub CI RC117 pending. Certified completion stays **85.25%**, 43 accepted/17 partial of 60; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push or Docker publication.

**Suggested commit since confirmed RC116:** `Keep auto-fit adjustments in the originating Undo step and verify Chromium group undo [full-ci]`.

---

# Quorivio 0.1.0-dev — RC116 — Deterministic Chromium group selection (1 November 2026)

**Status:** RC115 full CI (GitHub run `41328071305`, commit `731bf6e0505f9431ae51abc46839437d31e2f155`) passed the API/frontend compile and early Chromium steps but failed in `ci_browser_editor.py`: a group duplicate yielded 6 widgets instead of the asserted 5. The aggregate campaign failure was downstream.

**Diagnosis and fix:** the browser acceptance test checked two boxes without unchecking a third widget potentially retained from earlier layer and undo actions. It now explicitly configures First/Second via real accessible controls, unchecks any other selection and checks both accessibility inputs and canvas selected IDs. The exact post-duplicate count of five, deletion confirmation, undo, collision and Chromium execution remain mandatory. A desynchronization fails with actionable diagnostics. No application duplication logic or expected widget count was weakened.

**Status:** certified product completion 85.25% (43 accepted and 17 partial of 60 gates), `rc_strict=false`. Full GitHub CI RC116 pending. No publication.

**Suggested commit since confirmed RC115:** `Make Chromium group-selection acceptance deterministic and retain strict duplication checks [full-ci]`.

**Release flag:** `publish_image=false`.

**Release flag:** `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC115 — Frontend strict TypeScript build hotfix (1 November 2026)

**Status:** RC115 cumulative from committed RC114; full CI RC114 failed in `Production quality gate` at the frontend `npm run build`. Early preflight, 567 API and 165 frontend tests had passed. Certified completion remains **85.25%** (43 accepted and 17 partial of 60 gates), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Correction:** Explicitly type auto-fit/collision candidate arrays (TS7022/TS7006); include `showTitle` and `autoFit` in the editor's `PageDesign`-derived Pick (TS2339); narrow shape, line direction and stroke dash controls to `WidgetTextStyle` discriminated unions (TS2345). No API changes, validation bypass or weakened compiler checks. RC115 regression preflight, including negative mutations, executes before npm.

**Limits:** Local npm installation is unavailable because the registry cannot be reached (`EAI_AGAIN`); full TypeScript/Vite compile remains an obligatory GitHub CI gate. No commit, push, tag or publication.

**Suggested commit since RC114:** `Fix strict TypeScript inference for widget autofit, editor properties and graphic styles [full-ci]`.

---

# Quorivio 0.1.0-dev — RC114 — CI editor preflight compatibility and fail-closed upload validation (1 November 2026)

**Status:** RC114 cumulative local correction to RC113. GitHub full CI for commit `6a51c67074a4dccb481e13516f4dc04601c2ada7` failed in the early RC89 legacy source-contract preflight (2/8 tests); later stages were not executed. RC107 is still the last successful full-CI release baseline (run `41309042012`). Certified completion **85.25%** (43 accepted, 17 partial / 60); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**CI regression repaired:** Two obsolete RC89 source-string expectations mistakenly demanded unconditional background-menu closure after uploading and pre-RC110 allowlist ordering. The RC110+ behavior instead closes the upload menu only when the server successfully applies the image, preserving a visible error on rejection; answer text/background formatting now has additional strictly validated properties. The restored legacy tests inspect the current safe behavior, and five RC114 tests include negative mutations that fail if silent close/error swallowing or color validation returns. New preflight executes before npm; previous RC113 inventory is retained as immutable historical evidence. Only the redundant legacy Separator palette icon was removed; editor semantics remain unchanged.

**Verification and limitations:** Local RC89 and RC114 preflight, affected prior tests, Node API/frontend suites and package checks; the GitHub full CI for RC114 is required before declaring this issue resolved in the remote build. No commit/push/tag/image publication performed.

**Suggested commit since RC113:** `Align legacy editor CI assertions with safe background uploads and validated answer styling [full-ci]`.

**Additional full-suite reconciliation:** A complete 1,607-test Python run found three further stale/graphic contracts: the canvas menu right-click expectation, Shift+Arrow resize now disabling auto-fit, and duplicated legacy Separator/Line icons. The old contracts are now updated to verify context hit-testing and collision-safe keyboard resizing; the obsolete Separator icon is removed from the insertable mapping, leaving unique icons for all 20 insertable widgets. The historical Separator remains supported in saved documents. RC114 includes two further negative/graphic regressions. The full suite must be rerun after packaging and in GitHub Actions.


---

# Quorivio 0.1.0-dev — RC113 — Inline editing, media upload, optional titles, fitted content, and graphic shapes/lines (1 November 2026)

**Certified baseline:** RC107 full CI `41309042012` SUCCESS, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, Docker Hub published. RC108–RC113 remain cumulative **uncertified local changes**. Version `0.1.0-dev`, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Certified completion remains **85.25%** (43 accepted/17 partial of 60).

**Editing and titles:** Double-click activates in-place text editing without launching Widget Properties. Properties remain available through explicit context-menu commands. `showTitle` defaults to true and is strictly validated; page/master properties expose the switch without removing saved text or semantic accessible names.

**Media:** Logo/Image uploads accept OS file-picker JPEG/JPG and supported MIME fallback, preserve server-side signature scanning, validate the returned media UUID, refresh the library, clear autosave blocked state and provide useful diagnostics rather than reporting an early missing attachment as upload failure. Background uploads are a separate flow and still require real browser/PostgreSQL verification.

**Content fitting:** Shared `WidgetContentFit` observes geometry and content and uniformly reduces visual contents to fit authored rectangles, without moving widget borders/handles. The editor displays a percentage status by Delete only when scaling is active. The accessibility reading mode is intentionally unscaled.

**Graphics:** New Shapes and Lines replace Divider in the creation palette, without deleting legacy divider data. Standard editable SVG polygons and four line directions support fill, outline, width, dash and color. Graphic widgets may overlap interactive widgets; collision rejection between ordinary widgets remains unchanged. Decorative overlays do not intercept live participant actions.

**Acceptance:** Node and targeted local checks and immutable SHA-256 manifest; GitHub full CI and real physical/user browser upload and resizing acceptance remain pending. Do not promote the certified gate percentage or announce a final RC. No commit, push, tag or publication performed.

**Cumulative commit since RC107:** `Complete grouped PPTX and editor workflows, fix asset uploads and inline widget editing, and add scalable graphic shapes and lines [full-ci]`.

---

# Quorivio 0.1.0-dev — RC112 — PowerPoint-style master editor, Footer and rulers (1 November 2026)

**Certified baseline:** RC107 GitHub full CI `41309042012` SUCCESS, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, Docker Hub published. RC108–RC112 cumulative changes remain **uncertified on GitHub**. Version `0.1.0-dev`; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Certified completion stays **85.25%** (43 accepted, 17 partial of 60); no local-only promotion.

**Slide scheme editor:** RC105 selected-only border-box resize handles are now shared with the master canvas; Exit remains above overlapping content and receives pointer hits. The top PowerPoint-like ribbon groups Insert, Align, Distribute, Save, and a horizontal widget rail enables adding non-media widgets. Masters support up to 16 valid widgets; a single Title and Footer each plus multiple generic kinds. Persisted master widgets are inherited by page views, with result/source links remapped to inherited IDs. Media widgets (Image, Video, Logo, PDF) are shown in the master rail and enabled only when the session library contains a compatible authorized asset; their asset selection is editable in master properties.

**Configurable footer:** central session title vs custom label, font/size/bold/italic/underline/color, geometry, independent page-number visibility and placement within the Footer (0–100% in both axes), separator visibility and color. Existing footers retain the 10px lower-right number when custom coordinates are absent. React and native PPTX use the same customizable numbering, with strict API validation; numbers remain dynamic by slide order.

**Page editor rulers:** the same horizontal and vertical rulers displayed in the master are now visible around the normal page editor canvas, responsive on desktop/mobile while retaining 16:9 ratio.

**Evidence and limits:** Node API 567/567 and frontend 159/159 passing. Native Chromium CSS checks on 1440px and 390px verify selected-only handle positions, Exit hit target and page ruler. Generated PPTX checks cover custom number placement and suppression plus separator. Full React/Vite production build and authenticated end-to-end master-editor gestures still require GitHub full CI. No commit/push/tag/image publication.

**Suggested cumulative commit since RC107:** `Export grouped-question PPTX, improve interactive widgets and backgrounds, fix previews, and complete draggable slide schemes and configurable footer [full-ci]`.

---

# Quorivio 0.1.0-dev — RC111 — Rehearsal visibility, result text wrapping, scheme navigation (1 November 2026)

**Baseline:** RC107 GitHub full CI `41309042012` SUCCESS and Docker Hub publication, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`. RC108–RC111 cumulative changes remain **uncertified on GitHub**. Version `0.1.0-dev` unchanged. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Presenter / Participant / Side-by-side preview:** The authenticated page editor sits in a fixed `z-index:9000` layer, while its body-portalled rehearsal backdrop was below it at 5000. All three buttons updated pressed state but displayed the modal under the editor. The global body rehearsal backdrop now stacks at 15000, above the editor and its draggable property/ribbon windows (12000). The modal keeps its existing focus trap, accessible dialog, click-away closure and page-specific unsaved preview state. A real Chromium CSS geometry regression checks hit testing above the editor at desktop and mobile widths; the compiled React rehearsal CI regression now checks actual topmost hit testing in addition to DOM presence. Full application acceptance still requires GitHub.

**Linked result widgets:** Previously the source question and long answer labels were forced into a single ellipsized line. They now wrap to the actual widget width in bar/table/cloud and other linked modes, break long unspaced terms safely and remain scroll-accessible when manually sized too short. Count values and chart tracks retain their semantics. CSS tests use native Chromium desktop/mobile viewports and verify multi-line text without horizontal overflow. Source data/aggregation is unchanged.

**Scheme editor discoverability:** Retain the global title/footer scheme canvas and concurrency-safe save. Add a dedicated `Editor degli schemi` link to the authenticated dashboard navigation for an open session and a `▤ Schemi` button in the fullscreen page-editor header, in addition to the existing `Modifica schemi` action above the thumbnail strip. Opening the scheme editor from the fullscreen page editor blocks navigation while autosave is pending to prevent data loss.

**Acceptance and limits:** Node API 565/565, web 157/157, RC111 contract tests and native Chromium CSS smoke tests pass locally. The npm offline cache is incomplete, so a fresh production React/Vite build and end-to-end application modal test must be verified by GitHub CI. Certified completion remains **85.25%** (43 accepted, 17 partial of 60); do not promote automatic or independent gates without evidence. No commit, push, tag or Docker publication performed.

**Suggested cumulative commit since RC107:** `Export grouped question PPTX, improve response inputs and footers, fix JPG backgrounds, word clouds and floating previews, and expose slide schemes [full-ci]`.

---

# Quorivio 0.1.0-dev — RC110 — Background JPG upload, ranked clouds and free-answer field sizing (1 November 2026)

**Baseline:** RC107 GitHub full CI `41309042012` SUCCESS and Docker Hub published, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`. RC108–RC110 cumulative local changes are **not yet certified** by GitHub CI.

**Background upload fix:** The canvas context menu opens the system file picker and calls the authorized `/api/sessions/:id/backgrounds` raw-image upload. On success the returned session-scoped asset id is applied to the current page, background library is refreshed, and page autosave retains the ID. Errors no longer silently close the canvas menu: pending and failed upload states appear in the menu with `role=status`, and only a successful server response closes it. JPG, JPEG, PNG, GIF, WebP are accepted with MIME fallback for common platform file pickers. API remains fail-closed with size, image-signature, ClamAV and authorization checks. *The real OS-picker/JPG/PostgreSQL/browser end-to-end path remains to be certified in CI and deployment.*

**Word clouds:** Top five ranked words/options have five different accessible colors; ranks six onward share a neutral color. Count descending with stable alphabetical tie-break; deterministic, without mutating source data. Applied to presenter-linked results, widget results and moderated audience topic word cloud. Other chart modes retain original ordering.

**Free text response field dimensions:** New `style.answerFieldWidth` (25–100%) and `style.answerFieldHeight` (48–400px) can be set from the floating ribbon and widget Properties. Shared `answerInputStyle` applies to the actual participant textarea, rehearsal and canvas preview. Backend strictly validates integer ranges and disallows arbitrary CSS/HTML; existing documents with unspecified values use 100%/96px. This does not change submit-button size or manual outer widget resize. Auto-fit remains available where free layout space permits.

**Cumulative:** RC108 editable grouped-question PowerPoint and RC109 responsive answer controls/auto-fit/single-line footer remain included. Node API 565/565, web 157/157, RC110 targeted tests passed locally. The Python full suite did not complete within the available timeout, and integrated browser+real PostgreSQL upload is unverified. Version remains `0.1.0-dev` and the certified RC gate score remains **85.25%** (43 accepted, 17 partial of 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Commit/push/tag/publication not performed.

Suggested cumulative commit since the last confirmed RC107: `Export grouped question PPTX, improve editor answers and footer, and fix JPG backgrounds, cloud colors and response field sizing [full-ci]`.

---

# Quorivio 0.1.0-dev — RC109 — answer controls, auto-fit and single-row footer (1 November 2026)

**Baseline:** RC107 GitHub full CI `41309042012` SUCCESS; the maintained SHA `99a801ab7623347ba776b8214d054aa872ddb5c6` is published on Docker Hub. RC108 and RC109 are local cumulative changes **not yet GitHub-CI certified**.

**Editor and answer controls:** Questions, timed quizzes and audience-topic questions now show their real (disabled preview) Submit button on the edit canvas, including independent nested questions. Answer text boxes and options have independently configurable font family, font size, text color, bold and italic; the answer button font size (12–40 px) is configurable from the PowerPoint-like floating ribbon and the widget properties dialog. Shared style helpers apply in the authenticated participant surface, rehearsal and editor. Fields are validated strictly by the API and cannot smuggle arbitrary CSS or HTML.

**Auto-fit:** Eligible text/interactive widgets expand to fit their content by default after text, font, or answer-control changes. Growth is bounded to the 16:9 slide and uses the existing collision-rejection policy. A manual edge-resize or Shift+Arrow resize disables auto-fit only on that widget; a Properties checkbox reenables it. The algorithm never silently moves other widgets or writes outside the canvas. If the slide has no free space, content cannot be guaranteed to fit without manual rearrangement (deliberate fail-closed choice).

**Footer:** New footers use a 7%-height single-row strip starting at 93%, center the session title horizontally, add a subtle separator line above, keep transparent background, and preserve the independent 10 px lower-right page number. Previously saved custom geometries remain unchanged; legacy normalization still works.

**Previous cumulative RC108:** Native editable PowerPoint export of grouped questions and rich text with no answer-key disclosure remains included.

**Verification:** API Node 565/565; frontend Node 154/154; RC109 Python contracts and old footer/rehearsal contracts passed locally. Chromium real application and full CI remain to be verified via GitHub.

**Certified weighted completion:** 85.25% (43 accepted / 17 partial, 60 gates). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No additional gate credit without evidence. Suggested cumulative commit since RC107: `Export grouped questions to PPTX and improve editor answers, auto-fit and slide footers [full-ci]`. No assistant commit, push, tag or image publishing.

---

# Quorivio 0.1.0-dev — RC108 — native PowerPoint multi-question fidelity (1 November 2026)

**Verified baseline:** RC107 GitHub full CI run `41309042012` **SUCCESS**, commit `99a801ab7623347ba776b8214d054aa872ddb5c6` on `main`; 11/11 automatic RC campaign jobs succeeded. Docker image `desalvo/quorivio:latest` was published for this commit. This is the new committed baseline. No assistant remote operations.

**RC108 functional development (local, pending CI):** native PowerPoint export now writes the entire visible content of grouped question/timed-quiz widgets, including up to five nested questions, labels, descriptions, individual options, and field-specific editable rich-text runs. UTF-16/Unicode formatting and explicit validation follow the API contract; invalid nested IDs, missing mark targets and oversized output fail before publishing a partial deck. Correct answer IDs and private answer keys are never exported in this public visual deck. Reimporting such a PPTX yields an **editable plain text widget**, NOT a reactivated multi-question quiz. Changing PowerPoint text does not change Quorivio quiz logic. Added 9 real-PPTX regressions to the post-dependency CI quality gate. Details: `docs/RC_CYCLE108_GROUPED_QUESTION_PPTX.en.md`.

**Certified weighted completion remains 85.25%** (43 accepted / 17 partial, 60 total). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. A green CI is necessary but does not replace independent device, privacy/accessibility, Office fidelity and operational sign-offs. New code receives no RC gate credit prior to external verification. Suggested next commit since RC107: `Export complete grouped questions and styled answers in editable PowerPoint slides [full-ci]`.

---

# Quorivio 0.1.0-dev — RC107 — ANSI-aware Vite preview CI readiness (1 November 2026)

The RC106 full CI in `logs_111954785384.zip` completed Chromium browser checks, but `ci_preview_proxy_guard.py` failed incorrectly with `compiled-preview readiness evidence is absent`. Vite's colorized terminal startup banner has ANSI sequences between `Local`, `:` and the URL. RC107 strips ANSI styling from a diagnostic copy of the log, preserves strict startup host/port checks and fail-closed socket/proxy diagnostics, and adds regressions using the reconstructed observed banner and negative failure fixtures. `docs/RC_CYCLE107_ANSI_PREVIEW_GUARD.en.md`.
**Certified gate-weighted readiness: 85.25%** (43 accepted, 17 partial / 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. GitHub push commit RC106 `6b5cd19230c8b68fe4ba852abbb6236b24c06a5a` is the confirmed baseline; RC107 only is new. No assistant commit/push/tag/publication.

---

# Quorivio 0.1.0-dev — RC106 — Chromium preview WebSocket fail-closed and floating page contracts (1 November 2026)

**RC106 CI correction:** GitHub run `41305315027` on commit `454eaf729c9487146f2c89a47178a64161d5683b` (RC105) failed in the Python discovery phase: one historical test still demanded the obsolete inline `pageContextOpen&&<section ...>` instead of the actual draggable `EditorFloatingWindow` body portal. Updated this contract to verify portal ownership, draggable header and absence of the old inline drawer. The other visible `ECONNREFUSED` entries were Vite `ws proxy error` messages from the compiled preview forwarding `/live` to localhost:8080 before the API started. Chromium acceptance reported success because Playwright `pageerror` does not cover preview server proxy errors. RC106 isolates the offline compiled preview (`preview.proxy={}`), preserves the real API proxy for Vite development, and adds a fatal preview log guard on every Chromium-step exit. Real WebSocket/PostgreSQL acceptance stays mandatory and is not replaced by the offline UI fixture. Targeted unit/negative tests added. No claim of external CI success before a new GitHub run. Details: `docs/RC_CYCLE106_CI_PREVIEW_AND_PORTAL.en.md`.
**Certified gate-weighted readiness: 85.25%** (43 accepted, 17 partial / 60 total, total weight 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; strict RC and independent compliance sign-offs not certified.
**Commit baseline:** the maintainer's RC105 commit `454eaf729c9487146f2c89a47178a64161d5683b` is confirmed by the `push` run; RC106 changes are uncommitted and should be described alone in the next commit message. No assistant commit, push, tag or publication.

---

# Quorivio 0.1.0-dev — RC105 — draggable floating widget panels and corrected resize handles (1 November 2026)

**RC105 local changes:** corrected selected-only resize handles at widget border corners and rotation geometry, bypassing art-theme positioning conflicts; PowerPoint-style ribbon now renders in a viewport-fixed portal and cannot shift the canvas; widget properties and page settings are draggable viewport-bounded windows. Automated Chromium CSS geometry 1440/390px and source contracts added to CI. No new GitHub gate accepted for RC105.
**Certified gate-weighted readiness: 85.25%** (43 accepted, 17 partial / 60 total, total weight 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No new CI certification, final RC declaration or Docker publication.

**Committed baseline (maintainer):** RC102 SHA `b3d753e06f6eca2bf771bae7699c65f9370ed399`; CI full campaign `41265300884` SUCCESS. RC103 + RC104 + RC105 remain uncommitted by the maintainer (explicitly stated after RC103), and the next commit message must cover BOTH cycles since RC102. No assistant commit, push, tag or remote mutation.

**RC104 completed locally:** native PPTX importer/exporter now preserves per-span bold/italic/underline/strike, font, size and color for editable text, notes, titles/footers and top-level question/option labels. PowerPoint OOXML runs survive a verified import → Quorivio marks → PPTX export roundtrip. The converter validates marks independently of backend; UTF-16 index handling preserves emoji. Added seven native regression cases and a post-dependency GitHub CI step. See `docs/RC_CYCLE104_PPTX_EDITABLE_RICH_TEXT.en.md` and IT companion. Existing QR export RC103 remains cumulative. No gate moved to accepted for this local-only work.

**Next:** run RC104 `[full-ci]` after maintainer commit; then independent Office UI/physical-device, GDPR/AGID, TLS/CSI, OIDC and recovery sign-off; only credit narrowly proven scopes. Suggested cumulative commit: `Add participant QR PowerPoint export and editable rich-text PPTX roundtrip; reconcile thumbnail browser gate [full-ci]`.

---

# Quorivio 0.1.0-dev — RC103 — native thumbnail acceptance and participant QR PowerPoint export (1 November 2026)

**Certified gate-weighted readiness: 85.25%** (43 accepted, 17 partial / 60 total, total weight 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Do not declare final RC, independently certified accessibility/privacy or production publication.

**Committed baseline (maintainer):** RC102 SHA `b3d753e06f6eca2bf771bae7699c65f9370ed399`, full RC campaign GitHub Actions `41265300884` SUCCESS (workflow_dispatch, 2026-11-01; 11/11 mandatory jobs). Container publication was skipped. This RC103 package consists only of changes after that commit; no commit/push/tag/deployment/publication by the assistant.

**Evidence reconciliation +0.50 points:** native real-browser thumbnail reordering on compiled React passed Chromium, Firefox and WebKit (desktop 1440 and mobile-size 390). Firefox/WebKit quality job `124728693190` logs native HTML drag-and-drop, authoritative recovery after committed PUT response loss, rejected reorder and Alt+ArrowUp keyboard save. Chromium in quality job `124726769311`. New *disjoint* gate `A2-NATIVE-DND` accepted at weight 1, A2 residual partial weight 3 -> 2; A2-ORDER and A2-PAGE-JSON were already credited. Strict RC still blocked on independently reviewed visual fidelity, physical device and other parent gates. Receipt `docs/validation/RC_CYCLE103_NATIVE_THUMBNAIL_RECONCILIATION_20261101.json`; `docs/RC_GATE_MATRIX.json` is the source of truth.

**RC103 new functionality (LOCAL ONLY; zero acceptance credit):** PowerPoint export now renders each QR widget as a scannable PNG with a readable, editable, clickable participant URL below. The API supplies the canonical public join URL to the isolated converter only for decks containing QR widgets; reusable portable JSON export remains unchanged and does not persist the join credential. The worker includes pinned Python `qrcode==8.2`; malformed, missing, presenter or relative links fail closed rather than becoming misleading QR images. Exported QR decks are static: rotating/revoking the join token makes downloaded codes stale. 4 targeted native PPTX checks; complete GitHub API/export/worker integration and operator scan on a phone still need verification. No claimed fidelity for unrelated interactive widgets.

**Next closure:** get RC103 `[full-ci]` green (standard + optional browser PostgreSQL/cross-browser/container), then schedule external manual audit for physical devices, OIDC providers, public TLS/CSI RWX, accessibility, GDPR and production restore. Keep auto-publication disabled except explicit separately authorized `[publish-docker]` policy.

**Suggested single-line post-RC102 commit:** `Reconcile native cross-browser thumbnail gate and export participant QR links in PowerPoint [full-ci]`.

---

# Quorivio 0.1.0-dev — RC102 — floating canvas context and explicit commit CI modes (1 November 2026)

**Verified RC readiness: 84.75%** (42 accepted, 17 partial of 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false` by default. Explicit `[publish-docker]` changes publication behavior only after every extended gate passes.

**Last confirmed commit baseline:** RC100 `4930ee872798a70ad3ad92f907b647098d339adf`, standard CI run `41256022328` green. RC101 and RC102 changes are cumulative since that commit; maintainer has not confirmed a newer commit. No commit, push, tag, Docker publication or remote mutation by the assistant.

**Extended CI diagnosis:** uploaded `logs_111827641365.zip`, Production quality gate, Chromium `tools/ci_browser_editor.py` through `ci_editor_context_tools.ensure_canvas_tools_open()`: the `Strumenti di selezione e allineamento` button is DOM-visible but fails `elementFromPoint`, covered by the fixed editor header or another layer; the summary RC job fails downstream. The earlier RC101 horizontal palette check passes.

**RC102 frontend fix:** the page/canvas background context menu is portalled under `document.body`, outside transformed/clipped editor ancestors. Dedicated fixed viewport geometry below the header, high stacking level and scroll constraints make entry buttons truly pointer-interactive on desktop and mobile. Outside pointer and Escape dismiss it; widget context menus remain independent. Real Chromium offline CSS/DOM smoke tested both desktop 1440×900 and touch 390×844. Full compiled-React PostgreSQL Chromium acceptance is still pending external CI.

**Commit-driven CI:** ordinary main commit => standard CI; `[full-ci]` => full optional RC campaign directly on main; `[publish-docker]` => full campaign and, **only when production quality, image build and final RC campaign summary all pass**, production-environment Docker Hub publication to immutable `sha-<12>` and `latest` tags. No pull request, non-main push, failed/skipped campaign, or workflow_dispatch campaign may publish by these markers. Manual `publish_image` remains an independent opt-in with its historical safety policy. `rc_strict` remains off by default; release status does not change.

**New local checks:** 20 targeted commit-policy/manual-policy tests, 2 real-Chromium fixture viewports, static workflow safety and no-default-publication preflight. A real CI success on RC102 is not yet available. Certified percentage remains unchanged.

**Suggested post-RC100 commit (full test run without Docker push):** `Fix Chromium canvas context overlay and add gated commit CI modes [full-ci]`.

---

# Quorivio 0.1.0-dev — RC101 — extended Chromium editor layout gate (1 November 2026)

**Verified RC readiness: 84.75%** (42 accepted, 17 partial of 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**RC100 baseline confirmed:** GitHub Actions standard run `41256022328`, commit `4930ee872798a70ad3ad92f907b647098d339adf`, passed Production quality gate and Container build gate. RC101 changes are only after that commit, and no local commit/push/tag/release was performed.

**Extended CI failure:** uploaded `logs_111825862452.zip` on the same commit: opt-in Chromium editor acceptance exits in `tools/ci_editor_mock_layout_chromium.py`. A legacy 3-column test expected the widget rail right of the canvas; RC89 had moved it to a horizontal rail above the canvas. Actual Chromium geometry showed the rail consuming 822 px of 900px viewport and the stage starting at y=900 due to an unconstrained middle grid row. Summary campaign failure is a downstream result of this validation failure, not a second independent feature bug. ClamAV real runtime acceptance passed; other opt-in campaign jobs were skipped.

**RC101 remediation:** constrain toolbar grid row to 80px and preserve the remaining viewport for the responsive 16:9 slide (mobile 64px top header); adapt Chromium layout acceptance to the current horizontal palette, with viewport metadata and overflow/visibility assertions; add dependency-free CI guard before npm. Real Chromium locally passed 9 editor/layout suites (including the formerly failing test) at 1440×900 and touch 390×844. The separate keyboard browser test requiring the unavailable local `esbuild` dependency was not run successfully and remains for GitHub. Full extended CI remains unverified; certified completion remains 84.75%.

---

# Quorivio 0.1.0-dev — RC100 — CI release metadata and package finalization hotfix (1 November 2026)

**Verified RC readiness: 84.75%** (42 accepted, 17 partial, 59 total). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Latest CI diagnosis:** the maintainer-supplied `logs_111823397377.zip` from RC99, GitHub Actions Production quality gate, runs 30 early historical-documentation tests and fails four checks because all four status/handoff file headers still identify RC98 while the current workflow verifier identifies RC99. The RC99 implementation and historical notes remain intact; RC100 corrects all four active release headers and adds a dependency-free, current-inventory-aware metadata guard, executed before other integration checks.

**Root cause:** the RC99 package assembly appended updates to documentation below archived release sections instead of replacing the active first section, and the preflight test was not rerun on the finalized ZIP. **Regression control:** validate active headers against the current inventory in CI, and re-extract the final ZIP and run both legacy and new tests against the extracted files before delivery. The previous RC99 run stopped before compilation or application integration, so those stages remain unverified for RC100.

**Commit baseline:** maintainer last explicitly confirmed a commit at RC95; RC96–RC100 remain cumulative unless a newer commit is confirmed. No commit/push/tag/release is performed by the assistant. EUPL-1.2 and version 0.1.0-dev remain unchanged.

---

# Quorivio 0.1.0-dev — RC98 — TypeScript build hotfix after standard CI (1 November 2026)

**Verified RC readiness: 84.75%** (42 accepted, 17 partial, 59 total). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

The submitted standard CI `logs_111819994228.zip` (Production quality gate; observed commit `21505ad2541d5be6135ed84fc33697146cf75b8e`) passed earlier documentation and PPTX staging preflights but stopped in `npm run build` on four TypeScript diagnostics at `apps/web/src/main.tsx`: TS18047 twice at line 834, TS2304 at line 1005, and TS2349 at line 1605. RC98 null-guards both accesses to pending formatting state, refreshes presenter navigation through its actual React `setData` setter, and passes arrays (not updater callbacks) from `WidgetCanvas` to the slide-master editor. TypeScript remains strictly blocking in GitHub CI, and no quality gate has been disabled.

**Local evidence:** 4/4 targeted source regressions, TSX syntax 0 parse diagnostics, 565/565 API Node tests, 150/150 frontend Node tests. The full strict TypeScript/Vite build could not be reproduced locally because `npm ci --offline` lacked cached dependencies; the online install attempt did not complete. The external GitHub CI must verify the build. Historical inventory verification and ZIP integrity are also checked for the cumulative package. No RC readiness increment, remote repository operation, commit, push, tag or publication is claimed.

**Suggested cumulative commit since the last explicitly confirmed RC95 commit:** `Fix RC documentation and PPTX CI staging, and resolve presenter and slide-master TypeScript build errors`

---
# Quorivio 0.1.0-dev — CI RC97 — dependency order for PowerPoint tests (1 November 2026)

**Certified RC readiness: 84.75%** (42 accepted, 17 partial out of 59 gates). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

CI logs `logs_111818903235.zip` (Production quality gate) confirm RC96 historical documentation checks 30/30 PASS, editor contracts 27/27 PASS, and RC90 footer preflight fails with `ModuleNotFoundError: No module named 'pptx'` (8 tests, 1 error). Cause: a native PowerPoint regression executed before `python-pptx` installation; RC91 also has an analogous native test. RC97 runs only Python stdlib source contracts in preflight, moves BOTH native tests after the existing converter-dependency install and leaves them in full discovery. New dependency-order regression verifies the gate topology. This does not bypass a PPTX failure or change product code. No new external CI result is claimed.

**Suggested single-line cumulative commit since RC95:** `Fix RC documentation checks and stage native PowerPoint CI tests after dependencies`

---
# Quorivio 0.1.0-dev — RC96 — CI documentation and dated inventory hotfix (1 November 2026)

**Certified RC readiness remains 84.75%** (42/59 accepted; 17 partial).

**Release state:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. The maintainer confirmed RC95 as the latest committed baseline; RC96 contains only post-commit fixes. The uploaded CI (`logs_111817757197.zip`) failed early on six documentation-acceptance assertions, before compilation. RC96 restores the explicit release flags and fixes a legacy test that pinned all future inventory dates to 31 October 2026; SHA-256 validation and immutable historical receipts remain mandatory. GitHub CI for RC96 is not yet verified.

**Post-RC95 commit suggestion:** `Fix CI release-status documentation and date-agnostic current inventory validation`

---
# Quorivio 0.1.0-dev — RC95 — selection-aware rich text and PowerPoint-style ribbon (1 November 2026)

**Certified readiness remains 84.75%** (42 accepted / 17 partial out of 59 gates); no fresh external CI evidence yet. Cumulative source includes all RC89–RC94 development since the last maintainer-confirmed commit. No assistant commit, push, tag, publication, deployment or change to remote repositories.

**Rich text selection:** changes to font family, 10–96 px size, color, bold, italic, underline and strikethrough are saved as bounded, validated, per-character range marks. The selection remains retained when a ribbon button is pressed; the editable DOM restores the highlighted range after React re-renders. Bold/italic/underline/strike buttons use the effective style of ALL highlighted characters (including title defaults and existing inline spans), toggle it off if uniformly active, and back on when pressed again. Marks are coalesced, not endlessly appended, and unrelated fields (questions, answer options, descriptions) remain untouched. There is no user-authored HTML persistence.

**Ribbon visual design:** a professional, custom PowerPoint-inspired light ribbon with vector icons and semantically grouped **Carattere, Paragrafo, Forma, Disponi** sections, explicit active states, focus visibility, touch-size targets, help labels, horizontal scrolling on narrow screens, and reduced-motion compliance. The quick toolbar keeps object fill/border, alignment and property controls separate from selection-level text formatting. Font choices match the backend allowlist; unsupported fonts are not silently accepted.

**Title/Footer:** new titles default to bold, black `#000000`, transparent fill, no outline, 24px font size. New page titles and drag-created titles follow the same defaults, with explicit scheme/instance overrides still respected. Footer center content now renders saved inline marks on the presenter/participant projection. Editing auto-derived titles and footers freezes their displayed text to preserve valid mark ranges when manual formatting is applied.

**Local checks:** API Node 565/565 PASS; frontend Node 150/150 PASS, including 7 new RC95 unit/contracts; TS/TSX source parse PASS; Python PPTX exporter compiles. **Not verified locally:** full `tsc`/Vite build (npm dependencies not available), real Chromium/Firefox/WebKit or mobile editor interactions, live PostgreSQL and fresh GitHub standard/extended CI. Those release gates stay open. Native PPTX per-character markup parity across every widget kind is not claimed.

**Suggested cumulative commit (single English line):** `Refine slide schemes and presenter navigation, add QR links and vector borders, and introduce PowerPoint-style rich-text ribbon`

---
# Quorivio 0.1.0-dev — RC94 — borderless widget defaults, vector shape outlines and floating context menus (1 November 2026)

**Certified completion remains 84.75%** (42 accepted / 17 partial of 59 gates). This cumulatively includes the work from RC89–RC93 since the last explicit maintainer-acknowledged commit. No assistant commit, push, tag, server mutation or publication. The strict release gate and image publication remain disabled.

**Widget border 0 pt (default):** backend page-design validation, canvas style, style/shape inspectors, thumbnails, live presenter, rehearsal, participant rendering and editable PowerPoint post-it export now accept and honor zero-width strokes. A color or dash preset alone does not silently enable a border; an explicit request to choose a visible border selects 1 pt, while entering 0 removes the outline without losing the chosen color. Historical zero-width widgets are not silently rewritten.

**Actual shape contours:** clipped polygon elements cannot display their rectangular CSS border. Triangle, diamond, hexagon, cloud and speech bubble now use a single SVG vector path whose geometry matches the responsive clip polygon. The vector overlay follows every widget's size/rotation, stroke color, width and solid/dashed/dotted style in the canvas, rehearsal, live presenter, participant view and slide miniatures. For editable PowerPoint post-it shapes, native PowerPoint diamond, hexagon, cloud, callout, circle and rounded rectangle are now exported instead of a rectangle and imported using equivalent type metadata. Shape fidelity for other widget kinds and advanced fill/effect blending still requires independent PowerPoint and browser checks.

**Floating menu:** the context menu remains portaled to document.body to escape the widget clipping context. Its location is now calculated from the selected widget's live screen rect and the viewport, placing it to a side or above/below rather than always under the click/over the widget. On constrained screens the lowest-overlap visible location is chosen; scrolling/resizing dismisses stale coordinates. Right click, touch hold, keyboard context key and background-menu routing remain supported.

**Local checks:** API Node 565/565; Web Node 143/143; RC94 Python native-shape and menu contracts 4/4; RC93 QR and UI style contracts 11/11; TS/TSX syntax parse diagnostics 0 and portable Python compile passed. No full tsc/Vite build, real browser/touch rendering, live PostgreSQL or fresh standard/extended CI execution is claimed. Those gates remain open and scoring is unchanged.

**Suggested cumulative commit:** `Refine global schemes and presenter navigation, add participant QR URLs, fix zero-width widget borders and shaped outlines, and float context menus`

---
# Quorivio 0.1.0-dev — RC93 — participant QR with readable canonical URL (1 November 2026)

**Externally certified release readiness remains 84.75%** (42 accepted and 17 partial of 59 gates). This package is cumulative from the last maintainer-confirmed commit, including RC89–RC92. No assistant commit, push, tag, deployment or publication. Strict release and image publishing remain disabled.

**Change:** A newly placed QR widget defaults to **Accesso partecipanti**. All existing QR widgets now display their title, a scan-ready participation QR, and the **full exact URL encoded in the QR** immediately underneath. One shared React view is used by the page editor, presenter projection, rehearsal preview and live participant rendering. Long links wrap safely in small/resized widgets. The URL is not inferred from a short code or guessed from the browser origin: the owner-only `/api/sessions/:id/qr?format=json` returns precisely the same canonical URL that its SVG/PNG encodes (using the validated same-host browser-origin override); the public `/api/join/:code/qr-url` is accessible only for active non-expired sessions and returns the same canonical link as `/api/join/:code/qr.svg`. No privileged presenter URL or session ID is embedded in the default participation QR. When a link fails to load the widget shows an unavailable message instead of an invalid code. URL changes on session code rotation invalidate the cached widget view. The old session QR downloads remain available.

**Evidence:** `node --experimental-strip-types --test apps/api/test/*.test.ts` PASS 565/565; `node --experimental-strip-types --test apps/web/test/*.test.ts` PASS 139/139; RC93 Python QR contracts PASS 6/6; TypeScript/TSX syntax diagnostics 0. Full TypeScript/Vite build, real authenticated PostgreSQL and real browser end-to-end rendering were not performed locally (npm dependencies unavailable); fresh GitHub standard and extended CI are still pending. No new RC scoring credit until those gates pass. PowerPoint export still handles the existing supported widget subset; QR native export fidelity is not claimed in this cycle.

**Suggested cumulative commit:** `Refine slide schemes and footer placement, synchronize presenter navigation, and display participant QR links with readable URLs`

---
# Quorivio 0.1.0-dev — RC92 — authenticated live presenter screen (1 November 2026)

**Externally certified completion remains 84.75%** (42 accepted / 17 partial, total 59 gates); no new claim of external RC certification. Cumulative after the maintainer's last declared commit, including RC89–RC91 pending changes. No commit, push, tag, GitHub workflow run or publication was performed by the assistant. Strict release and Docker Hub publishing remain disabled.

The dashboard's **Apri schermo presentatore** opens an authenticated live page at `/screen/<session id>`. If the session is already active with a published page, it displays that exact page in its persisted order, even after closing and reopening the screen; it does not reset `opened_at`. When a ready or active session has no published page, opening the authorized screen atomically selects and publishes its first page. This single-transaction server action starts ready sessions and cannot overwrite a page chosen by another presenter; draft, paused and closed sessions are not automatically activated. Empty presentations display an informative message.

Presenters advance with Left/Right/Up/Down/PageUp/PageDown or with small overlay arrows at the bottom left and right. On pointer devices the controls appear on hover/focus in each lower corner. On touch devices the controls are always visible (disabled when at a boundary). The controls are rendered only after an authenticated `GET /sessions/:id` confirms owner/co-presenter access; the participant view receives no navigation controls. Navigation uses the established authoritative `POST /sessions/:id/activities/:aid/open` endpoint and the WebSocket broadcast shared by audience and dashboards. A new optional `expected_current_activity_id` precondition prevents a stale screen from overwriting another presenter's subsequent page change. The normal dashboard open action still works without this new precondition.

The browser Fullscreen API enters and exits from a visible screen toolbar. Native Escape also exits fullscreen. The stage remains keyboard accessible; keyboard shortcuts avoid form fields, editing controls and media widgets. Page counters, previous/next disabled states, in-flight locks, and recoverable network errors are included. Read-only participant presentations and published page timers retain their existing backend restrictions and semantics.

**Local validations:** Web Node tests 139/139 green, 13 targeted Python RC90–RC92 contracts green, TypeScript/TSX syntax parse diagnostics 0. The full Python suite was attempted but timed out inside converter/browser integration tests; full TypeScript/Vite, authenticated PostgreSQL transaction race, native Firefox/WebKit/Chromium pointer and touch interactions, and fresh GitHub standard/extended CI have not been run in this environment because npm dependencies were unavailable offline and npm registry DNS failed. All remain pending for actual certification.

**Commit message (one line; cumulative):** `Refine global schemes and slide footers, simplify session actions, and add synchronized presenter slideshow navigation`

---
# Quorivio 0.1.0-dev — RC91 — safe global schemes and canvas-anchored numbering (31 October 2026)

**Externally certified completion stays 84.75%** (42 accepted / 17 partial of 59 gates). Changes are cumulative since RC88 maintainer baseline `4d0901d8805f99f696e85414038ff543d694272a`, including the pending RC89 and RC90 work; no assistant commit/push/tag or publication. Strict and image publishing remain disabled.

The dedicated slide-master screen continues to use the same drag/resize/rotate widget canvas as the page editor. It now exposes a Title/Footer property inspector, dynamic versus custom title, session versus custom footer text, page-number visibility, per-widget font size and text color, removal, dirty-state indication, confirmation before abandoning a draft from the sidebar, and a fresh authenticated read before saving. The pre-save comparison detects external changes but is not an atomic compare-and-swap; simultaneous writes can still race.

Page numbers are a stage-level overlay with a consistent 10px right/bottom inset in the editor, presenter, rehearsal, and public participant slide. The movable Footer owns centered text, not the number position; a reading-mode variant remains accessible in normal flow. Defaults are dark on a light background. Widget text styling takes precedence over legacy master defaults, including in native PowerPoint export. PPTX numbering inherits the Footer font/color/size and remains slide-anchored. Untouched legacy 94%/6% Footer geometry is normalized on export.

Local evidence: 565 backend Node, 136 frontend Node, 35 existing PPTX-targeted regression checks and 4 dedicated RC91 contracts pass; TSX source syntax parses. Real two-slide PPTX confirmed native text/font/color/number placement and local overrides. **Not certified:** complete TypeScript/Vite build, real React browser interactions, authenticated PostgreSQL, Firefox/WebKit visual fidelity, 500 participants, and fresh GitHub standard/extended CI. Legacy persistent data removal remains a separate audited migration, not silently performed.

---
# Quorivio 0.1.0-dev — RC88 — absolute loopback QR URL for capacity CI (31 October 2026)

**RC certified completion 84.75%** (42 accepted, 17 partial of 59 gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Extended GitHub run `41241863260` on commit `982817a7080edb29ca4667e2de6877585af09098` passed real Chromium browser and two-replica live-idle PostgreSQL/WebSocket acceptance, but failed the 500-participant capacity stage in `tools/ci_capacity_500.py`, exit code 2 without a report. Root cause: the authenticated API's `strip()` returns a root-relative `/join/<token>`, while the real `tools/load_500.py` CLI demands an absolute HTTP(S) join URL. RC88 converts the server-returned path to an absolute URL on the **already configured disposable loopback origin**, rejecting external origins, query/fragment, encoded separators, credentials and invalid routes. It preserves 500 independent participants, peak ≥475, privacy checks, genuine WebSockets, the 90-second latency SLO mode, and fail-closed behavior. The wrapper never prints raw child stderr or bearer tokens; early CI regressions exercise the CLI argument validation and safety policy. New full RC campaign needed for external acceptance. No assistant commit/push/tag/publication or gate advancement on local evidence.

---
# Quorivio 0.1.0-dev — RC87 — phase-safe idle WebSocket refresh (31 October 2026)

**RC certified completion 84.75%** (42 accepted, 17 partial of 59 gates; score weight 100). RC86 extended CI logs: Chromium editor and cross-replica WebSocket passed; quiet 70-second snapshot test failed on fixed 35/55-second cutoffs despite independent process-aligned 20-second timer. RC87 acceptance checks no >25s silence, at least 3 authoritative snapshots and refresh evidence in the last 40/20 seconds. Session identity/privacy remain fail-closed. Phase-offset receiver regressions added. GitHub extended run pending; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no commits/publishing by assistant.

---
# Quorivio 0.1.0-dev — RC86 — real Chromium palette acceptance (31 October 2026)

**RC completion: 84.75%**, 42 accepted and 17 partial gates; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. The uploaded `logs_111780102568(1).zip` shows browser acceptance passed the context-menu part and many other Chromium checks, then hit `assert await buttons.count()==17` in `tools/ci_browser_editor.py`. The real widget palette now has 19 kinds including Title and Footer. The fixed assertion is obsolete, not evidence of a missing app feature. No additional RC gate credit until a new extended GitHub run passes.

**RC86:** the native Chromium test checks required widget kind coverage without a brittle fixed total, unique tool kinds and SVG icons, descriptive accessible labels, no native title tooltips, plus the existing real add/autosave/reload sequence. Added early Python regression preflight before npm. Immutable historical manifests are kept; RC86 is the new grouped-SHA current manifest. No assistant commit/push/tag/publication.

---

# Quorivio 0.1.0-dev — RC85 — secondary pointer context ownership (31 October 2026)

**RC completion: 84.75%**, 42 accepted, 17 partial gates; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Maintainer baseline commit `2d081ae95594ab79a743822476dee77336f6ea9e` (RC84). The user confirmed standard CI green. Extended CI `https://github.com/desalvo/quorivio/actions/runs/41237085040/job/124643010292` failed the real native Chromium widget menu, with background menu open, after prior Chromium checks passed. No RC acceptance points have been granted for this unverified fix; new GitHub CI is pending.

**Fix:** prevent secondary-button pointerdown from changing widget selection or initiating a gesture before the browser delivers native contextmenu. Remember the pointerdown widget only for the same native gesture, bounded by <1.5 seconds and <8 pixels, to recover from pointer retargeting. Blank canvas context requests continue to use the page background menu. The Chromium test still requires a real pointer event and now captures native target diagnostics on failure. Added four Node tests and three Python contracts, with early CI preflight. Historical SHA manifests are immutable; RC84 becomes historical and RC85 is current. No assistant commit, push, tag, release, or publication.

---

# Quorivio 0.1.0-dev — RC84 — legacy widget context-menu contract update (31 October 2026)

**RC completion: 84.75%**, 42 accepted / 17 partial gates (59 total); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Maintainer Git baseline `112d3c2a99b44b743bfc56f5137cd9781323f9fd` (RC83). Standard quality job `https://github.com/desalvo/quorivio/actions/runs/41234368553/job/124636106637` ran 1,466 Python tests, failing one stale RC37 source-string check for `positionMenu(e.currentTarget,e.clientX,e.clientY)` following the actual RC83 React canvas-capture event-routing fix. RC84 keeps real native-pointer behavior, menu positioning, body portal, touch and keyboard checks and replaces the outdated literal assertion with assertions about the current handler. Both the historical contract and the new RC84 tests run before npm in CI. All previous manifests remain immutable; RC83 becomes historical and RC84 is current. **New GitHub CI is pending.** No fake acceptance credit, commit, push, tag or publish.

---

# Quorivio 0.1.0-dev — RC83 — native widget context capture remediation (31 October 2026)

**RC completion: 84.75%**, 42 accepted, 17 partial (59 total gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. User commit `7f73e4b2dbe7edb58fc34805e43e7d95bbabdbf1` (RC82); extended CI job `https://github.com/desalvo/quorivio/actions/runs/41232865276/job/124630494242` passed native Chromium preview/auth tests but failed in `ci_browser_editor.py` on a real widget right click: native pointer contextmenu opened the canvas background menu instead of the widget menu (`canvas_background_menu_open=True`). RC83 fixes the actual React editor event routing rather than introducing yet another blind Playwright offset. The parent canvas now resolves context actions in the capture phase; pointer intersection with an existing widget picks widget actions (using target ancestry and geometry fallback), while empty canvas keeps background actions. Native Playwright pointer/canvas checks remain fail-closed; new Node and Python contracts cover the behavior. GitHub Chromium integration still unverified after this patch. No gate promotion, assistant commit, push, tag, or publish.

---

# Quorivio 0.1.0-dev — RC82 — deterministic authenticated backup tamper verification (31 October 2026)

**RC completion: 84.75%** (42 accepted, 17 partial, 59 gates); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Latest maintainer commit `280b1bdbffa9073460455335c01ac55dfe468491` (RC81). Standard CI run `41229380989`, quality job `124620158038`, completed Node/build/integrations but failed one Python test among 1,461: `test_tampered_archive_does_not_publish`. The test overwrote the final two random GCM tag bytes with `ZZ`: on rare occasions the original random tag already ends in those bytes, producing an **unchanged, valid** ciphertext. RC82 replaces both non-deterministic suffix overwrites with a guaranteed single-bit XOR corruption and adds independent authenticated-header, ciphertext and authentication-tag forgery rejection tests plus cleanup assertions. Production AES-GCM/mirror code is unchanged; authentication verification remains fail-closed. The direct backup suite is run early in CI. No promotion of RC completion or strict release claim; fresh GitHub CI is required. No assistant commit or publication.

---

# Quorivio 0.1.0-dev — RC81 — stable widget context-click Chromium (31 October 2026)

**RC completion: 84.75%** (42 accepted/17 partial; 59 gates). Git baseline `d4ed14ee61a673ce6d1ea7767c790e74de79089b` (RC80 user commit). Extended run 41220871348, job 124594956256 reached built Chromium UI; failed again expecting `Azioni widget text` after a raw absolute `page.mouse.click`. RC81 makes the click locator-relative with a native Playwright stability and hit-target check; the test remains fail-closed and forbids synthetic/keyboard fallback. The source and CI early preflight tests confirm this. **Real Chromium E2E remains unverified pending new CI**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit or publishing by assistant.

---

# Quorivio 0.1.0-dev — RC80 — Chromium widget context-menu pointer/hit-test stabilization (31 October 2026)

Failed extended workflow 41218084773, quality job 124586715148, reached real Chromium editor UI and failed when the test expected `Azioni widget text` but found `Menu contestuale sfondo canvas`. The browser test now closes stale background menus, hit-tests a visible interior widget pixel with `document.elementFromPoint`, and sends a genuine right-mouse event; no synthetic contextmenu or keyboard substitution. The React widget handler explicitly stops event propagation and clears any pending background long press. New early regression preflight plus archive-closure checks. **RC completion remains 84.75%** (42 accepted, 17 partial / 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. The full new native Chromium acceptance must run on GitHub before certification.

---

# Quorivio 0.1.0-dev — RC79 — recovered historical manifest and fail-closed cumulative ZIP closure (31 October 2026)

**RC79 CI root cause (run 41215310977, job 124578491540):** the RC78 ZIP and commit omitted `docs/validation/RC_CYCLE77_PACKAGE_INVENTORY_20261031.json`, although the CI workflow still references `verify_rc_cycle77_inventory.py`. Recovered the original, byte-for-byte RC77 receipt (unchanged SHA-256), included it in the current source inventory and in the ZIP. This was a packaging error, not a Chromium functional failure.

**Permanent packaging guard:** `tools/rc_inventory_closure.py` checks all verifier/manifest dependencies in both the source manifest and the actual ZIP. `tools/package_rc_cumulative.py` now includes every historical manifest and requires exact ZIP/source SHA-256 matching. RC79 runs the new closure regressions before npm. Any missing old receipt fails the archive build instead of the GitHub CI. **Operator:** extract the entire cumulative RC79 package, stage all changed and new files with `git add -A` and run `python3 tools/ci_inventory_reference_guard.py` plus `python3 tools/verify_rc_cycle79_inventory.py` before committing. A missing receipt in the Git index is deliberately rejected.

**CI status:** Latest run 41215310977 failed at the missing RC77 receipt preflight before functional tests. The previous RC78 browser fix has NOT yet passed new extended CI. **Certified gate score remains 84.75%** (42 accepted, 17 partial / 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit/push/tag/publication.

---

# Quorivio 0.1.0-dev — RC78 — Chromium rehearsal accessible-name CI fix (31 October 2026)

**Git baseline:** `9c947b6415d1ab5c1509c3f01cbe0b5d872041df`; the maintainer reports the standard CI passed. Extended run `41212067005` proceeded through its earlier Chromium checks, but job `124568946911` timed out in `tools/ci_rehearsal_singleton_offline_chromium.py`: a stale Playwright locator expected `▣ Anteprime affiancate`, whereas the live dashboard renders a graphical icon with accessible text **Anteprime affiancate**. Aggregate job `124569421798` failed as a consequence, not an independent defect.

**RC78:** use the actual accessible name and assert a unique visible launch button before clicking. Keep real React portal isolation, focus restoration and Firefox/WebKit coverage unchanged. Add early CI regression contracts for the selector and live dashboard markup; Chromium and native Firefox/WebKit are **pending** new GitHub CI. **Certified score unchanged at 84.75%** (42 accepted, 17 partial of 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No assistant commit, push, tag or publication.

---

# Quorivio 0.1.0-dev — RC77 — One-click RC dispatch fix (31 October 2026)

**Last maintainer commit:** `e4f24a9fb8a36ef0b96ddb20b755a5a2f9335343` (RC76), with green standard CI `41209516202`. RC extended runs `41210085593` and `41210395340` stopped at the campaign admission guard because runner env showed `RC_CAMPAIGN_PUBLISH=true`, although user reports ticking only `rc_acceptance_suite`. The summary failure was a consequence (1/11 required jobs passed; others skipped). The public run API did not expose the actual dispatch input set, so the source of the surprising value is not proven.

**RC77 fix:** the RC admission step receives effective `false/false` values independent of other checkboxes; both publication and strict jobs explicitly exclude `rc_acceptance_suite`. The image-tag shell resolver independently refuses publication with the campaign flag. Early tests enforce all three layers. Publishing remains possible only through a separate deliberate manual non-campaign dispatch, subject to the original checks. **RC remains 84.75%** (42 accepted, 17 partial / 59 gates); strict certification remains blocked. Re-run a new extended campaign after committing this package; no commit/push/tag/publish by assistant.


**RC77 safety policy:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`; manual non-campaign publication is a separate explicitly approved operation.

---

# Quorivio 0.1.0-dev — RC76 — Python CI legacy editor contract reconciliation (31 October 2026)

**Last maintainer commit:** `39564e862a2ed431544cea22e0c0b39bd6794b34` (includes RC75). Standard CI `41208293676`, job `124557792918`, passed the frontend/backend compilation and Node tests, then ran 1439 Python tests with **five failures** from stale literal-code assertions.

**RC76 changes:** preserve actual behavior assertions for the typed persisted widget fields, merged Settings and Live monitoring, submit-time timer deadline, extended Title/Footer widget enumeration, and linked-result simulated free-text statistics. All five suites now run as an early CI preflight before npm installation. No production behavior changes, test omissions, security bypasses or historical manifest rewrites.

**RC readiness:** **84.75%** (59 gates, 42 accepted and 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full new GitHub CI (including Gitleaks) is pending the next maintainer commit. The assistant has not committed, pushed, tagged or published.

---
# Quorivio 0.1.0-dev — RC75 — TypeScript build hotfix (31 October 2026)

**Last user-confirmed commit:** `77486c8f9b902d5e89f0f3f823d3cf496f00d5c3` (includes RC74). Standard CI `41207039782`, job `124554135225`, failed at **Compile frontend and backend** with four frontend TypeScript diagnostics before PostgreSQL integration and extended acceptance. No assistant commit, push, tag or publication.

**RC75 changes:** the editable widget's type now includes persisted `reactionIconSize`; the optional `pageNumber` is narrowed to number before comparison; statistical sources and subquestions explicitly model `answerMode`, avoiding an untyped `any[]` intersection. Existing footer bottom-right alignment, presentation appearance and free-text rehearsal behavior are preserved.

**Local evidence:** 560 API tests and 123 frontend tests passed, alongside strict TypeScript checks on the two independent affected modules and targeted RC75/footer tests. Full `npm run build` remains unverified locally because the npm registry is unreachable and dependencies could not be installed; the full Python suite timed out. Re-run GitHub CI after the user's commit to establish overall acceptance.

**RC readiness:** **84.75%** (59 gates, 42 accepted, 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No new scoring credit for an as-yet-unvalidated CI hotfix. External physical and independent approvals remain open.

---
# Quorivio 0.1.0-dev — RC74 — Footer page number at bottom-right canvas corner (31 October 2026)

**Last user-confirmed Git baseline:** `487c960f09b3c9adb996d489f44b52d059da12b2` (RC65); RC66–RC74 cumulative and not yet confirmed committed. Assistant has not committed, pushed, tagged or published anything.

**Change:** default Footer is x=0%, y=94%, width=100%, height=6% of the 16:9 canvas. The session title stays centered, while page number is positioned `right:0; bottom:0` at the **bottom-right canvas corner**, rather than vertically centered in the footer strip. Page numbers continue to reflect the current page ordering. The participant view now renders the same footer within the page canvas, not in a separate block after it. Editor, rehearsal and projection reuse the anchored footer-number rule.

**PPTX:** editable right-aligned page-number textbox reaches the slide's absolute right/bottom edges, uses bottom vertical alignment and zero text insets. Existing toggles and text customization are unaffected.

**Validation:** RC74 Python regressions check CSS geometry, participant stage placement and actual exported PowerPoint dimensions; RC73 contracts remain. Pending new GitHub CI. **Certified RC score unchanged 84.75%** (42 accepted, 17 partial of 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---
# Quorivio 0.1.0-dev — RC73 — Slide master Title/Footer and page numbering (31 October 2026)

**Last user-confirmed commit:** `487c960f09b3c9adb996d489f44b52d059da12b2` (RC65). **No commits made by assistant**; cumulative package contains RC66–RC73.

**Certified RC status: 84.75%** (59 gates: 42 accepted, 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC73 has no new credit pending the next CI.

Every new slide/page, including new poll/quiz pages, gets a transparent centered `title` widget from the backend with the current page title. The owner can unlink the individual widget and specify custom text. The session-level **Title slide master** in the page settings provides a live preview and global font family, font size, text color and boldness. A title can opt out to use per-widget typography.

An insertable/draggable `footer` widget defaults to full canvas width, at the bottom with one text line. It displays the session name centered and the page number at the right; either can be disabled and the center replaced with custom text. Page numbering follows current order and also appears under each sidebar thumbnail. Both types are server-validated and rendered in the editor, presenter projection, rehearsal, and audience view. PowerPoint export emits editable Title and Footer text, including slide-master typography and computed page numbers.

**Local checks:** 560 Node API tests and 121 Node frontend tests passed, plus 41 targeted Python regression tests and 2 RC73 PPTX tests. The complete Python run did not finish within the local limit. Full TypeScript/npm build is unavailable locally due to missing dependencies. RC73 has not yet passed a new GitHub CI.

**Previous green CI:** standard `41191213305` and extended `41191751069` on `487c960f09b3c9adb996d489f44b52d059da12b2`. Remaining external verification: physical RWX, real devices, independent GDPR/AGID/security approvals. No automatic publication.

---
# Quorivio RC72 — Live access, dashboard, and widget visuals (31 October 2026)

**RC readiness unchanged at 84.75%** (42 accepted and 17 partial of 59 weighted gates, total 100). No new standard or extended GitHub CI has validated RC72 yet; strict RC remains blocked and publishing disabled. Last user-confirmed Git commit `487c960f09b3c9adb996d489f44b52d059da12b2`; RC66–RC72 remain a cumulative, not-yet-confirmed-committed package; the assistant does not commit/push/tag.

Active-session transition or publishing a page now extends audience-link expiry for at least 24 hours; the displayed participant URL follows the actual browser origin. Authenticated QR GET uses a checked same-origin browser Referer/Host/Sec-Fetch-Site when available, with configured canonical origin fallback. Live WebSocket accepts the application's exact same-host browser Origin only (with existing authorization/revocation) rather than requiring an outdated server setting. Authenticated HTTP polling refreshes dashboard snapshots every 12s during WebSocket outage and labels the fallback honestly.

Dashboard Settings contains monitoring; there is no third Monitoring tab. The one-column layout has no empty grid cells. Timer restart explicitly chooses whether to preserve existing responses/attachments or erase them transactionally; the option is required. Widgets are transparent and square by default, with rounded forms explicit and presentation effects consistently applied across editor, rehearsal, and live surfaces. Connected-participant palette icon uses a gauge. Motion-reduction preferences remain honored.

**Local evidence:** 558 Node API tests and 118 web tests green, TypeScript transpile syntax clean, nine targeted Python RC71 tests green, SHA-256 archive/source validation. Full Python suite timed out locally; full bundle build and live PostgreSQL/browser tests remain CI-pending. No automatic CI gate promotion.

---
# Quorivio 0.1.0-dev — RC71 — Session lifecycle and widget editor improvements (31 October 2026)

**Readiness unchanged: 84.75% (42 accepted, 17 partial / 59 gates, weight 100).** These new RC71 features require a new successful standard CI, extended browser/device validation and acceptance before progress can be accredited. Strict RC BLOCKED; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Last user-confirmed commit `487c960f09b3c9adb996d489f44b52d059da12b2`; RC66–RC71 changes are cumulative and **not yet confirmed committed**. Assistant must not commit/push/tag.

**RC71 implemented:** cloud frequency counts use square brackets; editor formatting palette enlarged and color-coded with icons and descriptive titles; presenter profile widget optional free text; configurable reaction icons 16–96px in the property drawer and participant/presenter/rehearsal views. The background context file picker survives closing/unmounting its menu, routes upload through the session's authenticated presenter-background endpoint and refreshes library plus canvas selection. Live session dashboard shows audience join QR/direct URL and a separately authenticated presenter-screen QR/direct URL (no credentials embedded). When active/paused, live links replace preview buttons; inactive sessions retain colored, described rehearsal controls.

**Timer:** the first publication of a page sets `opened_at` once; revisiting preserves the original countdown. A confirmed presenter-only timer restart atomically deletes prior page responses, ratings, reactions and topic/Q&A results; participant-owned file submissions are queued for durable physical deletion before the new clock is set. Reopening a page without restart does not grant extra time. On the authenticated presenter screen an authorized user sees a timer restart button on the timer widget; the dashboard also offers one.

**Revert to not started:** owner-only, confirmation-required `POST /api/sessions/:id/reset-to-ready` atomically erases participants, answers, votes, statistics, live connections and participant-owned session files (with durable erasure outbox), sets all page statuses to pending, clears clock starts, rotates audience join credentials and changes the session status to ready. Existing pages, widget styles, background assets owned by presenters, appointment metadata, collaborators and presentation settings remain. Old join URLs cease working. Responses cannot be recovered through ordinary reports after reset.

**Validation:** 554 Node API tests and 115 frontend tests passed locally; additional source/contract regressions passed. TypeScript syntax checks passed using the global TypeScript parser, but the full bundled build requires npm dependencies and CI. A disposable PostgreSQL/HTTP test was added to the standard workflow but has NOT run in GitHub yet. The full Python test suite timed out locally (no successful summary), so full acceptance remains pending. No RC score increase is claimed.

---
# Quorivio 0.1.0-dev — RC70 — Editor and page countdown corrections (31 October 2026)

**Previously verified readiness: 84.75%**, 42 accepted and 17 partial gates (59 total). RC70 changes are implemented with local regression tests, but **not yet certified by fresh full CI or distributed browser validation**. Readiness remains at 84.75%; strict RC BLOCKED. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Last declared maintainer baseline 487c960f09b3c9adb996d489f44b52d059da12b2. RC66–70 have not been declared committed.

**RC70 changes:** timer widget maximum countdown configurable in the property drawer (1–3600 seconds, 60 default); one page-wide deadline disables all rehearsal and actual audience interaction controls. A PostgreSQL-clock server guard checks every audience page mutation, including replies, reactions, ratings, topics and files. Browser and server safeguards both fail closed at deadline. Presenter-only participant count shows fixtures in rehearsal and never leaks in audience view. Submitted free-text rehearsal answers appear in presenter results alongside sample data. Widget-wide font changes proportionally rescale explicitly formatted character ranges without destroying local font families/colors/styles. Selected widget geometry controls escape shape clipping. Private profile preview shows presenter email (unless disabled), while public email remains opt-in. Preview mode updates are synchronized.

**Pending proof:** compile full TypeScript, standard CI, native Chromium/Firefox/WebKit integration and PostgreSQL runtime boundary acceptance, then operator/device review. Do not promote gates or publish from this uncommitted package.

---
# Quorivio 0.1.0-dev — RC69 — Thumbnail export and reorder recovery (31 October 2026)

**Verified progress: 84.75%** (42 accepted, 17 partial of 59; +0.50 over RC68, total weight 100). Committed baseline `487c960f09b3c9adb996d489f44b52d059da12b2`, standard CI `41191213305`, full campaign `41191751069` green on previous package. New code needs next GitHub CI. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit by assistant.

**Accepted A2-PAGE-JSON:** real compiled Chromium presenter thumbnail JSON download verified in green quality job `124509777927`, disjoint from A2-ORDER and A3-AUTO; see `docs/RC69_PAGE_ORDER_RECOVERY_20261031.en.md`. **Pending:** actual browser drag/drop and recovered page-order HTTP writes on Chromium/Firefox/WebKit, full TypeScript build on GitHub, external sign-off and physical storage/device tests.

---
# Quorivio 0.1.0-dev — RC68 — Verified private presenter background ownership (31 ottobre 2026)

**Maintainer-committed baseline:** `487c960f09b3c9adb996d489f44b52d059da12b2`. Standard CI `41191213305` and extended RC campaign `41191751069` succeeded on the same code; publication skipped. User has not declared a new commit for RC66–RC68. No assistant commit, push or tag.

**Evidence-scoped reconciliation:** production-quality job `124509777927` ran `tools/ci_background_library_postgres.py` using authenticated HTTP and disposable PostgreSQL 18. It proved presenter PNG upload, reuse among owned sessions, non-collaborator denial, offered access to a collaborator, independent ownership on copy and original access revocation. Gate `C4-PRIVATE-BACKGROUNDS` is distinct from already-accepted `C4-PROFILE` profile photos and `C4-AV-INSTREAM` raw ClamAV scanning. Parent C4 weight shrinks 2 to 1 while new accepted gate is weight 1, adding 0.50 percentage points.

**Verified RC progress: 84.25%** (41 accepted, 17 partial of 58 gates; +0.50 over RC67). Total weight 100. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. **No claim of real multi-node CSI/NFS RWX storage, managed HTTP-upload ClamAV, assistive-device testing, independent GDPR/AGID/security approval.** New package still needs the next GitHub CI.

---
# Quorivio 0.1.0-dev — RC67 — Verified client rehearsal acceptance (31 October 2026)

**Maintainer baseline (already committed):** `487c960f09b3c9adb996d489f44b52d059da12b2`. Both standard CI `41191213305` and full non-publishing opt-in campaign `41191751069` passed on that SHA, with 11/11 mandatory jobs successful. No new commit by the assistant.

**Evidence reconciliation:** the already-green quality job `124509777927` proved actual Chromium 1440/390 offline interactive rehearsal: draft/submit, one-shot reactions, stable presenter statistics, exact timed deadline and disabled late submissions. The native Firefox/WebKit job `124511576966` proved built React desktop/mobile dual preview visibility and accessible modal restoration. This is the narrowly accepted `B2-CLIENT-REHEARSAL` gate; `B2-DB` remains unchanged for database concurrency, and A1/A4 still cover modal focus. B2 residual retains long-running multi-replica/user/physical-device acceptance.

**RC readiness: 83.75%** (40 accepted, 17 partial, 57 total); +1.00 percentage point compared with RC66. Gate weights sum to 100; partial B2 decreases from 4 to 2 and accepted client subgate adds weight 2. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. **Strict RC NOT READY**: real provider federation, public TLS, physical multi-machine RWX, independent assistive-technology accessibility and GDPR/AGID/security sign-offs remain outstanding. CI for this NEW inventory and documentation must be rerun after the maintainer commits.

---
# Quorivio 0.1.0-dev — RC66 — GitHub-verified SSO reconciliation (31 October 2026)

**Latest maintainer commit:** `487c960f09b3c9adb996d489f44b52d059da12b2`. Standard CI `41191213305` and full opt-in campaign `41191751069` PASS (11/11 required checks on the same source); no image publishing. Scoped PostgreSQL SSO link/revocation and account-scoped identity-management HTTP acceptance were both verified in job `124509777927`; this is distinct from the previously accepted protocol-only `C3-AUTO` gate. Split partial C3 weight 4→2 and accepted new `C3-PG-IDENTITY` weight 2; total gate weight remains 100.

**New verified progress: 82.75%** (39 accepted, 17 partial / 56 gates; +1.00 point from 81.75%). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC strict is NOT ready: real Google/GitHub/Facebook consent and redirects, public TLS, physical RWX multi-machine storage, human accessibility and independent security/GDPR/AGID sign-offs remain open. All original dated receipts are immutable. No assistant commit, tag or push. Next package uses this commit as base.

---
# Quorivio 0.1.0-dev — RC65 — Historical CI documentation regression (31 October 2026)

**Latest maintainer commit:** `0786ef2f4b064080dd49b42f41d2f04b3d5f4c8a` (includes RC64). Standard CI run `41189697040` (job `124503743950`) passed 546 API and 99 web Node tests, build, PostgreSQL integrations, Kubernetes, and integrity checks. The Python suite failed 2 of 1399 tests: historic RC57/58 tests required RC58 markers to appear within the first 1700/2000 characters of mutable status documents, which grow by prepending current-cycle sections.

**RC65 fix:** historical regression tests now validate complete documents and the dedicated RC58 evidence receipt, without fixed document prefixes. RC35's similar 4000-character cap has been removed proactively; RC63's latest-inventory test no longer hardcodes cycle 64. RC64 checksums are historical and immutable, RC65 is the current checksum inventory. No security gates or tests disabled; prior manifests remain frozen. The new package needs a new maintainer commit and green CI for acceptance.

**Certified RC:** 81.75% (55 gates: 38 accepted and 17 partial). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. External provider verification, physical RWX, cross-device accessibility and independently signed privacy/security review remain pending. No assistant commit/push/tag.

---
# Quorivio 0.1.0-dev — RC64 — Gitleaks test-fixture false-positive fix (31 October 2026)

**Confirmed maintainer commit:** `118480606d97e3e32ddf92991889c7a577ebfc02` (includes RC63). Standard CI run `41188841418`, job `124501245873`, passed the 546 API / 99 web Node suites, full build, real PostgreSQL HTTP/SSO/background acceptance, multi-replica workflows, Kubernetes and Python tests, and all 50 historical/current SHA-256 checks. Final `gitleaks/gitleaks-action@v2` blocked the run on a test-only static token in `tools/tests/test_rc_cycle62_ci_rate_isolation.py` (generic-api-key). The token was a fixture, not a leaked live credential.

**RC64 resolution:** replace the literal token with a deterministic SHA-256 test fixture assembled at execution time; the real CI load token remains random and restricted to non-production loopback calls. Add early regression checks for this pattern, keep Gitleaks at full strength (no exclusions, no suppressions, no disable), preserve the historical RC63 SHA-256 inventory, and create RC64 as the new source inventory. New CI run required after user commit. **Do not treat a re-run of the old commit as repaired; the new source must be committed.**

**RC readiness:** still **81.75%** formally verified (55 gates: 38 accepted, 17 partial), strict RC blocked. Historical passing standard `41152434205` / extended `41152939003` and `41123318359` do not certify RC64. Opt-in RC acceptance needs CI standard green first; publish_image=false, publish_latest=false, rc_strict=false. External provider tests, physical RWX, independently signed GDPR/AGID/security and cross-device accessibility remain open. No assistant commit/push/tag.

---
# Quorivio 0.1.0-dev — RC63 — Historical CI manifest recovery (31 October 2026)

**RC certified:** 81.75% (38 accepted, 17 partial of 55); strict RC BLOCKED.
**RC63 controls:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no new gate credit until GitHub acceptance.


**Earlier accepted evidence (historical, not RC63):** standard CI `41152434205`, extended CI `41152939003` on commit `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`, plus prior extended run `41123318359`. These runs **do not** certify RC63.

**Last maintainer-confirmed commit:** `8e7d2df0f3badb39136f9901cd91acf2897ca453` (includes RC62). Standard GitHub CI run `41187779633`, job `124498103225`, passed the previous HTTP 429 issue, Node unit tests, full build, real PostgreSQL integrations, and npm vulnerability check. It failed in `tools/ci_inventory_reference_guard.py` because the cycle 59 source checksum receipt was absent from the committed tree. This prevented the Python/Kubernetes test step from running.

**Root cause:** the cumulative RC61 archive accidentally dropped original cycle 59 and 60 inventory receipts while retaining the workflow references and historical verifiers. RC62 did not restore them.

**Resolution:** recover the original RC59 and RC60 JSON inventory receipts byte-for-byte from their original cumulative archives, pin SHA-256 in the CI reference guard, add automatic presence/absence regression tests, and add a current RC63 inventory verification in the standard workflow. No historical manifest is rewritten.

**Limits:** Local source/ZIP verification does not substitute for the next post-commit GitHub CI. Strict RC remains blocked; certified RC score stays at 81.75% (38 accepted / 17 partial of 55). No assistant commits, pushes, tags, or publishing.

---

# Quorivio 0.1.0-dev — Development status — RC62 (31 October 2026)

**Maintainer commit baseline:** `5a088fc300037b5a6a98a533de36ac6700b3b765` (RC61 already committed). Standard GitHub CI [41186895267](https://github.com/desalvo/quorivio/actions/runs/41186895267) failed in the background library integration due to PostgreSQL API shared-IP `429` (100 requests/minute), *after* all 546 backend/99 frontend Node tests, compilation and earlier PostgreSQL fixtures passed. **RC62 remains uncommitted.** Two loopback-only Python HTTP acceptance suites now use the existing nonproduction ephemeral load token; no production limiter changes. New regression contracts and immutable RC61 inventory are retained. See `docs/RC62_CI_THROTTLE_ISOLATION.en.md`. **Verified RC remains 81.75% (38 accepted / 17 partial of 55); no new score credit** until the next green CI and real gate evidence. `rc_strict=false`, `publish_image=false`; no assistant commit/push/tag.

---

# Quorivio 0.1.0-dev — Development status — RC61 (31 October 2026)

**Cycles 58–61 are cumulative and uncommitted.** Private SSO identity listing and password-confirmed self-service unlink implemented with cross-replica rate limiting and post-lock revocation recheck. Local tests **546/546 API and 99/99 web** pass; new real PostgreSQL HTTP CI fixture is pending execution, full npm build blocked by incomplete local dependencies. `rc_strict=false`, `publish_image=false`. **Official RC score 81.75%, 38 accepted + 17 partial / 55; no unsupported score increase.** See `docs/RC61_FEDERATED_IDENTITY_MANAGEMENT.en.md`. Version unchanged; no commits/releases.

---

# Quorivio 0.1.0-dev — cycle RC60: federated identity link revocation (31 October 2026)

**Last confirmed maintainer commit:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`. Green baseline standard `41152434205`, extended `41152939003`, **not** validating new cycles 58–60. **Verified RC 81.75% (55 gates: 38 accepted, 17 partial), strict RC BLOCKED**. No local-only recrediting.

OIDC + GitHub/Facebook account linking now checks a signed cookie's original issuance against revocation both at start and in the one-shot PostgreSQL callback, handles old flow states safely, and rejects duplicate identities. Additive schema migration, Node regressions and a guarded disposable PostgreSQL CI test. **Local 541 API and 99 web Node tests pass**; new database integration, full npm production build, and real providers remain unverified. `publish_image=false`, `rc_strict=false`, `publish_latest=false`. No assistant commit/push/tag. See `docs/RC60_FEDERATED_LINK_REVOCATION.en.md`.

---

# Quorivio 0.1.0-dev — accelerated RC59 closure sprint (31 October 2026)

**Last maintainer-confirmed commit:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; standard CI `41152434205`, extended CI `41152939003` PASS. **Certified 81.75% (55 gates, 38 accepted, 17 partial), RC strict blocked.** Cycles **58–59 uncommitted** and included cumulatively. This sprint implements a one-click full isolated GitHub RC campaign covering 13 optional areas plus a fail-closed 11-job final verdict; `publish_image=false`, `rc_strict=false` mandatory. Identity-provider OIDC/OAuth JSON reads are byte-bounded while streaming; docs now correctly describe PostgreSQL single-use cross-replica state. No new gate promotion without CI proof, true CSI RWX or external sign-off. See `docs/RC59_ACCELERATED_CLOSURE.en.md`. No assistant commit/push/tag/publication.

---

# Quorivio 0.1.0-dev — RC cycle 58: verified evidence and bounded live refresh (31 October 2026)

**Last maintainer commit:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0` (cycles 49–57). Standard CI `41152434205` and extended CI `41152939003` green. **Verified RC 81.75%** (55 gates: 38 accepted, 17 partial; +0.50 points). The bounded real PostgreSQL idle and 500-client sustained global p95 acceptance proofs in job `124393360139` promote B1-IDLE-TWO-REPLICA and B4-500-GLOBAL-SLO only; their parent gates remain partial. The new cycle 58 local code limits cross-session PostgreSQL refresh concurrency to 8 and requires new CI. Real KIND HTTPS was disabled in that run, while independent-machine RWX, physical-device testing and external sign-offs remain open. `publish_image=false`, `rc_strict=false`. No assistant commits, pushes or tags. See `docs/RC58_VERIFIED_IDLE_SLO_AND_REFRESH.en.md`.

---

# Quorivio 0.1.0-dev — RC cycle 57: shared WebSocket snapshot fanout (31 October 2026)

**Last committed baseline:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cycles 49–57 cumulative and uncommitted**. Standard `41120048115` and extended `41123318359` are green for the previous baseline only. **Certified RC: 81.25% (53 gates: 36 accepted, 17 partial)**. This cycle adds no unverified gate credit.

**Functional change:** a 501-client snapshot (500 audience + one presenter) now uses two shared JSON serializations instead of one per socket, with server-side view isolation, per-socket slow-consumer and transport-failure handling, and initial delivery through the ordered per-session queue rather than an independent database read/send. See `docs/RC57_LIVE_FANOUT.en.md`. Local unit/contract checks cover these properties; independent GitHub CI and sustained multi-replica load remain pending. `publish_image=false`, `rc_strict=false`. No assistant commit/push/tag/publication.

---

# Quorivio 0.1.0-dev — RC cycle 56: authoritative quiet-session snapshots (30 October 2026)

**Last committed baseline:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cycles 49–56 remain uncommitted and cumulative**. Last successful GitHub runs are standard `41120048115` and extended `41123318359`, which do NOT verify cycles 49–56. **Certified RC is 81.25% (53 gates: 36 accepted / 17 partial)**; new local credit: **0**. `publish_image=false`, `rc_strict=false`.

**Critical functional defect discovered:** cycle-55 browser watchdog expected periodic server snapshots, but the backend heartbeat only updated PostgreSQL presence. During a quiet session, no snapshot was sent after the opening event; after 65 seconds the client would reconnect needlessly, potentially creating a 500-client reconnection storm.

**Cycle 56 fix:** authoritative snapshots every 20 seconds for each *active session*, using the existing coalesced `broadcastLocal()` queue. This is one queued read/fanout **per session**, not per participant or per replica. No extra PostgreSQL cross-replica notification. Snapshot failure never creates a fake keepalive: the browser still times out and recovers. No new client protocol or stored data fields. Tests include 10-minute idle simulation without reconnects, 500 subscribers sharing one read, missing database snapshots, cross-session frames, overlap and retry.

**Added opt-in real acceptance:** `live_idle_test=true` runs a disposable PostgreSQL two-replica 70s quiet presenter/participant snapshot test after maintainer commit; see `docs/RC56_IDLE_SNAPSHOT_ACCEPTANCE.en.md`.

**Limits:** deterministic local tests do not certify real load, failover, public TLS, 500-client SLO, RWX CSI/NFS or external compliance review. After maintainer commit, run standard and extended GitHub acceptance including HTTPS and capacity SLO opt-ins; do not increase certified percentage before their results.

---

# Quorivio 0.1.0-dev — RC cycle 55: WebSocket snapshot freshness and stale data visibility (30 October 2026)

**Last successful GitHub CI:** standard `41120048115` and extended `41123318359` (baseline `64aa3437`); do not certify uncommitted changes.

**Required next CI options:** `rc_strict=false`, `publish_image=false` until independent gates close.

**Last confirmed commit:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cycles 49–55 remain uncommitted and cumulative**. **Certified RC unchanged at 81.25% (53 gates, 36 accepted / 17 partial)**; no score promotion from local changes.

**Functional change:** a 65-second snapshot-freshness watchdog for browser live WebSockets, vs server snapshots approximately every 20 seconds. Only valid matching-session snapshots renew freshness. A stale or errored socket is retired/fenced, stale events cannot replace fresh session state, reconnect uses existing bounded jittered backoff, and timers are cleaned on offline/dispose/terminal close.

**UI:** accessible connection-loss/access-revocation warnings on presenter statistics and the projection screen to mark retained data as potentially stale, without hiding it. No database protocol or stored response change.

**Evidence/limits:** 505 backend / 99 frontend Node tests PASS; 1,347 Python tests PASS in eight groups (one skipped); focused TypeScript compile PASS; deterministic new frontend Node tests, Python integration contracts, manifests. Full CI, actual multi-replica impairment, realistic 500-client latency/recovery and independent hardware/device acceptance remain required. HTTPS and SLO opt-in acceptance from earlier cycles still requires GitHub on the uncommitted cumulative.

---

# Quorivio 0.1.0-dev — RC cycle 54: live WebSocket recovery and stale-connection fencing (30 October 2026)

**Last green GitHub CI (committed baseline):** standard `41120048115`, extended `41123318359`, both on `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`. The cycle 54 implementation remains uncommitted.

**Maintainer-confirmed commit baseline:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (cycle 48). **Uncommitted cumulative changes:** cycles 49–54. **RC score remains 81.25%** (53 weighted gates, 36 accepted, 17 partial). This cycle provides *local functional improvement only*; browser/production evidence must be collected in GitHub before crediting a bounded B1 recovery subgate.

**Functional implementation:** `apps/web/src/live-connection.ts` replaces the inline WebSocket retry effect with a single-owner transport shared by presenter and participant views. It fences retired socket events so late error/close/snapshot callbacks cannot alter a newer connection; on network offline it cancels pending timers and closes the retired socket, while online reconnects exactly once. It refuses reconnect after policy/authz closes `4003` or `1008`, shows a clear live-access-denied message, and bounds a stuck connection handshake to 15 seconds. Retry backoff is exponential with 20% per-client jitter and 30-second maximum to limit recovery storms. User-selected session IDs are checked before applying snapshots. Callback refs prevent stale React callback captures across rerenders. Dispose cancels timers and closes the socket without reactivating it. The backend live socket auth, WebSocket routes and PostgreSQL data are unchanged.

**Evidence:** 9 deterministic WebSocket lifecycle tests (including the actual event-order race) and strict standalone TypeScript DOM contract; full Node backend and web unit suites, Python contract/inventory checks required. No actual GitHub/real-browser end-to-end for this uncommitted code yet. Server network fault injection, production long-running reconnection SLO and human acceptance remain open. `rc_strict=false`, `publish_image=false`.

**Next checks after maintainer commit:** standard and extended CI on cycles 49–54, including `kubernetes_tls_test=true`, `capacity_slo_test=true`, `cross_browser_test=true`, `publish_image=false` and `rc_strict=false`; validate real browser rejoin under network loss before moving B1. The assistant made no commit, push, tag, or release.

---

# Quorivio 0.1.0-dev — RC 53 — production Content Security Policy and browser permissions (30 October 2026)

**Baseline:** cycle 52 cumulative, no maintainer commit since `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`. This package includes cycles 49–53. **Certified RC remains 81.25%**: security approval requires real GitHub runtime acceptance and independent review.

## Product changes

`apps/api/src/security-headers.ts` defines an enforcing production CSP (only when `NODE_ENV=production`), disallowing inline/eval scripts and executable objects, binding WebSocket endpoints to the configured browser-facing origin, and retaining same-origin frames required for presenter/rehearsal previews. Image/media schemes preserve local uploads, QR/data images, optional HTTPS background media, PDFs and blob resources. Widget-specific React inline CSS remains explicitly allowed; no relaxation is made to script execution. `Permissions-Policy` disables camera, microphone, location, payment, USB and browsing-topics but leaves presenter fullscreen unaffected. The Vite development server does not use this production policy.

## Verification

Five Node tests enforce policy boundaries and URL validation; four Python contracts cover API integration, unsafe-script denial, media compatibility, and real-container smoke checks. Both `ci_oci_runtime_smoke.sh` and `ci_rootless_podman_smoke.sh` now **fail closed** unless a running production container actually serves both headers. Existing backend/frontend Node tests must remain green; GitHub container gates, real browser integration and external security sign-off **have not yet been run** for this change.

The `81.25%` certified RC score is unchanged; B4 HTTPS KIND, B4 global 500-user SLO, external RWX and D4/D6 independent approvals remain pending. Recommend standard CI first, extended OCI+Podman+browser tests next, with `publish_image=false` and `rc_strict=false`.

---

# Quorivio 0.1.0-dev — RC cycle 52: global 500-client latency SLO evidence (30 October 2026)

**Last verified standard/extended GitHub runs:** `41120048115` / `41123318359` (green on cycle-48 baseline). **Maintainer-confirmed baseline:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (cycle 48); cycles **49–52 are all uncommitted** and included cumulatively. Verified RC remains **81.25%**, 53 weighted gates (36 accepted, 17 partial). `rc_strict=false` until the independent residual gates pass; this patch carries no unverified percentage credit.

**B4 capacity improvement:** `capacity_slo_test` is a separate manual opt-in running 500 independent participants against disposable CI PostgreSQL, 40s ramp and 90s hold. Numeric-only per-client join and first-WebSocket-snapshot samples allow the aggregator to calculate *true global p95 across shards* rather than misleading averages of shard p95s. Strict mode requires complete sample coverage, a single presenter observer with peak >=95%, no errors, consistent reported quantiles, sufficient hold, and default p95 bounds of 5000ms join / 8000ms first snapshot. The historical bounded `capacity_test` is unchanged. No participant names, responses or IDs are included in new sample arrays.

**Evidence/limits:** new Python simulated multisource contracts and Node backend/web suites exercised locally. Actual GitHub 500/90s sustained acceptance is NOT run and is NOT a real distributed-host load SLO. No independent physical-device, public TLS, CSI RWX, network faults or audit sign-off is claimed. Documentation: `docs/RC52_SUSTAINED_500_SLO.en.md`.

**Next maintainer CI:** first standard, then extended with `capacity_slo_test=true`, `kubernetes_tls_test=true`, `publish_image=false`, `rc_strict=false`. Credit a narrow new B4 SLO scope only after real opt-in success and review; do not re-credit existing `B4-LOAD`. Assistant does not commit, push, tag, or publish.

---

# Quorivio 0.1.0-dev — RC cycle 51 — harden real HTTPS acceptance (30 October 2026)

**Last user-confirmed commit:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (cycle 48). **Cycles 49–51 are uncommitted and included cumulatively.** Official conservative RC **81.25%**: 53 gates, 36 accepted, 17 partial; `rc_strict=false`. The user requested genuine progress; no unexecuted KIND or external CA certification is credited.

**Implemented:** correct the invalid second-argument positional `https_ingress_probe(second, '/')` (the path is keyword-only). A new AST regression and end-to-end *simulated* KIND `main()` flow for both NGINX and HAProxy catch future invalid calls and assert both pod clients, strict SNI and CA pinning, bad Host response, untrusted certificate-chain rejection, HTTPS readiness during pod replacement and a final live probe. Harden the negative TLS test so a hostname mismatch or expired certificate alone cannot be accepted as the expected untrusted-chain outcome. The existing Node HTTPS client test against real local TLS remains. No cluster credentials, images or deployment changed.

**Limitations:** no actual two-worker HTTPS KIND jobs or public CA/network fault-injection in this environment. Run CI standard first; then opt-in extended `kubernetes_tls_test=true`, `publish_image=false`, `rc_strict=false`; accept the bounded TLS subgate only if BOTH NGINX and HAProxy HTTPS jobs PASS and relevant logs show the strict positive and negative checks. CSI/NFS on independent hosts, real public TLS, sustained SLO and independent security/device reviews remain open.

---

# Quorivio 0.1.0-dev — RC cycle 50 — live HTTPS ingress with disposable trust tests (30 October 2026)

**Last user-confirmed commit:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (cycle 48). **Cycle 49 not yet committed** and included here. Official RC **81.25%**, 53 gates (36 accepted, 17 partial): no unverified percentage promotion. The opt-in `kubernetes_tls_test=true` launches **NGINX and HAProxy Technologies** on separate ephemeral two-worker KIND tests. Each uses a short-lived self-signed leaf with a valid SAN, a trust-pinned Node HTTPS client with strict TLS/SNI, wrong HTTP Host rejection, untrusted-certificate rejection, and a live HTTPS check after an application pod replacement. TLS keys are not printed, and the workflow never targets external Kubernetes clusters or publishes images. Independent physical hosts, public-CA TLS, real CSI/NFS RWX, degraded network testing and independent operator/security reviews remain open.

**Local evidence:** focused Python and a real Node client against a disposable local TLS server pass; GitHub/KIND execution of the new optional matrix still pending. A narrowly scoped subset of residual B4 may be reconciled only after both live HTTPS CI jobs pass, without re-crediting existing HTTP ingress tests.

---

# Quorivio 0.1.0-dev — RC cycle 49 — verified HAProxy and real RWX data-path probe (30 October 2026)

**Maintainer baseline:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (cycle 48). Standard run `41120048115` and extended run `41123318359` are green; all 11 extended jobs succeeded. Confirmed HAProxy Technologies two-worker KIND job `124297991439` earns an independent, bounded B4 subgate. RC matrix now **81.25% — 53 gates: 36 accepted, 17 partial**. This credit excludes preexisting NGINX, OCI, Firefox/WebKit and ClamAV evidence. Strict RC still **NOT READY** (`rc_strict=false`).

**Cycle 49 work not yet GitHub validated:** added an explicit Kubernetes cross-node RWX verification tool. Read-only checks require exact kubectl context and a bound, network-capable RWX volume mounted by two ready pods on distinct nodes. A separate `--confirm-write` performs two-way real data transfer in random temporary files under the mounted assets path; best-effort cleanup runs in both pods. Tests validate dangerous negative conditions, command scoping, and cleanup. This tool has **not** been run on an actual user cluster and adds no RC credit. Full operational guide: `docs/RC49_HAPROXY_CROSS_NODE_RWX.en.md` and `.it.md`.

**Open:** independent physical host/CSI RWX, fault-injected storage and network loss, TLS public chain, sustained capacity/SLO, real assistive devices and independent GDPR/AGID/security review. CI standard and extended to be rerun after maintainer commit, with no automatic commit/push/tag.

---

# Quorivio 0.1.0-dev — RC cycle 48 — historical SHA-256 integrity recovery (30 October 2026)

**Last confirmed maintainer commit:** `40e42964063e93aed6cc4a4f7a5fc9e5feebaa15` (through cycle 47). **Formal RC remains 80.75%**, 52 gates (35 accepted, 17 partial); cycle-48 code has not been verified on GitHub.

**Two CI failures, same root cause:** standard run `41117244123` (job `124274549345`) and extended run `41117884354` (job `124276729019`) both stopped in the SHA-256 inventory verification because `RC_CYCLE42_PACKAGE_INVENTORY_20261030.json` was absent. The cycle-43 manifest was also missing and would have failed next. Previous historical verifiers in the same logs passed. Neither failure establishes a Vite, PostgreSQL, Chromium, or ClamAV regression; the fatal error is `FileNotFoundError` for the historical manifest.

**Fix:** restored original cycle-42 and cycle-43 manifest bytes, without regenerating history, from the respective cumulative ZIPs. Frozen SHA-256 values are `dcb77af5 59e66a61 d950ce37 77aabcc4 2a4de61f 5db1af18 1d9b9c44 07a78950` and `109cfa85 3e83d2e8 32fbf975 495ff6f6 97a36d2e f7e89d71 6579a6ef 4b4030a3`. CI now checks every referenced manifest file and whether required evidence is Git-tracked (when a repository checkout exists), before expensive Python tests and the checksum verification step. Cycle 47 becomes historical and cycle 48 is the current checksum inventory. New regression tests guard against missing historical receipts.

**Limits:** prior build and runtime evidence does not certify new changes. A new maintainer commit and complete standard CI are still required before promotion. Do not commit/push/tag/publish automatically. Run standard CI with `publish_image=false`, `rc_strict=false`, then extended CI when green.

---

# Quorivio 0.1.0-dev — RC cycle 47 — PostgreSQL editor portal selector hotfix (30 October 2026)

**Last maintainer commit:** `5163e5a5b4685348810ef24067538967a1bbb536`. Cycles **46 and 47 are still uncommitted** and must be delivered cumulatively. **Formal RC remains 80.75%**: 35 accepted gates and 17 partial; `rc_strict=false`. No credit for local code.

**Extended CI evidence:** run `41115332748`, quality job `124267958170`, ran on the previous committed source, not the pending cycle 46. It passed real PostgreSQL background-library collaborator ownership, editor CAS, audience Chromium and isolated title-menu checks. It failed in `tools/ci_browser_editor_postgres.py` because the test searched beneath `.widget-canvas-item` for a context menu which production React deliberately portals to `document.body` to avoid widget clipping.

**Change:** right-click the widget as before, then locate the exact accessible menu at page scope. Assert exactly one menu, visible actions, successful title edit, menu dismissal, and transition out of editing. Preserve all existing real PostgreSQL autosave, CAS, three-way merge, explicit same-field resolution and layout export assertions. New Python contracts prevent reintroducing the wrong nested locator; no production UI behavior was altered.

**Not yet GitHub-certified:** real PostgreSQL/Chromium full editor acceptance on the patched script; subsequent container gate was skipped. This run does not certify cycles 46–47. No assistant commit, push, tag or publication.

---

# Quorivio 0.1.0-dev — RC cycle 46 — Python quality-gate regression fix (30 October 2026)

**Verified RC unchanged: 80.75% (52 gates: 35 accepted, 17 partial).** Latest GitHub commit observed: `5163e5a5b4685348810ef24067538967a1bbb536` (cycle 45). Run `41114355433`, quality job `124264578469`, executed 1,278 Python tests with **two outdated contract checks** failing in `test_canvas_context_menu.py` and `test_rc_cycle35_verified_bootstrap.py`. The other 1,276 tests passed, but the job failed before the compiled-frontend Chromium acceptance and container gate could run.

**New, not yet CI-certified:** the canvas test now checks current `WidgetCanvas` media and collaborator-background props even when JSX is wrapped across lines, and verifies the background-library callbacks remain wired. The immutable cycle-35 GitHub evidence receipt continues proving the original commit. Current status documents instead must expose the latest CI run, committed baseline, known unaccepted gates and `rc_strict=false`; a historic commit hash no longer needs to appear in the first 4,000 characters of every current handoff.

**Remaining risks and limitations:** this hotfix changes tests and documentation, not application runtime behavior. Full Python regression, standard CI, real compiled-frontend Chromium startup and the container gate for the new package are still pending maintainer CI. The 17 partial gates remain open (including production RWX, HAProxy, public TLS, device/accessibility and independent GDPR/AGID/security reviews). **No image publication; `publish_image=false`, `rc_strict=false`.** No assistant commit/push/tag/release.

---

# Quorivio 0.1.0-dev — RC cycle 45 — Chromium on compiled frontend assets (30 October 2026)

**Verified RC remains 80.75% (52 gates: 35 accepted, 17 partial).** GitHub run `41110214420`, job `124250386166`, on commit `383c273deb53d368d6b8a1d57ab5c623591bcc7a` completed TypeScript/Vite builds, 500 backend and 84 frontend Node tests and the real ClamAV runtime test. The full Chromium editor acceptance failed with `root_children=0, page_error_count=0` before authenticated navigation, meaning React never mounted. The dependent container build was skipped.

**New change (not yet GitHub certified):** the full editor CI now serves the immutable compiled distribution through `vite preview` rather than Vite's development optimizer and HMR server. `tools/ci_built_frontend_asset_probe.py` verifies the built HTML, fingerprinted JavaScript response and React mount before the existing editor suite. Logs expose only safe asset-type/status counts, not private cookies, requests, tokens or stack traces. The editor still verifies reload-based autosave restoration but no longer reloads to disguise an optimizer startup failure.

**Verification and limits:** local Node suites, focused Python tests, Python and YAML parsing were exercised. Local Chromium is explicitly blocked from loopback HTTP by this environment (`ERR_BLOCKED_BY_ADMINISTRATOR`), preventing an actual browser end-to-end run here. The exact reason for the previous blank DOM has not been definitively proven; switching to prebuilt assets removes one plausible source of variability and makes the next run more diagnostic. No score credit or assistant commit/push/tag/publish.

**After committing:** standard CI with `browser_test=true`, `publish_image=false`, `rc_strict=false`; require `PASS Chromium built frontend` and `PASS Chromium editor mock fidelity`. Extended tests can follow after the standard gate turns green.

---

# Quorivio 0.1.0-dev — RC cycle 44 — Chromium initial mount and cookie top-layer CI hotfix (30 October 2026)

**Last maintainer commit:** `1857ebb22560d0ddcc1fec439dfe865eb0183e98` (cycle 43). Standard workflow `41103165554` passed 500 API and 84 web Node tests, TypeScript/Vite production build, and the independent real ClamAV job. The quality gate failed in `tools/ci_browser_editor.py` waiting for the `Apri sessione` button; the attached failure screenshot is fully white, so the frontend had not visibly mounted when the test timed out. The exact underlying JavaScript or cold Vite startup fault was not recorded in this run and must not be guessed.

**Cycle 44 changes (not yet CI-verified):** mock Chromium editor now explicitly waits for React `#root .app` and retries once after a full navigation to absorb a Vite cold dependency-optimizer reload, otherwise failing with a precise frontend-mount diagnostic. The native modal cookie notice is acknowledged *before* querying navigation controls on desktop and mobile. The real PostgreSQL editor acceptance similarly handles the modal before querying the page, with a cookie-aware readiness check. Added contract tests and a self-contained real-Chromium regression proving modal pointer interception and manual acknowledgement; no production cookie bypass or force-click was introduced. Do not claim that the full browser editor acceptance passes until the next GitHub run.

**RC score unchanged: 80.75%** (52 gates, 35 accepted, 17 partial). `rc_strict=false`, `publish_image=false`. Commit only after review; no assistant commit, push, tag or publication.

---

# Quorivio 0.1.0-dev — RC cycle 43 — frontend TypeScript CI hotfix (30 October 2026)

**Baseline committed by maintainer:** `55b5ab70dcc3ee772b47c5acd498b47d58874441` (cycle 42). Standard Actions run `41099464679` fails only on `Production quality gate` / `Compile frontend and backend`: frontend TS2339 on `main.tsx` for missing `allowAnswerChange` and `showEmail` in the editor's local widget-history draft type. Backend and frontend Node tests passed (500/500 and 84/84) before the compile step; downstream container build was skipped, not independently failing.

**Hotfix (uncommitted):** the editor draft now derives `allowAnswerChange` and `showEmail` from the server-validated `PageDesign` widget type through `Pick<>` instead of duplicating these permissions. A type-level parity contract and regression tests cover both saved fields. The historical cycle-42 inventory remains immutable; cycle-43 replaces the current CI catalog. No changes were made to the response/privacy business rules.

**Verification limits:** targeted Python contracts pass; the standard GitHub TypeScript/Vite build has not been re-run on this hotfix. Local npm installation is unavailable in the environment (offline cache misses / npm installer failure). Do not claim that the compile gate passes until GitHub confirms it. Formal RC completion stays **80.75%** (52 gates, 35 accepted, 17 partial); `rc_strict=false` and `publish_image=false`.

**Next maintainer action:** commit/push the cumulative cycle-43 package, rerun standard CI; optional browser/HAProxy checks after the production quality gate succeeds. Assistant made no commit, push, tag or release.

---

# Quorivio 0.1.0-dev — cycle 42: selectable timer faces and custom-fill precedence — 30 October 2026

**Formal RC completion: 80.75%** (52 gates: 35 accepted, 17 partial), unchanged. Cycles 34–42 remain cumulative and uncommitted relative to confirmed commit `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`.

**Changes:** introduce three persisted, server-validated timer faces (`hourglass`, `dial`, `digital`) for Timer and Timed Quiz widgets; they use the same actual countdown on editor, rehearsal, presenter and participant surfaces. The digital face has a dedicated progress bar. Restore author control of transparent/opaque fills: `fillNone`, `fillOpacity` and explicit solid fill suppress decorative background images, including fully transparent opacity. Motion effects respect reduced-motion preferences.

**Testing:** 500/500 API Node tests; 84/84 web Node tests; targeted persisted-schema, input-allowlist, style and surface parity regressions. Full TypeScript/Vite build and live-browser acceptance remain pending. Historical cycle-41 receipt remains immutable; cycle-42 current inventory and CI verification required before committing. Assistant performed no commit, tag, push or publication.

---

# Quorivio 0.1.0-dev — RC cycle 41 — 30 October 2026 — per-widget artistic themes

**Formal RC score remains 80.75% (52 gates: 35 accepted / 17 partial).** Latest confirmed maintainer commit: `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`; cycles 34–41 are cumulative, not yet committed. Implemented server-validated per-widget themes (`studio`, `glass`, `playful`, `minimal`) and optional effects (`none`, `float`, `glow`, `tilt`), with four-surface render parity and precedence for authored fill/images/transparency. Static timer artwork is visible in the editor while timer countdown remains live in presentations. The CSS provides per-kind visual accents and honours reduced-motion settings. Historical source inventory for cycle 39 preserved, new cycle 41 manifest introduced for CI. Validation: 500 API Node and 81 frontend Node tests passed; 4 new Node and 4 Python contract tests passed. Full browser production build and cross-browser manual acceptance still pending. See `docs/RC_WIDGET_ART_THEMES_CYCLE41.en.md`. No commit/push/release/publish by assistant.

---

# Quorivio 0.1.0-dev — RC cycle 40 — artistic widget styling (30 October 2026)

**Formal completion unchanged: 80.75%** (52 gates: 35 accepted, 17 partial). This cycle has not yet been verified by a new GitHub CI run or by the user's real-browser acceptance checks. Last confirmed commit: `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`; cycles 34–40 remain cumulative and uncommitted.

**Implemented:** widgets on the editor canvas, rehearsal panes, presenter page and participant page now use a richer per-kind visual language: card-like surfaces with depth, highlights, chromatic accents and semantic decorations for timers, questions, quizzes, reactions, results, presenter profile, QR, media, text, sticky notes, participant counters and audience questions. The timer was redesigned with a progress ring, hourglass motif and high-contrast digits, plus an urgent state near expiry. Result clouds and tracks were also refreshed for better readability and stronger visual appeal. The same skins are visible inside the editor canvas so presenters preview the look while composing slides.

**Local verification:** shared render points were checked for the new `data-widget-kind` attributes and no obvious serialization regressions were introduced. Full TypeScript/Vite build, real-browser tests, full Node suites and user confirmation still need to run after commit. No new RC points assigned.

**After commit:** run standard CI with browser coverage (`browser_test=true`, preferably `cross_browser_test=true`) and manually validate timer, question/quiz, results, profile and QR widgets in editor, presenter preview, participant preview and live pages.

---

# Quorivio 0.1.0-dev — RC cycle 39 — background library and source-controlled results (30 October 2026)

**Official RC completion: 80.75% (52 gates: 35 accepted, 17 partial), unchanged.** Latest confirmed maintainer commit is `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (cycle 33); cycles 34–39 are cumulative and not yet confirmed committed. No assistant commit, push, release, or image publication.

**Implemented (local cycle 39):** private presenter-owned image background library, new additive PostgreSQL table, authenticated listing/upload/preview/use endpoints, antivirus scanning, collaborator library visibility and *copy-on-use* ownership transfer. Each applied image also receives a session-specific asset copy, so page exports, duplication and authenticated media access remain session-scoped; user library survives deletion of any individual presentation. The empty-canvas menu and page settings now use the *same* library/upload flow, and existing unreferenced session assets are not mislabeled as backgrounds. The canvas applies actual CSS background-image even with the editor's white default; the participant route resolves only a current active slide's public media endpoint. Referenced background assets cannot be deleted accidentally through session attachment controls. Result presentation mode is configured on the source question, quiz, rating or poll widget, inherited by its linked Result widget, including animated word cloud; prefers-reduced-motion disables the animation.

**Verification boundaries:** 500 backend Node tests, 14 background Python tests, 27 inventory tests, 59 RC cycle3 tests, 6 result tests, TypeScript/TSX parser checks and SHA-256 catalog integrity; a new PostgreSQL 18 multi-presenter access/copy-on-use integration test (wired into standard CI but not run yet), upload E2E, Chromium background rendering and full TypeScript/Vite build require GitHub CI after the next commit. The 17 partial RC acceptance gates are not promoted. Manual UX test: upload a JPEG, verify editor/preview/presenter/participant, create another session to reuse the same background, select collaborator's image and verify ownership survives collaborator removal. Check that linked results change style only when the linked source widget's setting changes.

---

# Quorivio 0.1.0-dev — RC cycle 38 — presenter/participant interaction isolation (30 October 2026)

**Formal weighted RC completion remains 80.75% (52 gates, 35 accepted, 17 partial).** Last maintainer-confirmed Git commit: `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (cycle 33); cycles 34–38 are cumulative but uncommitted. No CI or live browser acceptance for cycle 38 yet; no score promotion claimed.

**Functional changes:** in the rehearsal's presenter pane, question/poll/timed-quiz choices, rating and reaction widgets always use neutral projection components; selection and draft state remain in the participant pane only. Aggregated result charts are updated by confirmed simulated answers and can follow a participant changing a previously chosen reaction without double counting. Topic-question sources now remain neutral on the presenter page and report counts only through an associated results widget. Live participant reaction API uses idempotent PostgreSQL UPSERT, replacing the existing page reaction and broadcasting refreshed totals only for actual changes; the participant controls show an active selection and stay enabled. Live widget-question answers stay immutable by default; an author can explicitly allow replacement on each primary or independent question, within the open page and (for timed quiz) deadline. The answer row is locked and updated in the same transaction; concurrent writes remain serialized. Public/participant profile widgets display the presenter's display name and optional photograph; email requires **explicit opt-in per widget** (publicly readable, consent decision by the presenter). The public profile API projects email only for the selected owner/collaborator on the currently visible page, not all user account email addresses. Radio/checkbox controls are placed immediately to the left of their labels, including preview.

**Validation limitations:** Source contract and Node unit tests are not a substitute for browser usability checks on the actual host or PostgreSQL HTTP/reaction concurrency tests. New modifications remain unverified on GitHub; no extra RC points. The real profile email remains hidden until a presenter enables the per-widget disclosure checkbox. Existing page reaction storage allows a single reaction per *page*, not a separate choice for each reaction widget on the same page; independent per-widget reaction identities remain a future extension. The live presenter-only linked-results widget remains authenticated. Run standard CI with Chromium editor, PostgreSQL and participant browser validation, then test side-by-side manually; publish_image=false, rc_strict=false. No assistant commit/push/tag/publish.

---

# Quorivio 0.1.0-dev — RC cycle 37 — Editor interaction and page-save hotfix (30 October 2026)

**Formal RC completion remains 80.75% (52 gates: 35 accepted, 17 partial).** No independent CI or live browser acceptance exists yet for the new editor changes. Maintainer-confirmed commit baseline remains `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (cycle 33); cycles 34–37 are cumulative and uncommitted. No assistant commit, push, tag, publication or release.

**Four reported problems, with screenshots:** (1) editor widgets were inheriting pale foreground from the dark shell; the unconfigured text color is now explicitly black in the shared widget typography model and editor CSS, preserving user-selected colors; (2) widget contextual menus were rendered in a clipped widget, now portaled to `document.body` and positioned inside the viewport for right click, touch hold and keyboard; (3) presenter/participant/dual preview potentially trapped the editor, now has a closable React error boundary, escape/background dismissal, stable remount avoidance and a 1-second refresh cadence; (4) changing a question to multiple choice auto-seeds two valid options, with authoring-side validation against the same `validPageDesign` contract used by the API before autosave. Both the original two-choice model and new default options pass the backend validator.

**Local evidence:** Node's TypeScript strip-mode tests for five new cases pass; 180 Python editor regression contracts pass, plus 20 targeted portal/rehearsal contracts. TSX parser reports no syntax errors. The Chromium acceptance script now checks default black text and an unclipped body-portal context menu, while retaining existing preview/keyboard tests; this browser run has NOT been executed locally (no npm/Playwright dependencies). No remote POST/real PostgreSQL acceptance or full production Vite/TypeScript build was performed for this cycle. The error boundary and local prevention are protective changes, not a substitute for actual user retesting. New code uncredited in the RC score.

**CI after the user's commit:** quality gate with `browser_test=true`, preferably alongside `cross_browser_test=true`, `publish_image=false`, `rc_strict=false`; run the existing full backend/database tests and repeat the four manual workflows in the editor. HAProxy opt-in remains pending on actual KIND until separately executed. Retain all prior SHA-256 evidence catalogs immutably and use cycle37 current-source integrity gate.

---

# Quorivio 0.1.0-dev — RC cycle 36 — HAProxy Technologies multi-worker ingress acceptance (30 October 2026)

**Formal RC completion: 80.75% (35 accepted, 17 partial of 52 gates), unchanged.**
The most recent maintainer-confirmed commit is `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (cycle 33). Cycles 34–36 are **cumulative and uncommitted**. The independent successful GitHub run `41048187760` established the accepted bounded ClamAV, NGINX ingress, PostgreSQL bootstrap and graceful-drain evidence credited by cycles 34 and 35; **no new CI evidence** exists for cycle 36.

**Functional implementation:** The existing two-worker KIND smoke now supports `--controller nginx` (unchanged default) or `--controller haproxytech`. The HAProxy mode installs official HAProxy Technologies Kubernetes Ingress Controller chart version `1.54.3` via Helm, bound to a private ClusterIP Service and `haproxy` IngressClass, then generates Quorivio ingress manifests using the real wizard's HAProxy Technologies mode. The runtime acceptance verifies strict two-worker distribution, PostgreSQL 18 readiness, disposable runner-only cross-worker bind visibility, real HTTP virtual-host routing, rejection of unknown hosts, API pod replacement, surviving ingress and asset visibility after recovery. This test is opt-in through `kubernetes_haproxy_test=true`, never publishes an image and does not require access to any real cluster. Sanitized failure diagnostics contain only Kubernetes resource status. The existing NGINX acceptance remains unchanged.

**Local proof:** Python source compiles, workflow YAML parses and 38 focused tests cover the wizard-generated HAProxy class/legacy annotation, private Service selection, pinned official Helm chart and default NGINX compatibility. The monolithic Python regression and the attempted parallel per-module replay did not complete cleanly in this environment; do not treat them as a full-suite pass. The actual HAProxy controller is **not** available locally and must pass GitHub CI before receiving gate credit. Running two KIND worker containers on the same physical host with a shared bind mount is not a real NFS/CSI RWX or multi-machine disaster recovery test. Public TLS, the separate HAProxy community controller, sustained SLO, real devices, independent AGID/GDPR, penetration testing and operator approvals remain open. **RC strict and image publishing stay disabled.**

**CI after user commit:** first the standard quality/container gates, then manual `kubernetes_haproxy_test=true`, optionally alongside `kubernetes_multinode_test=true` and `clamav_runtime_test=true`; set `publish_image=false` and `rc_strict=false`. The new job may need CI environment iteration, which is not counted as a pass in this local package.

---

# Quorivio 0.1.0-dev — RC cycle 35 — 30 October 2026 — 80.75% (+0.50pp)

**Maintainer-committed baseline:** `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (cycle 33); cycle 34 and 35 remain uncommitted. GitHub Actions `41048187760` quality job `124037870206` passed *actual* PostgreSQL 18 simultaneous bootstrap with a single administrator and two ready API replicas, plus rolling `SIGTERM` readiness `503`, WebSocket `1012` and a healthy surviving replica. These distinct verified checks had not been credited separately. They are not the same as B1-WS/B1-RECONNECT or B4-KIND-INGRESS-RECOVERY.

**Verified RC score:** **80.25 → 80.75%**. Keep the original B1 weight of 2 split into B1 residual 1 (partial), `B1-BOOTSTRAP-PG18` 0.5 (accepted) and `B1-GRACEFUL-DRAIN` 0.5 (accepted). 52 gates total: 35 accepted, 17 partial; all weights total 100. This counts *only* the proven prior commit, not cycle34 or cycle35 code.

**New uncommitted code (not scored):** `withBootstrapLock` permanently removes a connection from the pool if lock acquisition or session setup fails; this avoids recycling an uncertain PostgreSQL session retaining `lock_timeout=120s` or an indeterminate advisory lock state. Additional Node regressions cover acquire timeout, setup failure, post-lock reset failure and false unlock acknowledgements. Tests on actual PostgreSQL 18 must be rerun in CI after user commit. No code or CI change is accepted merely because it was written locally.

**Local validation cycle35:** 18 nonoverlapping Python groups, 1,251 executed, no failed groups; 8 Node bootstrap-lock cases pass. Full Node workspace suites and TypeScript/Vite build not executed locally because npm dependencies are unavailable. Cycle35 source and ZIP hash catalog must be verified before shipping.

**Outstanding:** independent multi-machine CSI/NFS RWX and failover, production TLS and HAProxy, real ARM hardware, sustained SLO with faults, browser/device and screen reader reviews, independent GDPR/AGID and security checks. Strict RC remains blocked; no image publish, push or tag. **CI after commit:** run standard quality (including PostgreSQL two-process bootstrap) and opt-in extended `kubernetes_multinode_test=true`, `clamav_runtime_test=true` with `publish_image=false`, `rc_strict=false`.

---

# Quorivio 0.1.0-dev — ciclo 34 — 30 ottobre 2026 — RC 80,25% (+1,00 pp)

**Baseline committata:** `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`. Il workflow esteso https://github.com/desalvo/quorivio/actions/runs/41048187760 è verde (quality, container, ClamAV, Kubernetes multiworker NGINX), pubblicazione disattivata. **RC formale: 80,25%, 50 gate (33 accettati, 17 parziali). NON RC READY.**

**Riconciliazione basata esclusivamente su GitHub:** `C4-AV-INSTREAM` (peso 1 accettato) separato da C4 parziale (peso da 3 a 2); job `124037870523` verifica `PING/PONG`, scansione INSTREAM ClamAV effettiva, file pulito ed EICAR attraverso il client applicativo. `B4-KIND-INGRESS-RECOVERY` (peso 1 accettato) separato da B4 parziale (peso da 3 a 2); job `124038997005` verifica due worker KIND distinti, PostgreSQL 18, condivisione di file tramite bind temporaneo, NGINX reale con Host, recupero dopo sostituzione di un pod. Risultato 79,25 → 80,25, conservando il peso totale 100; i 17 gate residui non sono promossi.

**Nuovo sviluppo NON conteggiato nel punteggio:** scanner ClamAV con handle `O_NOFOLLOW | O_NONBLOCK`, solo file regolari, streaming dall'handle aperto, controllo `size/mtimeNs/ctimeNs` dopo scansione per rifiutare link simbolici e modifiche in-place prima del risultato pulito; nuovi test Node e regressioni Python. Non certificato da nuova CI sul codice del ciclo 34.

**Limiti espliciti:** non ancora verificati cluster multi-macchina con storage CSI/NFS RWX di produzione, HAProxy reale, TLS pubblico, macchine ARM64 fisiche, upload HTTP concorrenziali al ClamAV gestito, collaudo dispositivo fisico, revisione GDPR/AGID e sicurezza indipendente. Il test KIND è su singolo host, il test ClamAV su server temporaneo. Non attivare `rc_strict` o pubblicare immagini. Nessun commit/push/tag/release a cura dell'assistente.

**Commit suggerito (solo ciclo 34):** `feat(rc): reconcile verified ClamAV and ingress failover gates and harden antivirus file scanning`

**Verifiche locali ciclo 34:** 12/12 test scanner mirati, 492/492 backend Node, 65/65 frontend Node, 1.243 test Python eseguiti in otto gruppi disgiunti (1 saltato, 0 falliti). Inventario corrente SHA-256 e ZIP validati. Build TypeScript/Vite sul nuovo codice non verificata localmente (dipendenze npm mancanti); nuova Full CI dopo commit necessaria. I test ClamAV e multiworker reali che accreditano il punteggio sono quelli del commit precedente, non del codice modificato nel ciclo 34.

---

# Quorivio 0.1.0-dev — RC cycle 33 — extended CI repair (30 October 2026)

**Formal RC completion: 79.25% (31 accepted, 17 partial, 48 total), unchanged pending independent acceptance.** Maintainer committed through cycle 32, SHA `fc316ce290652e74292c75216859176b0d4fdad8`. Extended GitHub Actions [41044420650](https://github.com/desalvo/quorivio/actions/runs/41044420650) passed the production quality and container build gates but failed both opt-in real ClamAV and two-worker KIND ingress acceptance; other optional jobs skipped.

**Cycle 33 (not yet committed):** The real ClamAV CI probe now waits for the official clamd PING/PONG protocol rather than TCP connection alone, and reports only preapproved stage codes without raw scanner output or user data. The root cause of the original ClamAV test failure is *not yet proven*; retest required. KIND ingress test now uses Node core `http.request()` because Node's `fetch()` silently overrides the explicit virtual-host `Host` header; this cause was reproduced locally. Additional safe resource-only diagnostics and unit regressions cover readiness, clean/EICAR logic in mock, actual Host header and wrong-host rejection.

**Limits:** no real clamd or KIND cluster locally, pending full GitHub re-run; do not promote score. Real NFS/CSI RWX, HAProxy, production TLS and independent GDPR/AGID review remain open. No commit, push, tag or image publication by assistant.

---

# Quorivio 0.1.0-dev — RC cycle 32 — 30 October 2026 — production antivirus/Kubernetes parity

**RC formal 79.25%** (48 gates: 31 accepted, 17 partial). Last maintainer-confirmed Git commit `016beea25d5e2d2fab21b0730aa15baf0b573e12` (cycle 28); cycles 29–32 remain cumulative and uncommitted. No independent GitHub CI is yet available for these changes, therefore no score increment is justified.

**Implemented:** `malware-scan.ts` requires an antivirus on *every production upload* even with an omitted or explicitly false flag; explicit opt-out is reserved for non-production. The clamd INSTREAM client rejects premature clean results, midstream disconnects, excessive replies and overall deadlines, with no unobserved response rejection. Managed Kubernetes wizard now creates private ClamAV Deployment/ClusterIP/NetworkPolicy and configures mandatory `QUORIVIO_AV_REQUIRED` by default; external mode requires a validated private hostname and removes previous managed resources when switching. Helm's managed ClamAV memory limit is raised to 4Gi and operator instructions updated. CI discovers the new Node and Python protocol/configuration contracts automatically.

**Limits:** local mock scanner and rendered manifests are NOT a real ClamAV/signature database acceptance, live external scanner validation, multi-node RWX/HAProxy/TLS acceptance or independent security audit. The managed antivirus Deployment runs one replica and can be temporarily unavailable while updating signatures; during downtime uploads are refused, not accepted. The official container requires sufficient resources; production Pod Security compatibility must be tested. `StreamMaxLength` must be configured in real clamd to match accepted upload policy. New opt-in `clamav_runtime_test=true` starts a disposable real ClamAV image, scans a clean file and confirms refusal of the harmless EICAR test signature; this job has not run yet. CI workflow `kubernetes_multinode_test` intentionally uses an unconfigured *external* mock scanner hostname because it tests topology/Ingress, not AV; it must not be represented as antivirus acceptance.

**Verification:** 1,236 Python tests (1 skipped), 485 Node backend and 65 Node frontend PASS; 10 focused scanner and 6 focused Kubernetes tests PASS. Source/ZIP SHA-256 integrity recorded in cycle32 validation receipt. No commit, push, tag or image publication.

---

# Quorivio 0.1.0-dev — RC cycle 31 — 30 October 2026 — concurrent PostgreSQL bootstrap safety

**Formal RC: 79.25% unchanged (48 gates: 31 accepted, 17 partial).** Last maintainer-confirmed commit `016beea25d5e2d2fab21b0730aa15baf0b573e12` (cycle 28); cycles 29–31 remain cumulative and uncommitted per maintainer request. No new code has yet passed the independent CI. Do not reclassify gates using local-only evidence.

**Implemented:** PostgreSQL advisory-lock coordinated schema migrations and first-admin provisioning across API replicas, on one dedicated session with 120s bounded wait and fail-closed release. First organization/admin/tutorial provisioned atomically with rollback. New disposable PostgreSQL 18 CI acceptance starts two fresh API instances simultaneously and demands exactly one administrator/organization. Lock-level Node regressions and Python CI contracts added. See `docs/POSTGRES_CONCURRENT_BOOTSTRAP_RC31.en.md` and `.it.md`.

**Pending:** new quality CI compiled two-process PostgreSQL smoke, cycle-29 two-worker KIND + NGINX ingress opt-in smoke, real multi-machine RWX CSI, HAProxy/TLS, actual PostgreSQL HA, operator, device, AGID/GDPR and security reviews. No Git commit, push or publish by the assistant.

---

# Quorivio 0.1.0-dev RC cycle 30 — 30 October 2026 — operational cluster validation

**RC remains 79.25% (31 accepted, 17 partial), not a new certified increase.** Cycle 30 materially closes code gaps in the Kubernetes HA path but cannot credibly claim extra formal gate credit before a new CI run on the cycle-29/30 code and independent on-premise proof. Last maintainer-confirmed commit remains `016beea25d5e2d2fab21b0730aa15baf0b573e12` (cycle 28); cycle 29 and 30 changes are cumulative and not yet committed.

**Developed:** live, read-only operational Kubernetes evidence CLI verifying strict multi-node Ready placement, PDB disruption availability, actual EndpointSlices, bound RWX CSI/NFS/CephFS PV (rejecting hostPath/local), Ingress host/class/TLS and optional real HTTP/TLS public readiness; fail-closed context and name validation, redacted errors, no Secret or logs. Fixed `--set enforce_node_diversity=true` in wizard; enabled NGINX KIND scheduling label on disposable control-plane; disabled automatic ServiceAccount token mount in Helm. 22 focused tests pass; complete local Python suite: 1,218 tests, 1 skipped, 0 failures. Current source/ZIP hash integrity checked at packaging. Consult `docs/K8S_OPERATIONAL_PREFLIGHT_RC30.en.md` / `.it.md`.

**What is still not proven:** real RWX/CSI failover, production database HA, reliable TLS/Ingress HAProxy under real cluster conditions, independent operator/security compliance, native devices, and operational SLO. No production or GitHub deployments; no commits/pushes.

---

# Quorivio 0.1.0-dev — RC cycle 29 — 30 October 2026 — 79.25% (+0.25pp independently verified)

**Cycle 29 local regression:** 1,193 Python tests executed, 1 skipped, no failures; workflow YAML parsed and latest source inventory verified. Node TypeScript/Vite and live multi-worker NGINX test not run in this environment (npm packages incomplete; Docker/KIND unavailable).

After the cycle-28 maintainer commit (`016beea25d5e2d2fab21b0730aa15baf0b573e12`), GitHub Actions confirmed **SUCCESS** for OCI AMD64+QEMU ARM64 actual startup (`40980312270`, job `123820527902`) and **rootless Podman with PostgreSQL 18** (`40982728705`, job `123827805762`). This does not certify physical ARM64 hardware.

These independently verified scopes justify separating 0.5 weight from the still-partial D3 gate into a narrowly accepted automated runtime subgate. Formerly 0.25 of those points was credited as partial; now 0.5 is credited as accepted. Thus **RC 79.00% → 79.25% (+0.25 percentage points)**. Matrix: 48 gates, 31 accepted, 17 partial. No unexecuted test was promoted.

## Cycle 29 development

- **Kubernetes wizard:** opt-in `enforce_node_diversity=true` requires two replicas and `ReadWriteMany`, adds hostname `DoNotSchedule` spread with `minDomains: 2`. Default remains compatible with single-node KIND.
- **Public origin:** HTTP ingress with TLS disabled generates `PUBLIC_BASE_URL=http://...`; TLS ingress keeps HTTPS. Production should use TLS.
- **Helm:** optional `enforceNodeDiversity`, rejects replicas >1 without RWX, adds maxUnavailable=0 rolling strategy and a PodDisruptionBudget. Does not provision shared storage; scheduling can intentionally remain Pending without two eligible nodes.
- **New opt-in CI:** `kubernetes_multinode_test=true` creates a disposable KIND cluster with two workers, real PostgreSQL 18, non-published Quorivio image, strict separate worker placement, cross-worker file visibility, actual NGINX controller, HTTP ingress Host routing/rejection and pod replacement recovery. Script `tools/ci_k8s_multinode_ingress_smoke.py`.

**Critical limits:** KIND uses one Docker host and a shared bind mount, NOT independent physical machines or real NFS/CSI RWX. Not HAProxy, public TLS, multizone/control-plane HA, real storage failover, physical ARM64, AGID/GDPR assessment or SLA. The new Kubernetes multi-worker job has NOT been executed on GitHub yet. Local source contracts do not count as live cluster acceptance.

**Latest user-confirmed commit:** `016beea25d5e2d2fab21b0730aa15baf0b573e12`. New code is local-only until next CI. RC still blocked by 17 partial gates.

---

# Quorivio 0.1.0-dev — RC cycle 28 — Podman tmpfs compatibility, 30 October 2026

**User-confirmed latest commit:** cycle 27, GitHub workflow `40980312270`. **Outcome:** 6/7 substantive CI jobs PASS; only rootless Podman job `123820527939` FAIL with Podman-specific `unknown mount option "uid=1000"` (exit 125). OCI AMD64/ARM64 (QEMU), single-node KIND, Kubernetes API manifest schema, production quality, container build and native Firefox/WebKit are newly verified green on the cycle-27 commit. Publishing skipped.

**Cycle 28 development (local-only until next CI):** replace Docker-only tmpfs UID/GID options by Podman `--mount type=tmpfs` with `U=true`, `0700`, 256 MiB; preflight write/read/remove from the actual image's default non-root UID prior to launching API. Keep rootless engine guard, bounded secrets and isolated network, no privileged mode, and automatic cleanup. Add regression tests, bilingual operator report and new complete SHA-256 manifest. Verify cycle-27 historical catalog unchanged and cycle-28 current tree before gitleaks. No commit/push/tag/publish performed by assistant.

**Local verified this cycle:** Python 1,177 PASS (one skipped), Node API 474/474, Node web 65/65; Podman runtime and TypeScript/Vite production build not verified locally.

**RC completeness remains 79.0%** (47 gates; 30 accepted, 17 partial). Fresh remote pass of corrected Podman test needed; independent real ingress, RWX CSI multi-node, native ARM64 hardware, assistive tech, physical device, GDPR/AGID/security review remain open. No strict RC readiness. For next manual workflow: `rootless_podman_test=true`, `runtime_arch_test=true`, `browser_test=true`, `cross_browser_test=true`, `kubernetes_runtime_test=true`, `publish_image=false`, `rc_strict=false`.

---

## Quorivio 0.1.0-dev — RC cycle 27 — 30 October 2026 — new rootless Podman acceptance path (local only)

**Last maintainer-confirmed commit:** `540fca20a8fe90a6a3aad4e571c0f95ed13ecfe1`, run `40975979003` failed only on OCI amd64/arm64 job `123806382783`. Cycle-26 OCI `amd64` → Node `x64` hotfix remains unconfirmed on GitHub.

**New development:** a separate opt-in `rootless_podman_test` pipeline job installs the unprivileged Podman engine on a disposable Ubuntu runner, builds the real production image locally, then launches it as a non-root process against real PostgreSQL 18 on an isolated internal Podman network. The smoke rejects rootful/remote engines, checks compiled API/web, absence of npm, readiness/live/HTML routes and deterministic container cleanup. No registry credentials, public host ports, privileged containers or auto publication.

**Verification status:** full Python **1,172/1,172 PASS (one skipped)**, backend Node **474/474 PASS**, frontend Node **65/65 PASS**, syntax and rootless Podman negative contracts PASS; real Podman, Docker/QEMU, PostgreSQL and CI runner acceptance are **pending**. TypeScript/Vite production build **NOT verified** this cycle: the local npm installation has incomplete dependencies and offline cache misses; do not infer successful compilation from prior cycle evidence. See `docs/ROOTLESS_PODMAN_RUNTIME_ACCEPTANCE.{en,it}.md` and `docs/validation/RC_CYCLE27_ROOTLESS_PODMAN_LOCAL_20261030.json`. Current source has a new cycle-27 SHA-256 receipt; cycle-26 checksums remain immutable historical evidence. CI must validate historical receipts and current source prior to the secret-scan gate.

**Global weighted RC completion: 79.0% unchanged** (47 gates, 30 accepted, 17 partial; no independent gate promoted). Strict RC blocked by remaining operator/deployment/physical-device/legal acceptance. Do not run with `rc_strict=true` until all gates are accepted. No assistant commit, tag, push, production deployment or image publishing.

---

## Quorivio 0.1.0-dev — RC cycle 26 — 30 October 2026 — OCI architecture smoke hotfix (pending GitHub rerun)

**Maintainer-committed baseline:** `540fca20a8fe90a6a3aad4e571c0f95ed13ecfe1`. Workflow-dispatch `40975979003` overall FAIL, but quality job `123804398587`, Kubernetes API schema `123806382731`, container build `123806382735`, real single-node KIND replacement `123806382760` and native Firefox/WebKit `123806382775` PASS. KIND uses single-node hostPath, NOT representative multi-node HA or CSI RWX. OCI job `123806382783` FAIL before ARM64 at first AMD64 runtime check, exit 42.

**Cause and fix:** Docker/OCI `amd64` corresponds to Node.js `process.arch === "x64"`, while `arm64` maps to `"arm64"`. Preserve mandatory non-root, compiled API/UI and removal of npm checks; add separate exit codes and safe error messages and eight executable regression tests. No production image or API changes; Docker/QEMU not available locally. The overall CI remains FAILED until rerun.

**Final local validation:** TypeScript/Vite build PASS; backend Node 474/474 PASS; web Node 65/65 PASS; full Python suite 1,161/1,161 PASS. No Docker/QEMU verification in local environment.

**RC score unchanged: 79.0%** (47 gates: 30 accepted, 17 partial). The GitHub KIND result is useful but not independent operational sign-off. Update the new cycle-26 manifest and full source/ZIP hash check; retain cycle-25 as immutable history. Commit/push/tag/publication remain with maintainer.

---

## Quorivio 0.1.0-dev — RC cycle 25 — 30 October 2026: rolling SIGTERM CI acceptance hotfix

**Maintainer-confirmed baseline:** `30f7ab98403611ee1a4846e4aa8797e03bac0e6b`; push CI `40972614731`, quality job `123792791695`, FAILED at `tools/ci_graceful_shutdown.py:51`. Earlier CI steps, including builds, Node tests and two-replica WebSocket acceptance, passed. Do not assume later steps passed on this run.

**Change:** the drain smoke now consumes a bounded number of *valid snapshot* messages that were already queued across `SIGTERM`, and requires a terminal WebSocket close with **code 1012** within a deadline. Invalid frames, wrong close codes, missing closes, and transport errors still fail closed. Dedicated deterministic tests cover all those paths; the workflow prints only non-sensitive lifecycle markers on failure. Previous cycle-24 source hashes are treated as immutable historical evidence, with fresh cycle-25 SHA-256 inventory. **The reason for the first non-close frame was not printed in the original log; the queued snapshot explanation remains a hypothesis pending fresh remote evidence.**

**Local verification:** npm build PASS; backend 474/474, frontend 65/65; 10 targeted SIGTERM-frame regression cases PASS. Python complete suite **1,150/1,150 PASS**. Final source/Git/ZIP SHA-256 validation performed during packaging. The full PostgreSQL 18 rolling SIGTERM integration remains remote-only.

**Formal RC score: 79.0% unchanged**, 47 gates (30 accepted, 17 partial). No remote validation of this hotfix yet; no automatic commit/push/tag/publication.

---

## Quorivio 0.1.0-dev — RC cycle 24 — 29 October 2026: live disposable KIND runtime and path hardening

**Local verification completed:** TypeScript/Vite build PASS; Node backend 474/474, web 65/65; Python full 1,140/1,140 PASS, including 14 targeted runtime/path-hardening cases and 4 new RC evidence contracts. CI workflow parsed. The new full KIND job still needs a remotely successful run. Current source, staged Git index and ZIP hashes verified by cycle-24 receipt.

**GitHub baseline:** `caf6331f15ccf39c218791503b8c6d0ca3503dce` (Full CI `40918620911` green). **Formal RC: 79.0% unchanged**, 47 gates (30 accepted, 17 partial), strict RC not ready. No new remote CI or independent production acceptance; no auto commit/push/tag/image publication.

**Implemented this cycle:** guarded Kubernetes wizard output directory refuses symlinked directories/ancestors and non-directory destinations, preserving private secret writes. New manual-only `kubernetes_runtime_test` job starts an actual disposable single-node KIND cluster, builds and locally loads the real image, installs PostgreSQL 18 and two non-root API replicas with hostPath-backed CI-only RWX assets, verifies HTTP service/volume sharing, deletes one pod and asserts the survivor and eventual second replica recover. Tests explicitly distinguish single-node KIND from true multi-node CSI RWX, ingress NGINX/HAProxy routing, rootless Podman, production resilience and RPO/RTO. CI schema-only KIND and Docker/QEMU jobs remain separate.

**Pending evidence:** new runtime script has not been executed on GitHub; Docker/KIND not installed in this local sandbox. No D3/B1 points can be credited yet. See bilingual docs `docs/K8S_KIND_SINGLE_NODE_RUNTIME.en.md` and `.it.md`, new validation report and cycle-24 integrity receipt. The next Full CI must run the optional KIND jobs manually with publishing disabled.

---

## Quorivio 0.1.0-dev — RC cycle 23 — 29 October 2026: secure Kubernetes wizard and deployment availability

**GitHub baseline:** `caf6331f15ccf39c218791503b8c6d0ca3503dce`; green Full CI `40918620911`. **RC score:** unchanged at 79.0%, 47 gates, 30 accepted and 17 partial; strict RC not ready. No local-only gate promotion.

**Implemented:** symlink-safe atomic credential persistence at `0600`; correctly typed numeric `--set` values; application rolling rollout maxUnavailable 0/maxSurge 1, multi-replica PDB and preferred pod spreading; readiness-503 + WS 1012 on SIGTERM; mandatory real PostgreSQL replica drain CI and optional KIND API-server dry-run over four Kubernetes configurations.

**Evidence:** TypeScript/Vite build PASS, backend 474/474 and web 65/65 Node tests PASS; 13 Kubernetes focused tests PASS. Python 1122/1122 PASS in four independent test groups; no GitHub CI evidence on current changes. No new remote CI, KIND or production HA acceptance yet.

**Open:** physical ARM64 and rootless Podman, actual Kubernetes RWX/ingress/ClamAV/multi-node failover, independent operational SLO, external providers, assistive technologies and GDPR/AGID reviews.

# Quorivio 0.1.0-dev — RC cycle 22: verified 79% and optional multi-architecture runtime acceptance (29 October 2026)

**Formal RC score 79.0% (+2.0 pp), 47 gates (30 accepted / 17 partial).** Maintainer confirmed commit `caf6331f15ccf39c218791503b8c6d0ca3503dce`; standard CI 40917736867 PASS, full CI 40918620911 PASS (quality, Docker build, Firefox/WebKit; no publication). The verified technical scopes independently closing B1-RECONNECT and D2-ENCRYPTED-DR are traced to quality job 123605484902 and distinct from earlier B1-WS and D2-DR scopes. They **do not close** the parent production/operator gates B1/D2. Full trace: `docs/validation/RC_CYCLE22_REMOTE_ACCEPTANCE_AND_OCI_20261029.json`.

**New uncommitted runtime acceptance:** optional multi-architecture OCI image build and execution with emulated ARM64, PostgreSQL 18 and HTTP readiness under Docker. It has *not been run on GitHub*, not credited to RC, and is not native ARM64/rootless Podman/Kubernetes acceptance. See `docs/OCI_MULTIARCH_RUNTIME_ACCEPTANCE.en.md`. Strict RC is not ready. CI must run with `runtime_arch_test=true` only after maintainer commit; no image is published. The user controls commit/push/tag.

**Local validation:** API/web TypeScript and Vite builds PASS, 474/474 backend and 65/65 frontend Node tests PASS; all 1,105 Python tests PASS across four disjoint verified test ranges (330 + 350 + 250 + 175); current source, staged Git index and cumulative ZIP checksum verification PASS. No Docker engine is available locally, so the new OCI runtime smoke is not claimed as executed.

---

# Quorivio 0.1.0-dev — RC cycle 21: mounted encrypted DR mirror (29 October 2026)

**Formal completion remains 77.0%.** 45 gates (28 accepted, 17 partial). Previous GitHub Full CI 40855898307 on commit `244945b1`; new cycle 21 code is not yet committed or remotely verified. User manages commit/push/tag and Docker publication.

**Implemented:** `tools/backup_mirror.py` fail-closed `push`/`verify` of already-encrypted `.qenc` archives to an explicit pre-mounted filesystem (never local fallback after unmount), with owner-only source, destination and receipt, AES-GCM and inner-manifest verification before publication, SHA-256 parity and no overwrite. No keys copied, no plaintext on mirror; verification staging MUST use a separate encrypted 0700 workspace supplied by the operator. 12 real cryptographic/negative tests and 5 RC contract tests. GitHub PostgreSQL 18 backup/restore acceptance now copies a rotated archive to a separate `/dev/shm` tmpfs, restores to a fourth isolated database and checks schema, row counts and private assets. Documentation IT/EN added (`docs/DR_MOUNTED_ENCRYPTED_MIRROR.*`). Existing operator commands and archives remain compatible.

**Pending:** new GitHub Full CI, physical offsite independence, representative network/outage and restore exercises, separate key custody, actual RPO/RTO measured and independent operational/legal approval. **Do not count mounted tmpfs as production offsite.** No new formal RC acceptance granted until new evidence. Cycle 20 SHA-256 receipt remains historical and immutable; cycle 21 uses a new inventory.

**Local validation:** TypeScript/Vite build PASS, Node API 474/474, Node web 65/65; Python 1,099 tests PASS in four disjoint chunks (360+170+170+399), and 14/14 mirror tests retested after the final mirror-volume key/workspace guard. The monolithic suite timed out in this container; isolated partitions passed. Source/Git-index/ZIP verification is recorded in the cycle-21 inventory.


---

# Quorivio 0.1.0-dev — RC cycle 20: authenticated backup retention and legal holds (29 Oct 2026)

**Formal RC score: 77.0% unchanged.** 45 gates, 28 accepted, 17 partial. This cycle closes a *code-level security gap*, but does not claim production DR recovery, GDPR legal approval or a new externally verified RC gate. Last GitHub Full CI 40855898307 / commit `244945b1c79c5a7b20e8f743bd5646e041bade00`. User will commit later; no commit/push/tag/image publication by the assistant.

**Implemented:** retention dry-run remains the default. Destructive `--apply` now REQUIRES an owner-only legal-hold registry, one or more private encryption keys (including rotated generations), a 0700 workspace on encrypted storage and explicit confirmation. The command first authenticates **every** sealed AES-256-GCM archive and its inner backup manifest, including older deletion candidates; it refuses any missing key, corrupted newer backup, unsafe hold registry or modified archive set before any deletion. Holds are always preserved and *not counted* toward `min_keep` ordinary recoverable snapshots. The PostgreSQL 18 DR CI test now exercises retention against real sealed backups from old and rotated keys, including an explicit hold and a later guarded prune. Updated Italian/English operator procedures. No automatic pruning enabled.

**Local validation: Python unittest discovery 1,081/1,081 PASS, including conversion HTTP, encrypted-backup retention and historical receipts; current manifest/Git-index/ZIP parity verified during packaging.** Real PostgreSQL 18 exercise and build/integration require the next GitHub Full CI; independent D2/D6 operational, offsite, compliance, legal review and RPO/RTO testing remain open. See `docs/DR_REHEARSAL_AND_RETENTION.en.md` and `.it.md`.

---

# Quorivio 0.1.0-dev — RC cycle 19: DR rehearsal + guarded retention (29 Oct 2026)

**Formal RC remains 77.0%:** 45 gates, 28 accepted, 17 partial. Last independently verified GitHub Full CI: [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307), commit `244945b1c79c5a7b20e8f743bd5646e041bade00`. Current development is local and **does not change RC gate credit** until a fresh Full CI and required independent acceptance. No automatic commit/push/tag/release.

**This cycle implements:** `secure_instance_backup.py drill` authenticates and validates the encrypted archive, checks backup age against an optional pre-restore threshold, performs a guarded restore into an empty database/assets target, and atomically writes an owner-only, credential-free JSON receipt with elapsed *command* duration and threshold results. A missed time threshold is reported after the restore (it does not roll data back). `backup_retention.py` provides owner-only `.qenc` archive policy with default dry-run, minimum preserved copies and explicit confirmation required for deletion; never deletes key files. CI adds a *third disposable PostgreSQL 18 database* restored from an authenticated key-rotated envelope, compares schema/rows/assets, and publishes sanitized technical evidence (7-day retention). New documentation: `docs/DR_REHEARSAL_AND_RETENTION.en.md` and `.it.md`.

**Security boundary:** restore can temporarily hold plaintext only in the explicitly operator-provided 0700 encrypted staging volume; its cleanup is not SSD secure erase. Retention is never automatically enabled. Technical backup age is not actual data loss (RPO); isolated restore command timing is not end-to-end RTO. Key escrow, independent offsite copies, failure injection, deploy/cutover timing, legal retention and actual production sign-off remain outstanding (D2/D6).

**Validation:** full Python unittest discovery **1069/1069 PASS**; CI YAML parsed; source/Git-index SHA-256 verification PASS. Detailed report in `docs/validation/RC_CYCLE19_DR_REHEARSAL_LOCAL_20261029.json`. No new GitHub Full CI verification has yet been performed on this code. No TypeScript application changes.

---

# Quorivio 0.1.0-dev — RC cycle 18: integrated encrypted disaster recovery (29 Oct 2026)

**RC score remains 77.0%** (45 gates: 28 accepted, 17 partial; strict RC blocked). Baseline confirmed commit `244945b1c79c5a7b20e8f743bd5646e041bade00`; latest prior verified Full CI [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307). New code is local-only until the maintainer commits and runs a fresh Full CI.

**Implemented:** `tools/secure_instance_backup.py` integrates encrypted `backup`, `verify`, `rotate`, `restore` with fail-closed owner-only work directory validation and no persistent published raw backup. `backup_envelope.rotate` has been redesigned to re-encrypt verified AES-256-GCM streaming chunks without staging a plaintext archive on disk; wrong old key/tampering/same key leaves no published ciphertext. The PostgreSQL 18 CI DR acceptance now creates and restores a second disposable database using the new integrated operator workflow, checking schema, rows, assets, key refusal and workspace cleanup. Docs: `docs/DR_SECURE_WORKFLOW.en.md` / `.it.md`. Existing legacy tar.gz backup/restore remains supported.

**Validation:** workflow YAML parsed, focused encrypted backup tests passed; 1,048 Python tests PASS across 3 separately executed groups (944 + 3 + 101); a monolithic local run timed out in the converter HTTP group. Current SHA-256 manifest and Git-index/ZIP parity are checked before package release. No new TypeScript application files modified. The local build attempt is not credited because the offline npm dependency set lacks type definitions. Local database/Podman/production restore tests cannot substitute for GitHub Full CI or an independently reviewed DR exercise.

**Still required for D2/D6:** fresh GitHub Full CI with PostgreSQL 18, independent representative restore drill and measured RPO/RTO, externally managed key custody/rotation, operational retention, legal/compliance acceptance. No feature promoted or percentage increment without valid evidence.

---

# Quorivio 0.1.0-dev — RC cycle 17: 77.0%, October 29, 2026

**Completed locally (no new release points):** streaming AES-256-GCM authenticated envelope for existing PostgreSQL/asset archives, owner-only random key files and private no-overwrite atomic output; explicit wrong-key/tampering refusal, key rotation, bilingual operational procedure, and full disposable PostgreSQL restore CI integration. Historical cycle-16 checksum receipt remains immutable, current cycle-17 integrity inventory and Git-index gate added. Production backup/restore and key custody/rotation remain external obligations (D2/D6); strict RC NOT READY.

**Baseline:** latest maintainer-confirmed commit `244945b1c79c5a7b20e8f743bd5646e041bade00`, verified Full CI 40855898307. Changes in this cycle are not yet in a verified GitHub run. Formal score **77.0%, no increase** (45 gates, 28 accepted, 17 partial). See `docs/DR_ENCRYPTED_BACKUPS.en.md` and `docs/validation/RC_CYCLE17_ENCRYPTED_DR_LOCAL_20261029.json`.

**Final local verification:** Python 1031/1031 PASS, cryptography backup/rotation and existing backup safety contracts PASS, workflow YAML PASS; latest current-source/Git/ZIP inventory to be verified at packaging. No fresh PostgreSQL encrypted restore or Node build on new package; GitHub CI pending.

**Integrity delivery:** 814 source hashes plus current manifest, exact Git-index parity and all 815 cumulative ZIP members PASS.

---

# Quorivio 0.1.0-dev — RC cycle 16: 77.0% (+2.0 pp), October 29, 2026

**Verified baseline:** `244945b1c79c5a7b20e8f743bd5646e041bade00`, GitHub Full CI [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307) SUCCESS, quality `123386671138`, native Firefox/WebKit `123389289779`, container `123389289637`. Docker publication skipped. No assistant commit/push/tag.

## Previously green, newly reconciled bounded proofs

- **A1-NATIVE-REACT-ENTRY (2 weight):** full built React dashboard/editor singleton preview open and view switching under native Firefox/WebKit at 1440/390px, distinct from Chromium canvas interaction and CSS geometry.
- **A4-NATIVE-REACT-FOCUS (1):** built React dialog background inert and invoker focus restored on native browser engines, distinct from standalone TypeScript modal and Chromium-only focus.
- **C1-RECOVERY-UI (1):** built React Chromium recovery URLs (fragment and legacy), no token persistence, confirmation, validation and retries, distinct from real PostgreSQL/SMTP API recovery; mocked UI transport does not certify providers.

These **4 weight points** moved from parent partial gates to the three scoped accepted gates. With the unchanged 100-weight model this yields **75.0% → 77.0%, +2.0 pp**, 45 gates, 28 accepted and 17 partial. Strict RC NOT READY; independent criteria remain outstanding.

## New code, no points before fresh CI

1. **Real two-replica PostgreSQL/WebSocket reconnect:** after committed vote, disconnect participant on A and reconnect on B; assert immediate current view, private result and presence isolation, idempotent vote and propagation of later activity/session closure.
2. **Full React focus probe:** external programmatic focus attempt while modal is open; focus must stay inside and inert must restore on close across native browsers.
3. **CI integrity:** retain the immutable cycle-14 SHA-256 manifest and introduce an exact Git-index/source/ZIP cycle-16 inventory; do not disable secret scanners.

**Pending independent acceptance:** NVDA/VoiceOver/TalkBack and physical devices, Office/PPTX and pixel-parity corpus, actual SMTP/OAuth providers, native ARM64/Podman rootless/Kubernetes/RWX/ClamAV installations, GDPR/AGID/security review and production DR operations.

**Local verification:** full Python unittest discovery **1016/1016 PASS**, Python syntax, Git-index integrity, YAML syntax and full ZIP SHA-256 checks PASS. The offline container cannot install Node workspace dependencies or run PostgreSQL replicas/Firefox/WebKit, so the new source changes are NOT validated by a fresh TypeScript/Node build or native/DB acceptance here. Re-run GitHub Full CI with `browser_test=true`, `cross_browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`, `rc_strict=false`. Fixed version `0.1.0-dev`, EUPL-1.2. See `docs/validation/RC_CYCLE16_GITHUB_VERIFIED_RECONCILIATION_20261029.json`.

---

# Quorivio 0.1.0-dev — RC cycle 14: 75.0% (+1.0 pp), October 29, 2026

**Last confirmed commit:** `cf49c3e1d3e58d4ec4d65862a92b742348a11435`. Standard `40846201940` and Full `40847463104` **SUCCESS**. Full native Firefox/WebKit job `123360950163` verified real TS modal and CSS stage desktop/mobile. Narrow accepted A3-NATIVE-STAGE and A4-NATIVE-MODAL, 1 point each moved from partially accepted parent gates (net +1.0 pp). 42 gates, 25 accepted, 17 partial. Physical device, screen-reader, pixel-fidelity and independent approvals remain unverified; strict RC not ready.

**New local development (not credited):** native CI job now exercises actual built React dashboard/editor preview on Firefox/WebKit in addition to TS/CSS tests. Local Chromium build regression PASS; native execution pending new commit/CI. Historical inventories unchanged; cycle-14 SHA-256 package inventory and bilingual receipt added. No commit/push/tag/publish by assistant.

**Next:** maintainer commits one cumulative ZIP; full CI with browser and cross-browser enabled, capacity enabled, Docker publication disabled. Inspect browser errors and repair before any further score promotion. See `docs/RC_CYCLE14_NATIVE_BROWSERS_VERIFIED.en.md`.

**Local verification:** TypeScript/Vite PASS; API Node 474/474, Web Node 65/65, Python 1008/1008, Chromium actual React 1440/390 and focus/stage 1440/390 PASS; new native React Firefox/WebKit CI pending.


---

# Quorivio 0.1.0-dev — RC cycle 12: 74.0% (unchanged), October 29, 2026

**Baseline:** cycle-11 RC 74 cumulative archive (782 files). Fixed version 0.1.0-dev, EUPL-1.2. No automatic commit, push, tag, Docker publication or release.

1. **Modal/editor accessibility:** the production TypeScript focus manager now includes contenteditable and summary controls in the keyboard cycle, skips negative tabindex, and provides a reversible empty-dialog fallback focus anchor; existing inert/ARIA, Escape and focus restoration behavior stays intact.
2. **Real browser-engine CI:** opt-in `cross_browser_test=true` adds native Playwright Firefox/WebKit acceptance at 1440px and 390px of actual TS focus logic, public 16:9 CSS, and built React dashboard/editor rehearsals. Failure diagnostics are captured. Native Firefox/WebKit not available/tested locally; no Chromium fallback.
3. **Independent acceptance:** bilingual operator protocol and JSON template record each of the 17 partial gate residuals, required environment, reviewer and proof. A generated checklist is not proof or approval.
4. **Historical integrity:** cycle-11 hash manifest remains an immutable snapshot while cycle-12 validates the currently packaged sources and ZIP with grouped SHA-256 values, without weakening secret scanning.

**Local verification:** backend TypeScript, frontend/Vite PASS, 474 API Node tests, 65 web Node tests, 1000 Python tests and native Chromium + actual built React at desktop/mobile PASS. Firefox/WebKit, physical devices, assistive technologies, live PostgreSQL on this revision and fresh GitHub CI remain pending. Previously green run 40717525524 applies only to prior commit f6738592.

**RC matrix:** 74.0% unchanged; 40 gates, 23 accepted, 17 partial; release-candidate strict gate remains blocked. Next manual workflow: `browser_test=true`, `cross_browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`, `rc_strict=false`. See `docs/RC_EXTERNAL_ACCEPTANCE_PROTOCOL_20261029.en.md`.

---

# Quorivio 0.1.0-dev — RC cycle 11: 74.0% (unchanged), 29 October 2026

**Source:** complete RC cycle-10 ZIP (775 files), with no user commit after the last referenced GitHub full run. **Version:** 0.1.0-dev; **license:** EUPL-1.2. No code was pushed or images published by the assistant.

## Complete technical hardening batch

1. **Password-reset bearer delivery:** new SMTP recovery messages link to a `#reset_token=...` URL fragment rather than placing the secret into the HTTP path or query. A fragment is not transmitted with the document request, reducing exposure in reverse-proxy access logs and HTTP Referer. The React client still accepts legacy `?reset_token=...` links previously delivered; both variants are consumed immediately and sanitized from history. Neither bearer is stored in local/session storage. The 20-minute single-use token expiration and server-side SHA-256 storage are unchanged.
2. **Real PostgreSQL/SMTPS acceptance upgraded:** the existing disposable, real-PostgreSQL and SMTPS integration test now asserts that newly generated recovery links use a fragment-only bearer and rejects a query-string token. Loopback HTTP remains permitted *only* for the protected disposable CI fixture; public HTTPS is enforced by this fixture. Actual provider link rewriting, email deliverability and native mobile mail clients are not yet independently tested.
3. **Modal focus containment:** in addition to Tab/Shift+Tab and Escape, a `focusin` capture handler immediately restores focus if a script or assistive navigation attempts to leave the open rehearsal modal. The handler is removed on cleanup. Chromium tests confirm interaction, focus return and portal reparenting at 1440/390 px. Screen-reader certification is **not** claimed.
4. **Immutable historical integrity proofs:** cycle-10's SHA-256 inventory remains a historical snapshot and is no longer erroneously checked against the evolving cycle-11 source tree. Current source and new ZIP are instead verified exhaustively by `verify_rc_cycle11_inventory.py`, reassembling eight-by-eight hash groups. Older receipts are preserved and checked for format/integrity, not rewritten. This avoids misleading CI failures on legitimate source edits.

## Local and remote evidence boundaries

Local: backend API TypeScript/frontend TypeScript/Vite build **PASS**; Node API **474/474**, web **65/65**, Python **989/989 before final new inventory regression**, real React Chromium recovery **4/4** (legacy and fragment variants at 1440/390), rehearsal keyboard and dynamic portal Chromium **4/4**. The new report/inventory tests are run separately before packaging and the full suite is rerun after adding them.

Latest prior green GitHub Full CI: [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), attempt 2 on commit `f6738592c648bc620e01b92d2bbaa6b90b459287`. It confirms the previously credited automated areas but **does not validate this uncommitted batch**. A new full GitHub run, real SMTPS/PostgreSQL recovery link acceptance, external Firefox/WebKit and accessibility/physical-device/operator tests remain required.

**Formal RC score: 74.0%, +0.0 pp (40 gates, 23 accepted, 17 partial; strict RC blocked).** These new fixes cannot be credited prior to GitHub verification and remaining external acceptance. To increase completion, prioritize closing or independently accepting the 17 partial gates, not repeatedly subdividing them.

**Next CI:** `workflow_dispatch` with `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`; inspect all browser, PostgreSQL/SMTPS, security, image, manifest and Kubernetes steps. Review the GitHub result, then reconcile only newly proven gate scopes. No automated commit/push/tag/release/image publication.

**Evidence:** `docs/RC_GATE_MATRIX.json`, `docs/validation/RC_CYCLE11_SECURITY_AND_FOCUS_LOCAL_20261029.json`, `docs/validation/RC_CYCLE11_PACKAGE_INVENTORY_20261029.json`.

---

# Quorivio 0.1.0-dev — RC cycle 10: 74.0% (+3.0 pp), 29 October 2026

**Baseline:** cumulative cycle-9 RC 71.0% archive; original 768 packaged files preserved. No automatic commit, tag, push or Docker publication.

## Verified evidence reconciliation

Previously-green GitHub Actions run [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), attempt 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`, quality job `123073117101` supplies distinct bounded automated proofs which were still aggregated in broad partial gates:

- **A1-EDITOR-INTERACTION** (2): Chromium canvas interactions, pointer/keyboard context controls and group editing. The parent **A1** remains partial (4) for independent visual/operator and multi-engine/mobile/device sign-off. Not the autosave/CAS proof already credited under A3-AUTO, or the thumbnail contract under A2-ORDER.
- **A3-GEOMETRY** (2): Chromium editor, rehearsal and public slide 16:9 coordinate fidelity at desktop/mobile, accessible reading mode; parent **A3** remains partial (2) for representative pixel comparison, Office corpus, browser engines and physical device review. Not text persistence/WYSIWYG (A3-AUTO) or modal focus (A4-FOCUS).
- **D3-K8S-GENERATOR** (1): repeatable Kubernetes wizard/worker manifest and fresh-secret generation checks; **D3** residual 1 partial for ARM64 execution, rootless Podman and deployed ingress/storage/ClamAV acceptance. Not D3-IMAGE's image build/scan.
- **D4-CONVERTER-BOUNDARY** (1): executable conversion/hostile-input and file-publication regressions, distinct from D4-SCAN supply-chain credential/vulnerability checks; **D4** residual 2 partial for independent pentest and deployment threat review.

All 100 weight points remain conserved. **71.0 → 74.0%**, gates **36 → 40**, accepted **19 → 23**, partial unchanged **17**. A bounded technical pass is *not* external or production acceptance; strict RC remains blocked.

## Functional changes — local-only, no RC points

The password-reset confirmation page is now a real accessible HTML form with a labelled heading and native Enter-to-submit; mismatch validation, single in-flight POST and retry behavior remain intact. When a late React portal is moved from the background into an open preview, its previous `inert` / `aria-hidden` state is restored immediately, and moving it outside isolates it again. This prevents reparented UI from becoming unusable. Chromium checks exercise both cases on desktop 1440px and mobile 390px.

**Local verification:** backend/frontend TypeScript and Vite build PASS; 474/474 backend Node tests, 62/62 frontend Node tests, 984/984 Python tests, Chromium recovery, modal portal and focus tests 1440/390 PASS. Real SMTP/PostgreSQL on this uncommitted code and a new GitHub full run **not performed**. Firefox/WebKit, independent AT, actual mobile devices, production deployment and external reviews remain open.

**Next:** maintainer commit; manually run opt-in `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`. Only then credit new-source GitHub evidence. No release candidate sign-off yet.

**Receipts:** `docs/RC_GATE_MATRIX.json`, `docs/validation/RC_CYCLE10_VERIFIED_GATE_RECONCILIATION_20261029.json`, grouped SHA-256 package inventory.

---

# Quorivio 0.1.0-dev — RC cycle 9: 71.0% (+3.0 pp), 28 October 2026

**Baseline:** cumulative cycle-8 ZIP (RC 68.0%); all previous implementation preserved. **Version:** `0.1.0-dev`, license EUPL-1.2.

## Verified gate reconciliation (not speculative)

The complete GitHub Actions [run 40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), attempt 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`, production quality job `123073117101`, has already passed. The original matrix still bundled these independently exercised **bounded technical** areas into broad partial gates. Each parent retains independent/hardware acceptance obligations, and exactly 2 weight points are moved from it to one accepted subgate:

- **A2-ORDER** (2): desktop/mobile Chromium editor thumbnail filmstrip, pointer controls and keyboard reorder contracts. Parent A2 remains partial (4): pixel fidelity, cross-browser native DnD and real device review outstanding.
- **A4-FOCUS** (2): real TypeScript/React Chromium modal accessible focus trap at 1440/390, dynamic portal `inert`/ARIA isolation and focus restore. Parent A4 remains partial (4): NVDA/VoiceOver/TalkBack, actual touch/keyboard and WCAG/AGID review outstanding.
- **B3-QUESTION-STATS** (2): real PostgreSQL 18 three independent questions, scoped presenter-only statistics, revisions and two-participant idempotency. Parent B3 remains partial (2): independent browser/device and assistive-technology acceptance outstanding.

This evidence is **separate** from the earlier A3-AUTO editor persistence, B3-AUDIENCE QR/ballot/moderation and other accepted subgates. All weights still sum to 100. 33 → 36 gates, 16 → 19 accepted, 17 partial unchanged. **68.0 → 71.0 (+3.0 percentage points)**. The strict RC readiness gate remains false.

## Implemented in this uncommitted batch — no scoring credit yet

Password reset now requires matching password and confirmation fields, enforces at least 12 characters, prevents a second submit during the first in-flight POST and preserves retry after a failed/expired token without restoring the bearer to the URL. The existing browser no-referrer and history sanitation remain. The real compiled React Chromium fixture at 1440/390 validates mismatch rejection, synchronously duplicated clicks (one request), error/retry, success, and non-persistence of the token. It is wired to the opt-in CI but **not yet verified by a new GitHub run**.

**Local tests:** backend/frontend TypeScript + Vite build PASS; 474/474 backend Node; 62/62 frontend Node; 979/979 Python; Chromium at 1440/390 PASS. No local PostgreSQL server, physical device tests or Firefox/WebKit checks were claimed.

**Next:** maintainer commit, full GitHub opt-in `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`; then operator-independent cross-browser/device/AT, production Kubernetes/RWX/ClamAV and legal/GDPR reviews. No automated commit/push/tag/image publication.

**Evidence:** `docs/validation/RC_CYCLE9_VERIFIED_GATE_HARDENING_20261028.json`, `docs/RC_GATE_MATRIX.json`.

---

# Quorivio 0.1.0-dev — cycle 8, verified RC 68.0% (+1.0 pp), 2026-10-28

**Evidence:** GitHub run [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), attempt 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`: quality, container build and manually requested publication all SUCCESS. The existing PostgreSQL 18 + TLS SMTP recovery step passed. Reviewed and accepted bounded `C1-RECOVERY` (2 points) by taking 2 points of weight from residual C1; strict RC remains blocked. **68.0%, 33 gates (16 accepted, 17 partial)**; no new local-only controls accepted. New development consumes one-time reset tokens from the URL into React state, removes the token from browser history and blocks referer exposure; unit/Chromium tests and opt-in CI wiring added. Local build/API Node 474/Web Node 62/Python 975 and Chromium 1440/390 PASS. **The new code requires fresh GitHub verification.** See `docs/RC_RECOVERY_CYCLE8_20261028.en.md` and `docs/validation/RC_RECOVERY_CYCLE8_20261028.json`. No commit/push/tag/publish by assistant.

---

# Quorivio 0.1.0-dev — Duplicate rehearsal modal and mobile toolbar hotfix (2026-10-28)

**GitHub source:** Extended CI [40689633215](https://github.com/desalvo/quorivio/actions/runs/40689633215), commit `8899c24155473ab8ff88cfa1ba767aa949be1ded`. Quality gate failed at `tools/ci_browser_editor.py`: strict mode found **two body-level rehearsal dialogs**, both `inert` and `aria-hidden`. Docker build and PostgreSQL integration were skipped; the last verified full-green CI remains 40638652838.

**New cumulative uncommitted fix:** Session dashboard no longer instantiates the rehearsal when the nested editor is active; the editor remains the only owner for unsaved draft previews. Preserve the body-level portal. Chromium acceptance rejects duplicate dialogs and checks the hidden background using a DOM locator, not a role query (inert correctly removes background nodes from accessibility queries). Fix toolbar height/stacking on mobile so wrapped mode buttons remain clickable. Add production-bundle offline Chromium regression (1440/390 px) for dashboard and editor launch, exactly one accessible dialog, side-by-side mode changes, close, focus restoration; opt-in CI now runs it before the full fixture.

**Local verification:** API/Web TypeScript/Vite build PASS; 474 backend Node and 58 frontend Node PASS; 5 new and 3 existing portal Python tests PASS; Chromium executes built React against isolated fixture on desktop/mobile PASS. Full Python converter suite timed out and authenticated app/PostgreSQL Full CI are pending. **RC score remains 67.0%, 32 gates: 15 accepted, 17 partial; NOT RC ready.** See `docs/validation/RC_REHEARSAL_SINGLETON_CI_40689633215.json`. No assistant commit/push/tag/image publication.

---

# Quorivio 0.1.0-dev — Rehearsal accessibility CI hotfix 40652684000 (2026-10-28)

**Latest user-confirmed commit:** `1a0bea5918098af52fdf9958b8e8e664d09c11d5` (previous 67% cumulative baseline). Opt-in extended CI failed at Chromium editor UI: the two-pane rehearsal was visible in its saved screenshot but the browser could not locate its accessible `dialog` role. Downstream PostgreSQL and container jobs were skipped in this run.

**New uncommitted cumulative fix:** Portal the existing `SessionRehearsal` from editor/dashboard into `document.body`, outside branches isolated by modal `inert`/`aria-hidden`. Chromium mock application acceptance now asserts role visibility, direct body parent, no inaccessible ancestors, dual geometry, focus restoration; isolated real focus-module Chromium suite checks the body-portal scenario at desktop and mobile widths. Updated legacy cookie/tooltip portal-count contract for the third portal.

**Local evidence:** TypeScript/Vite build PASS; backend 474 Node tests PASS; frontend 58 Node tests PASS; targeted 10 Python portal tests PASS; offline Chromium real focus module PASS at 1440/390 px. Authenticated app Chromium/PostgreSQL and full Python suite remain unverified on the new code pending Full CI. See `docs/validation/RC_REHEARSAL_ARIA_PORTAL_CI_40652684000.json`.

**Verified RC score unchanged: 67.0%, 32 gates (15 accepted, 17 partial); strict RC NOT READY.** No credit from failed CI, no assistant commit/push/tag/image publication.

---

# Quorivio 0.1.0-dev — RC 67.0%: OAuth egress hardening and verified federated protocol gate (2026-10-28)

**Baseline:** last user-confirmed commit `a32ef78902a656262d346a0fa622604a4deda405`; all subsequent uncommitted cumulative changes retained, including password reset/MFA hardening. No automated commit/push/release.

**Locally implemented:** Facebook code exchange sends client credentials in POST form body, not query; Graph `/me` uses Bearer header with appsecret_proof but no access_token in query; redirects forbidden for token exchange and OIDC discovery/JWKS; configured callbacks must match their providers and contain no query or fragment; endpoint validation tightened. Deterministic stub-provider regression tests added. **New code has not run in GitHub CI and receives no RC point yet.** External OAuth providers and browser integration remain outstanding.

**Verified RC score: 67.0% (+1 point)** from an already-green Full CI `40638652838`, accepting only `C3-AUTO` (bounded PKCE/JWKS, OIDC provider/claim, social state and scope automated primitives), while `C3` stays partial awaiting real provider browser acceptance. **32 gates: 15 accepted, 17 partial; RC NOT READY**. Total gate weight remains 100.

# Quorivio 0.1.0-dev — 66.0% RC: real password recovery acceptance fixture, verified authentication subgate (28 October 2026)

**Cumulative uncommitted work:** last maintainer-confirmed commit `a32ef78902a656262d346a0fa622604a4deda405`; all previous 65% features remain included. No assistant commit/push/tag/image publication.

**New CI work:** disposable PostgreSQL 18 + TLS SMTP password-recovery E2E verifies delivery and account-existence privacy, per-minute issuance, digest-only token persistence, concurrent one-use redemption, expiry, password rotation and revocation of two existing cookies. GitHub workflow step added; **new Full CI pending, no points awarded for this new test**.

**Verified gate reconciliation:** bounded `C1-AUTH` accepted only on prior green full CI `40638652838` for PostgreSQL authentication/user lifecycle, credential change, TLS SMTP MFA and session revocation; C1 residual still partial. **66.0% (+1), 31 gates: 14 accepted, 17 partial. Strict RC NOT READY.** See `docs/RC_PASSWORD_RECOVERY_AND_AUTH_GATE_20261028.en.md`.

**Credential hardening:** password reset and authenticated change-password now revoke outstanding MFA login/enrollment challenges atomically. Final local checks: API/Web build PASS, Node 468+58, Python 944; real PostgreSQL/SMTPS recovery acceptance pending.

---

# Quorivio 0.1.0-dev — 65.0% RC: synchronized timed rehearsal and bounded verified CI gates (28 October 2026)

**Uncommitted cumulative baseline:** last confirmed maintainer commit `a32ef78902a656262d346a0fa622604a4deda405`; includes all changes since the 63% ZIP. No assistant commit/push/tag/publish.

**New code:** timed quiz rehearsal countdown from page entry; presenter and participant share one deadline; changing preview modes does not restart it; late answers blocked at both UI and submission callback; multiple questions share the deadline; Timer widget uses the rehearsal clock. Page navigation and reset restart the trial. Added Node and Chromium offline desktop/mobile tests wired to opt-in workflow. **New full CI pending; no credit for uncommitted features.**

**Local verification:** production API/Web TypeScript/Vite build PASS, Node API **468/468**, Node Web **58/58**, full Python **940/940**, offline real Chromium 1440/390 desktop/mobile keyboard, submission and timer fixtures PASS. Authenticated new GitHub Full CI PENDING.

**Reconciled RC score: 65.0% (+2)** from previously green Full CI 40638652838 only. Bounded security scanning `D4-SCAN` and bilingual documentation presence `D5-TECHDOC` separately accepted, parent D4 and D5 still partial. **30 gates: 13 accepted / 17 partial. Strict RC NOT READY.** See `docs/RC_TIMED_REHEARSAL_AND_BOUNDARY_GATES_20261028.en.md`.

---

# Quorivio 0.1.0-dev — 63.0% RC: rehearsal submission parity and two previously verified automated subgates (28 October 2026)

**Cumulative uncommitted baseline:** last confirmed user commit `a32ef78902a656262d346a0fa622604a4deda405`; includes all pending work since 61% ZIP. No assistant Git mutation/publication.

**New implementation:** preview drafts remain separate from submitted answers, question stats update on local send only, page-wide one-shot reactions and widget ratings, local-only file selection (filename only), atomic topic-question cap and true submitted interaction count. New offline real Chromium script included in opt-in GitHub workflow. **New full GitHub CI pending; zero credit for new UI.**

**Locally verified:** backend 468/468, frontend 55/55, Python 934/934, API+Web build and five offline Chromium scripts PASS.

**Reconciled RC: 63.0% (+2)** based solely on completed green GitHub Full CI `40638652838`: bounded B3-AUDIENCE (browser/PostgreSQL participant) and D6-ERASURE (durable PostgreSQL deletion) now separately accepted. Their broad gates remain partial. **28 gates, 11 accepted / 17 partial; STRICT RC NOT READY.** See `docs/RC_REHEARSAL_SUBMISSION_PARITY_AND_GATE_AUDIT_20261028.en.md`.

---

# Quorivio 0.1.0-dev — 61.0% RC: accessible rehearsal isolation and verified profile lifecycle (28 October 2026)

**Uncommitted cumulative baseline:** last user-confirmed commit `a32ef78902a656262d346a0fa622604a4deda405`. All prior uncommitted topic-statistics and preview changes are retained. No commit/push/tag/image publication performed.

**New work:** real reversible `inert` and `aria-hidden` isolation of background branches while rehearsal modal is open; original focus, scroll and attributes restored. Offline real Chromium desktop/mobile acceptance expanded; opt-in actual editor API-fixture Chromium browser test added for side-by-side 16:9 preview and mode switch. **GitHub Full CI on new code pending.**

**Verified RC scoring: 61.0% (+1 point)**, 26 gates (9 accepted, 17 partial). `C4-PROFILE` bounded profile/photo PostgreSQL/Chromium acceptance is based exclusively on previously verified green runs `40638652838` and `40595463258`; residual C4 retains RWX/ClamAV and independent checks. Zero scoring credit for the new local-only rehearsal implementation. **Strict RC NOT ready.**

See `docs/RC_REHEARSAL_BACKGROUND_ISOLATION_PROFILE_GATE_20261028.en.md`.

---

# Quorivio 0.1.0-dev — 60.0% evidence-scoped RC audit and rehearsal keyboard accessibility (28 October 2026)

**User has not yet committed the prior 56% cumulative package.** Last confirmed commit `a32ef78902a656262d346a0fa622604a4deda405`; this cumulative update includes topic-statistics work and the new rehearsal keyboard focus/scroll lifecycle. No assistant commit/push/tag/release/publish.

**Implementation:** keyboard-trapped presenter, participant, dual rehearsal modal; Escape/Close restores trigger focus, locks/unlocks background scroll. New real offline Chromium keyboard acceptance at 1440/390px; wired into manual browser CI. API/web build PASS, Node 468+50 PASS, Python 921 PASS, offline Chromium geometry/reaction/WYSIWYG/keyboard PASS. New authenticated CI pending.

**Verified RC score: 60.0%** (56.0% baseline). Four narrowly bounded previously GitHub-verified engineering subgates were accepted: `B1-WS` (two-replica WebSocket), `C2-TLS` (disposable PostgreSQL/TLS SMTP MFA), `D2-DR` (disposable PostgreSQL DR), `D3-IMAGE` (multiarch build; **not** native ARM64 execution). Parent gates keep independent outstanding work; **25 gates, 8 accepted, 17 partial. NOT RC READY.** The new keyboard fix is **not credited** until future CI. See `docs/RC_REHEARSAL_KEYBOARD_AND_GATE_RECONCILIATION_20261028.en.md`.

---

# Quorivio 0.1.0-dev — verified full CI, topic results and RC audit (28 October 2026)

**Confirmed maintainer commit:** `a32ef78902a656262d346a0fa622604a4deda405`. **Full CI 40638652838: GREEN**, including PostgreSQL 18 historical migration, independent question E2E, Chromium editor/participants, 500 users, container build and security gates. **Image publication skipped; strict RC gate skipped.**

**Uncommitted changes in this package:** source-linked presenter-only Result widgets now support topic-question widgets using a dedicated count-only authenticated, scoped PostgreSQL endpoint; side-by-side participant rehearsal can locally submit up to ten topic questions, updating the presenter count without network writes. The API accepts only same-page eligible sources. No free-text topic questions or participant identifiers are exposed in result charts.

**Local evidence:** API/Web TypeScript+Vite build PASS; Node backend 468/468, frontend 50/50 and full Python 917/917 PASS. New GitHub CI remains to be confirmed for this package.

**Verified weighted RC progress: 56.0%** (previous 53.0%). Formula unchanged (accepted=100% weight, partial=50%); three narrowly scoped automatically verified gates (`A3-AUTO`, `B2-DB`, `B4-LOAD`, weight 2 each) split out of previously broad partial gates after successful GitHub Full CI. Original A3/B2/B4 retain partial status and all independent acceptance obligations. 21 gates, 4 accepted, 17 partial. **NOT RC READY.** No progress credit is given to the uncommitted topic result work.

**Still required:** rerun CI, Firefox/WebKit, physical devices, screen reader and independently reviewed visual parity, production-like DR/security and Kubernetes/Podman/ARM64 acceptance, real social SSO and GDPR/AGID reviews. No commit, push or image publication performed.

---

# Quorivio 0.1.0-dev — CI 40614893046 WYSIWYG acceptance hotfix (2026-10-28)

**Previous verified Full CI:** GitHub run 40595463258 (success), predates the present WYSIWYG/multi-question changes.

**Committed baseline:** `6f48c16593360efb8f74f4d07de81b4c46f4eae2` from GitHub push CI. The submitted ZIP baseline is the complete previous 693-file cumulative package; it is preserved. No new GitHub CI has run on this hotfix.

**Failure:** GitHub run 40614893046 failed the production quality gate in the Python unittest discovery step (910 tests, 4 failures), before final documentation/secret leak checks and container build. All four failures were legacy static assertions against the old read-only title input, rehearsal JSX, projection call shape, and a local variable name in the WYSIWYG caret-restore code. The old PostgreSQL Chromium title helper also targeted the now-removed input and needed a behavioral update.

**Implemented:** WYSIWYG `onFinish` on Enter/Escape wired for title/description/option and independent-question fields; palette clicks do not automatically abandon text edit mode. Updated the actual PostgreSQL-backed Chromium title editing helper to require the `contentEditable=false → true → false` lifecycle, confirm text and retain full concurrent autosave/merge expectations. Replaced the outdated pointer fixture with a desktop/mobile contextual-menu plus double-click regression. Blank rehearsal slides display their page title within the same shared 16:9 stage. Static tests now assert current observable contracts instead of obsolete source spelling.

**Locally verified:** API/Web TypeScript/Vite build PASS; Node backend 467/467 PASS; Node web 49/49 PASS; full Python suite 910/910 PASS (Python 3.13 here, CI uses 3.12); isolated Chromium 1440/390 PASS for real RichWidgetText formatting, IME and Enter commit, and pointer fixture. **Not verified:** fresh GitHub CI, actual PostgreSQL authenticated Chromium E2E on this code, real historical migration in the CI, Firefox/WebKit, real assistive technology and devices.

**RC score: 53.0%** per unchanged weighted gates: 1 accepted, 17 partial. No promotion based on only local tests. Next: user commit; standard CI, then Full CI `browser_test=true`, `publish_image=false`; preserve Docker publication opt-in. No commit, push, tag or image publication was performed by the assistant.

---

# Quorivio 0.1.0-dev — Question-scoped revisions and WYSIWYG hardening (28 October 2026)

Baseline archive: `quorivio-0.1.0-dev-rc-wysiwyg-independent-questions-cumulative.zip`; last user-confirmed commit `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9`. These are **uncommitted local changes**, not yet confirmed by GitHub Actions.

Implemented: question-specific revision selection from immutable existing PostgreSQL widget revision snapshots. Editing one independent question no longer reopens unrelated participants' answers or resets unrelated timed leaderboards. Added a PostgreSQL 18 transactional legacy-schema migration CI smoke test (TEMP table, historical default question ID, new uniqueness, rollback), and expanded real PostgreSQL HTTP acceptance (still pending CI). Fixed React `contentEditable` duplicate characters by giving the inline WYSIWYG editor ownership of its text DOM and deferring IME updates until `compositionend`; preserve selected styles and cursor without saving unsafe HTML.

Local evidence: TypeScript API/Web and Vite build PASS, backend Node **467/467**, frontend Node **49/49**, Python focused contract **6/6**, widget-focused Python **36/36**, real offline Chromium component acceptance **PASS on 1440px desktop and 390px mobile**, including Unicode composition and live styled projection. Complete Python suite timed out locally; neither new PostgreSQL acceptance nor the full authenticated GitHub CI has run. No commits, pushes, tags, releases or Docker publications.

RC accounting remains **53.0%** (1 accepted / 17 partial). Independent full browser/PostgreSQL proof, Firefox/WebKit, screen readers, physical devices and visual operator acceptance are still mandatory. Do not confuse completed implementation with release acceptance. Next run: `browser_test=true`, `publish_image=false`.

---

# Quorivio 0.1.0-dev — Editor, rehearsal and audience visual parity (2026-10-28)

**Baseline:** user commit `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9`, earlier successful Full CI `40595463258`. Changes in this cumulative archive have **not** been committed or verified by a new GitHub run.

Implemented shared projection-backed widget sample bodies in the editor; editable title/options on double-click; contextual add-choice; font face, size, text color and alignment in the palette; bounded API-validated character-range `textMarks` (plain text, no arbitrary HTML); unsaved-draft participant rehearsal launched from the editor with native fullscreen; 16:9 saved coordinates across preview and final audience on desktop/mobile; rectangular tooltips for both widget palettes; and opt-in network-free real Chromium CSS geometry regression.

**Local validation:** TypeScript API/web compilation + Vite build PASS; backend 454/454 Node PASS; frontend 38/38 Node PASS; focused Python 26/26 PASS; Chromium visual geometry 1440px and 390px PASS. Full Python suite locally timed out and is **not** certified.

**Still open:** post-commit Full CI (Chromium with real PostgreSQL), Firefox/WebKit and real hardware, independent pixel-level widget parity checks, screen readers, phone usability, fully visual rich-text WYSIWYG inside the currently plain edit input, and distinct multi-question blocks inside one widget. No RC gate promoted on this evidence alone. Global RC remains **53.0%** (1 accepted, 17 partial); release candidate not ready. No assistant commit/push/tag/image publication.

---

## 2026-10-27 — FULL CI green, GitHub evidence reconciled (documentation-only batch)

**Committed baseline:** `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9` — [full opt-in workflow 40595463258](https://github.com/desalvo/quorivio/actions/runs/40595463258) **SUCCESS**. Production quality gate, container build gate and production publication are all green. Standard CI previously passed at `0bb8fb7856727699384dfe51aea6ee6d961ea022`. This is the first successfully completed opt-in full Chromium/PostgreSQL acceptance on the current multi-widget duplication hotfix.

**Verified by GitHub Actions (not by fresh local execution):** desktop/mobile Chromium editor mock flows including group duplicate and destructive confirmation; network-loss/retry and autosave/reload; actual PostgreSQL Chromium editor PATCH/readback, stale CAS conflict, three-way merge and JSON export; audience QR join, votes, moderator, privacy and mobile touch; presenter avatar upload/anonymous audience display and private denial; real PostgreSQL auth and data erasure, SMTP TLS MFA, timed-widget concurrency, two-replica WS, database restore, vulnerability/leak checks and scanned container builds. The 500-user opt-in load passed with 500 independent participants and observer peak >=475, zero errors. The GitHub test log reports **877 Python tests** passed.

**Publication warning:** the workflow manually dispatched on this commit really pushed Docker Hub tags `desalvo/quorivio:sha-e2dc3a97bd15` and `desalvo/quorivio:latest` (digest `sha256:3d08b4262c178b1701120e47f4aae1b145242686f8a9d91d363f015c4e88080a`; multi-platform builds requested). No push was made by ChatGPT. Future package review must not assume opt-in publishing is disabled unless `publish_image=false` is selected in the workflow.

**RC gate decision:** 18 weighted gates (100 points), **1 accepted / 17 partial = 53.0%**, unchanged. The strict RC acceptance step was **skipped**; full automated tests do not certify independent visual, physical-device/assistive-technology, Firefox/WebKit, production-style DR, arm64/Podman/Kubernetes/ClamAV, GDPR or security operator signoff. Updated each gate's current outstanding criterion; no unsupported gate promotion or release claim. New machine-readable receipt: `docs/validation/RC_FULL_CI_GREEN_40595463258.json`. Run any next code changes through standard and opt-in CI; do not automatically republish images.

## 2026-10-27 — Full Chromium multi-widget duplication hotfix (uncommitted)

Baseline is user-committed SHA `f4d0a768b468a64654cc72a261eec22e7ae0c4ee`. Extended GitHub Actions run [40592859476](https://github.com/desalvo/quorivio/actions/runs/40592859476) FAILED at the opt-in Chromium editor acceptance. The prior header-hit-target fix **PASSED** desktop/touch browser smoke in GitHub. The next browser check in `tools/ci_browser_editor.py` expected five widgets after duplicating two of three, but observed three. Root cause: `duplicateWidgetSelection` always offset the group by 5%, overlapping existing widgets; `rejectWidgetCollisions` legitimately rejected the result even where another translation would fit. Fixed at the geometry layer: `insertWidgetGroupInFreeSpace` searches collision-free whole-group offsets, preserving sizes, rotations and relative positions, and refuses insertions only where no suitable free layout exists. Clipboard multi-paste now uses the same placement guarantee. Chromium fixture now explicitly observes rejected duplication alerts and explicitly accepts the required user confirmation for destructive group deletion. No force clicks or disabled collision checks.

Verified **locally**: TypeScript frontend/backend and Vite build PASS; backend Node 450/450 PASS; frontend Node 28/28 PASS (including 5 new placement regressions); Python canvas 27/27 PASS; Python Full CI contract 5/5 PASS. Local managed Chromium forbids browsing to `localhost` (`ERR_BLOCKED_BY_ADMINISTRATOR`); complete UI smoke could not be rerun locally, and no new GitHub workflow has tested the fix. Full Chromium and subsequent real PostgreSQL browser checks **remain open**. No RC gate promotions; global RC score **53.0%**, candidate **NOT ready**. Docs/report: `docs/validation/RC_FULL_CHROMIUM_GROUP_DUPLICATE_20261027.json`. No commits, pushes, tags, Docker publishing or releases performed.

## 2026-10-27 — Full Chromium header interception hotfix (not committed)

The maintainer committed the prior Gitleaks manifest hotfix as GitHub SHA `0bb8fb7856727699384dfe51aea6ee6d961ea022`. Push CI `40588408394` **SUCCESS**, including standard quality, frontend/backend, PostgreSQL lifecycle and container build (production publication skipped). Manual extended run `40589103128` **FAILED solely at the opt-in Chromium editor UI acceptance step** (`tools/ci_browser_editor.py:106`): `editor-mock-header` intercepted the real pointer on the contextual button `Strumenti di selezione e allineamento` after the artboard partially overlapped the header; downstream browser PostgreSQL acceptance was not executed. CSS now uses viewport-safe fixed anchors for background selection and two arrangement panels; no `force=True`, JS clicks, or weakening of CI. A NEW desktop/touch real-browser offline fixture intentionally places the artboard under the header; it **fails using the former CSS and passes with the fix**. Shared pointer helper now fails fast on real DOM hit-test obstructions, and the Full CI executes the fixture before the full editor browser suite. Local API/web TypeScript build PASS; Node backend 450/450 PASS, frontend 23/23 PASS; isolated Chromium regression and three previous preflights PASS; 5 targeted Python regressions PASS; complete Python suite local timed out (not counted as PASS). **Formal RC score remains 53.0%; 0 additional gate promotions; RC not ready.** Commit/push/tag/release and Docker publishing remain under maintainer control. Report: `docs/RC_EXTENDED_CHROMIUM_HEADER_FIX_20261027.en.md`.

## 2026-10-27 — GitHub run 40583756455 security-scanner manifest hotfix (post-5bd6377)

GitHub push CI 40583756455 (5bd6377) compiled frontend/backend and passed enabled Node, PostgreSQL 18, MFA SMTP, distributed WebSocket, recovery, audit and Python tests; the only failure was **Detect credential leaks**: 22 GitLeaks `generic-api-key` false positives in historical raw SHA-256 manifest. Converted 634 digests to lossless eight-by-eight hex words, added fail-closed validator and five regression tests. No security exclusions or gate bypass. New GitHub CI **PENDING**. Opt-in Chromium still not executed in this run. **Overall RC 53.0%, no promotion; RC not ready.** See `docs/RC_GITLEAKS_SHA256_MANIFEST_HOTFIX_20261027.en.md`.

## 2026-10-27 — CI compile hotfix verified locally (post-6395b0b)

See `docs/RC_TYPESCRIPT_WIDGET_FILL_HOTFIX_20261027.en.md` and `docs/validation/RC_WIDGET_STYLE_TYPECHECK_20261027.json`. Backend/frontend `tsc`, Vite production build **PASS**; 450 API + 23 web Node unit tests **PASS**; 7 isolated Chromium preflights **PASS**. Removed silent image transparency/render drift and missing inspector delete confirmation; API union/validator aligned for participant counter and results views. Real PostgreSQL browser/duplicate isolation acceptance, full Python suite, GitHub CI rerun and external accessibility review **PENDING**. **RC remains 53.0%; no gate promoted.**

## 2026-10-27 — Rich widget styles and closed-session duplication (uncommitted)

See `docs/RC_WIDGET_SHAPES_CLOSED_DUPLICATION_20261027.en.md`: session duplication from closed sources with owner/collaborator authorization, draft with new joining identity, media remap without participant data; multi-shape independent alpha/gradient/image fills, magnetic placement, collision checks, delete confirmation, contextual quick palette and useful widget previews. GitHub real-browser/PG acceptance PENDING; RC **53.0%** unchanged.

## 2026-10-27 — Dashboard/Editor widget appearance and contextual UX (uncommitted)

See `docs/RC_DASHBOARD_WIDGET_APPEARANCE_20261027.en.md`. Authenticated owner/collaborator chips, icon-only contextual widget menu, fully visible background/border controls for all widgets and consistent editor/projection/participant styling; redundant legacy dashboard removed, advanced live controls retained. Node API 447, Node web 15, Python 856 tests PASS in initial full run; isolated Chromium pointer menu PASS. Full new GitHub E2E pending. RC **53.0%** unchanged.

## 2026-10-27 — Editor widget UX, page rename, clean participant rehearsal (uncommitted)

See `docs/RC_EDITOR_WIDGETS_PAGE_RENAME_REHEARSAL_20261027.en.md`. Cumulative on committed `67a7be93`, including autosave recovery/shared geometry, one dismissible inspector, complete question/quiz option rows, left-aligned selection controls, portal tooltips, rename page API+thumbnail/canvas menu, participant preview without duplicate headings/purple rail, real participant active-page-only, and new Chromium/PG acceptance. Local Python 851/851 and Node 447/447 PASS; full browser PG acceptance pending. RC remains 53.0%.

## 2026-10-27 — Full Chromium 40549836288: fixed-header canvas pointer acceptance

Committed baseline `b6736aaab6b7dc11e33bedecd4ceb9954d7e8ed3`. Manual run 40549836288 FAILED in the first `ci_browser_editor.py` grouped-arrangement action (`Sposta selezione a destra`). The brand header intercepted an old fixed-position right-click at `(7,7)` on the canvas after the accessible selection view was scrolled into place. Earlier checks of the three-column mock fidelity, real Chromium desktop/touch CSS, contextual autosave and Exit ALL PASSED; later PostgreSQL browser checks did not run. This does **not** establish a broken production autosave endpoint.

Uncommitted hotfix: a common Playwright pointer helper reads the visible viewport, editor-stage clipping, canvas bounds and `document.elementFromPoint()` to choose an actual unobstructed background pixel (excluding widgets, menus and form controls). It sends a genuine right mouse click; no `force=True`, fake DOM events, fixed offset or obsolete context trigger. The mock editor acceptance, real PostgreSQL editor shared helper, close/reopen menu and touch long press now use this policy. A mandatory independent Chromium preflight reproduces the previously obscured corner with the production stylesheet and tests desktop/touch, open/action/close/reopen. Added three Python regressions and updated three older structural tests and manual Chromium workflow. Local **836/836 Python**, **447/447 Node**, and **Chromium isolated PASS**. Full new GitHub browser acceptance **PENDING**; RC weighted score remains **53.0%**, release preflight blocked. `docs/RC_CHROMIUM_CANVAS_VISIBLE_POINTER_20261027.en.md` has details.

### 2026-10-27 — Editor user issue batch: viewport/menus/widget IDs and save-readback (uncommitted)
See `docs/RC_EDITOR_USER_ISSUES_20261027.en.md`. Reported save failure traced to widget IDs exceeding backend 48-character limit; local Python 824, Node 447 PASS; production Chromium/PostgreSQL recheck pending. RC 53.0% unchanged.

### 2026-10-27 — CI 40522786396: dynamic RC ledger regression fix (pending commit)
The maintainer confirmed commit `551396cdaafb8765140355557eae8f8ceb59c8d4` of the RC 53.0%/keyboard thumbnail batch. Standard push CI `40522786396` quality **FAILED** in the general Python suite (reported under Kubernetes wizard and worker integration): 1/817 tests compared 53.0 against obsolete hard-coded 48.0. Container build and production publisher SKIPPED. Three test modules now compute the current score from gate weights/statuses, preserve the historical 53.0 evidence floor, and permit future accepted gates without static blockers. Production app, score ledger, CI jobs and Docker policy untouched. Local complete Python suite **819/819 PASS**; gate audit 53.0, release_candidate_ready=false. New GitHub rerun **PENDING**. Details: `docs/RC_SCORE_LEDGER_CI_FIX_2026-10-27.en.md`.

### 2026-10-27 — Verified full CI + scoped RC advancement (48.0 → 53.0%)
Full CI/publish run `40517573850` SHA `e372a3ae`: quality, Chromium/PG, 500 participants, container and authorized multiarch publisher all SUCCESS. Independently reviewed gate changes: **A4 open→partial (+3)** and **D3 open→partial (+2)**, with independent device/screen-reader/ARM64/rootless/K8s acceptance still pending. New keyboard thumbnail reordering, focus restoration and live announcements added after this commit; GitHub rerun required. RC **53.0%**; not yet candidate-ready. See `docs/RC_EVIDENCE_REVIEW_2026-10-27.en.md`.

## 2026-10-26 — Full Chromium CI 40395950707: Ubuntu apt mirror timeout (after commit a6ecaf1)

The opt-in manual run `40395950707` failed **before any Chromium app test**: its 8-minute browser step remained downloading Linux browser dependencies (`playwright install --with-deps chromium`), with unusually slow Ubuntu apt mirrors. No editor regression can be inferred from this run. The quality job failed, while container build and opt-in Docker publisher were SKIPPED. New uncommitted remedy: pin quality to the GitHub Ubuntu 24.04 image (preinstalled Chromium/Chrome), use only lightweight Python Playwright installation, select and smoke-test the preinstalled browser and export its path for every opt-in browser test. Seven standard-library bootstrap regressions and local real browser smoke/CSS test pass. Browser-specific full CI and RC acceptance remain pending; weighted gate score **48.0%** unchanged. See `docs/RC_CHROMIUM_RUNNER_BOOTSTRAP_FIX.en.md`.

## 2026-10-26 — Chromium nested selection toolbar CSS (after confirmed commit b8b08fd)

**New committed baseline:** `b8b08fd1fd61fcf15ff49c98ed530df7693c7e38`. Opt-in Full CI run `40392423273`, quality job `121816969728`, FAILED in the first editor Chromium acceptance at `Porta selezione davanti`: the accessible alignment group appeared but the *nested* z-order/nudge group did not. **Actual defect:** `.editor-ux-v2 .canvas-editor-tools{display:none!important}` hid every level; the conditional `.canvas-editor-group[data-tools-open=true]>.canvas-editor-tools` rule restored only direct children. The prior test-only helper could not solve this user-facing CSS defect.

**Fix (uncommitted):** Conditional nested descendant CSS makes layer/nudge actions visible **only when** the parent canvas context is open, still hidden when closed. The shared browser helper now asserts nested group visibility, the main Chromium test asserts the front-layer command before use, and a new independently runnable Playwright smoke exercises desktop mouse and mobile touch using the actual production stylesheet (open/action/close, no forced clicks). Smoke runs before full browser acceptance in the existing **manual opt-in** Chromium CI. Five new static contract tests. Production server/data untouched, and Docker publication remains opt-in. Gate matrix stays **48.0%**; full CI rerun required for validation. Local verification: **135 targeted Python editor tests PASS**, **24 editor CI contract tests PASS** (overlap), **2 real Chromium desktop/touch interaction scenarios PASS** with the production stylesheet. Negative control of the previous CSS reproduces `display:none`, while the fix produces `display:flex`. JS Node tests and complete React build were not rerun locally (npm dependencies not available).

## 2026-10-26 — GitHub Chromium 40385480205: contextual command visibility regression (uncommitted fix)
- **Committed baseline:** `a415b2655d4d0e648777c3a65efbc28e011663f0`; manual browser run `40385480205` quality **FAILED** at `tools/ci_browser_editor.py` waiting for the hidden `Porta selezione davanti` button, after thumbnail menu pointer checks passed. Remaining Chromium steps and container build **SKIPPED**; Docker publication **SKIPPED**.
- **Cause:** after the editor redesign, `.canvas-editor-tools` intentionally stays hidden when `data-tools-open=false`. The browser fixture assumed the canvas contextual menu persisted through selection, undo/redo and clipboard actions; no evidence of actual broken layer reorder in the log.
- **Fix:** shared Playwright helpers guard visible contextual menu access and ordinary clicks on every arrangement, clipboard, layer and group manipulation. `ci_browser_editor_postgres.py` uses the same path, closes context before save, and no longer depends on accidentally persistent menus. Add four structural regressions, update old twenty-cycle test. **No production code or Docker changes**.
- **Verification:** local focus tests and Node suite PASS; full PostgreSQL+Chromium CI **PENDING**. Score **48.0% unchanged**. See `docs/RC_CHROMIUM_CONTEXT_TOOL_VISIBILITY_HOTFIX.en.md`.

## 2026-10-26 — Chromium 40382686414: thumbnail menu pointer interception (hotfix, pending new CI)
- **Committed baseline:** `ac4254173ee7f56bf0ed4f4ba71d2ebe004f800a`. GitHub standard CI `40381561104` quality and container **SUCCESS**, publisher **SKIPPED**; full manual `40382686414` FAILED at `tools/ci_browser_editor.py` when Playwright tried to close the first slide thumbnail ⋮ menu: open `.page-editor-thumb-menu` **intercepted pointer events** from `.page-editor-thumb-menu-trigger`. Subsequent browser integrations and container job were skipped. Vite dev `ws proxy ECONNREFUSED` was incidental, not the pointer-hit cause.
- **Root cause:** last-two CSS positioning (`:nth-last-child(-n+2)`) also matched the first and only thumbnail, placing the long menu **over** its trigger. The browser could resolve the button but a normal click timed out. This was a real UI issue, not something to mask by forcing Playwright clicks.
- **Fix:** keep the trigger above the menu in the stacking order and position the menu entirely below the first two thumbnail rows; lower rows in longer lists may open above their own row. On mobile, position the menu beside the narrow sidebar instead of over its buttons. No API, schema, content, security or Docker publisher changes.
- **Regression:** opt-in real Chromium fixture now requires `document.elementFromPoint()` to resolve to the visible ⋮ trigger while the menu is open, clicks to close and asserts the menu disappears; equivalent touch `.tap()` check added on mobile. Four Python structural contract tests, 126 existing editor/canvas/browser Python tests, and **447/447 Node tests** PASS. In addition, a standalone headless Chromium geometry replay with actual CSS and clickable native buttons passed six 1/2/3/5-thumbnail desktop/mobile combinations (isolated CSS fixture, **not** the full application browser acceptance). The full application Chromium CI and container gate remain **pending the user's next commit**.
- **RC:** conservative **48.0% unchanged**, A1/A2 not promoted. Next: commit and run standard CI followed by `workflow_dispatch` with `browser_test=true`, `publish_image=false`, and keep `publish_latest=false`; inspect actual touch/desktop visual placement, keyboard and multi-browser operation before acceptance.

## 2026-10-26 — GitHub CI 40379416187: lossless PostgreSQL BIGINT timed-leaderboard acceptance fix (pending commit)
- **New committed baseline:** `5369f4384358face1822d4ada8a2df20425e32c2`, including the timed-fairness batch and contextual/editor design. GitHub Actions run `40379416187`: production quality FAILED at `tools/ci_timed_widgets_postgres.py:79` (`TypeError` comparing a `duration_ms` JSON string with an integer), while Node 447/447, API/web build, real PostgreSQL Q&A concurrency/moderation and earlier integration checks PASSED. Container build was skipped as a dependency; Docker publication was SKIPPED by policy. This is not a regression of the editor compilation.
- **Root cause:** `widget_answers.elapsed_ms` and `responses.elapsed_ms` use PostgreSQL `BIGINT`/int8. `node-postgres` intentionally serializes them as decimal JSON strings to preserve all 64 bits. A new Python E2E assertion incorrectly presumed a JSON number. The existing React leaderboards explicitly convert milliseconds to `Number` only for display.
- **Fix:** Integration test only: a lossless `duration_milliseconds()` reader validates ASCII decimal text within nonnegative signed int8 range and returns a Python arbitrary-precision integer for assertions. Both widget and legacy presenter leaderboards are covered. **Do not** cast DB `BIGINT` to narrower SQL types or change the stable HTTP payload. New unit regression tests exercise 0, maximum signed int8, non-string/float/negative/out-of-range and both SQL projections. No changes to access control, production APIs or publishing.
- **Verification:** Node 447/447 PASS, new focused Python tests and syntax PASS; real PostgreSQL timed E2E and Chromium editor need the next GitHub run. Preserve conservative weighted RC **48.0%**, B2/A3/B3 partial and D1 historical green evidence; do not claim RC accepted on failing latest CI.
- **Next:** user commit with one-line English message; rerun mandatory standard GitHub CI with publishing SKIPPED. Then run opt-in Chromium acceptance `browser_test=true`, `publish_image=false`, and conduct visual device/operator review of the contextual editor.

## 2026-10-26 — Presentation editor visual/contextual UX redesign (uncommitted)
- **Baseline:** full cumulative `quorivio-0.1.0-dev-rc-timed-fairness-topic-atomic-acceptance-cumulative.zip` (itself uncommitted unless the maintainer separately confirms a commit). Last explicitly confirmed green committed GitHub SHA `d4ccead518f00ce00f6cd58cb0ff93fc81a26f91`; workflow 40369919680 standard and Chromium PASS, publication SKIPPED.
- **UX:** editor is a fullscreen dark-glass 3-column workspace with local photorealistic mountain visual asset (`apps/web/public/editor-alpine-atmosphere.webp`), large 16:9 editable canvas and contrasting controls; responsive layout on touch/mobile. Photo is decorative editor chrome, never injected into saved presentations.
- **Sidebar:** only live aspect-correct page preview thumbnails, page selection, keyboard navigation, draggable reorder and a per-thumbnail contextual ⋮ menu accessible on touch. It creates a page before/after the selected page, duplicates adjacent, deletes the selected page after confirmation, and offers accessible move up/down fallback. Relative position persisted through existing session `/pages/order` API; unsaved draft confirmation preserved.
- **Widgets:** icon-only toolbox, semantic per-widget labels (React/Lucide), desktop hover/focus and touch tooltip. All editor buttons, including text menu buttons, expose touch hints. Duplicate/copy/crop/selection tools appear only on canvas context or on the selected widget; page/result settings and widget inspector are contextual drawers opened via canvas or widget menu. No static option ribbon above the artboard; save/undo/exit controls remain below it. Existing export/recovery/conflict UI remains available below the canvas.
- **CI/browser:** adapt both opt-in Chromium editor fixtures to explicitly open contextual arrangement/accessibility controls, add thumbnail menu and icon tooltip acceptance; add 12 Python regression contracts for new layout and old tests updated to reflect deliberate UX. Local Python focused suites 135/135 PASS (12 new contextual, 9 page, 24 canvas, 82 editor, 8 supplemental). TypeScript TSX AST parsing and Python syntax PASS. Full Node/TypeScript/Vite build and Chromium visual/device acceptance NOT run locally (npm dependencies unavailable/offline). Overall Python suite attempted but stalled on local document converter HTTP tests, NOT claimed green.
- **Release readiness:** weighted RC 48.0% UNCHANGED (A1/A2/A3/A4 remain unaccepted until independent visual, keyboard, cross-browser, real-device/operator evidence). Publication remains manual opt-in; no assistant commit, push or release.
- **Next:** maintainer commit of cumulative changes since SHA `d4ccead`; normal GitHub quality + container gate, then `workflow_dispatch` browser_test=true with publish_image=false. Review actual editor UX on desktop and touch and inspect any visual fidelity concerns before changing gate status.

## 2026-10-26 — Timed-quiz/topic-widget fairness RC batch (uncommitted)
- Committed verified baseline `d4ccead` — standard `40368807527` and Chromium `40369919680` quality/container **SUCCESS**, publication **SKIPPED**.
- B2/B3/A3: pool-safe quiz submissions, expiry retry idempotence, tie-aware SQL rankings/UI, atomic 10-question topic quota, accessible participant submission; mandatory disposable PostgreSQL timed/widget/topic acceptance added.
- Local Node **447/447 PASS**; focused Python **60/60 PASS**, syntax/YAML PASS; full Python suite timeout (converter), full TS build and new real PostgreSQL/Chromium **NOT VERIFIED**.
- Gate score **48.0% unchanged**, B2/B3/A3 partial pending independent evidence. See `docs/RC_TIMED_AUDIENCE_FAIRNESS_BATCH.en.md`. Docker publication still opt-in; no assistant commit/push.

## 2026-10-26 — GitHub CI 40366108461: concurrent Q&A PostgreSQL pool-starvation fix (uncommitted)
- **Committed baseline:** GitHub commit `1d4f0e957da2a568c188279e8d8e4fa76cb6dd33`; Production quality gate FAILED during `tools/ci_audience_moderation_postgres.py:73` at `ThreadPoolExecutor(max_workers=12)`, after 25-second HTTP socket timeout. Node 442/442 and API/web compile SUCCESS; normal publication SKIPPED. Real PostgreSQL moderation acceptance not completed on this run.
- **Root cause:** the questions, words and upvote request handlers checked out one of the default 10 PostgreSQL pool connections *before* calling `audienceIdentity()`, which itself uses `db.query` to validate a session, participant and open page. Twelve concurrent requests can fill the entire pool with outer clients waiting for nested queries: connection pool starvation/deadlock. Reusing the same `urllib` opener across all threads also made the stress fixture less realistic and potentially unsafe.
- **Production fix:** defer the pool checkout until identity checks finish in all three endpoints; retain participant FOR UPDATE and session/page FOR SHARE transaction locks, per-participant 3-question cap, voting/approval restrictions, and all rate limits. Return pool clients immediately after COMMIT, *before* `notifyAudience()` triggers independent database queries; defensive optional release/rollback for pre-transaction failures.
- **CI/test fix:** twelve distinct urllib openers/cookie jars carrying copied **identical participant credentials** concurrently assert exactly 3 accepted and 9 limited. Add three Python regression contracts for identity-before-checkout, release-before-broadcast, distinct clients/same cookie. Keep this PostgreSQL integration test mandatory.
- **Local verification:** Node **442/442 PASS** (`node --experimental-strip-types --test`), **51/51 focused Python PASS** plus full focused audience suite 18/18, TypeScript syntax and Python compilation PASS. Full Python suite started but timed out in document conversion HTTP tests in this local environment; do not claim a pass. Actual PostgreSQL concurrent replay, TypeScript/Vite compilation and container build after patch remain **new GitHub CI PENDING**.
- **RC evidence:** **48.0% unchanged**, B3 partial until PostgreSQL stress and independent Chromium/cross-browser acceptance. D1 prior green baseline preserved as historical evidence; this commit's overall CI is FAILED. No commit/push/tag/release performed by assistant.

## 2026-10-26 — CI 40357682660: isolate disposable SMTPS fixture credentials (uncommitted)
- **Committed baseline:** GitHub SHA `9cb78869b753498909f634352f5d9f4f3f5ff0a8`; run `40357682660` quality **FAILED** in Python `test_ci_smtps_capture.SMTPSCaptureTests.test_accept_private_mail_and_unstuff_data`, 1 error / 731 tests; container build **SKIPPED**, publication **SKIPPED**. Mandatory PostgreSQL/TLS SMTP email MFA E2E, Node 433/433, backend/frontend compilation, retention, live concurrency, two replicas, DR and vulnerability checks all **PASS** before this error.
- **Confirmed root cause:** CI exports a random `QUORIVIO_CI_SMTP_PASSWORD` to the runner. `test_ci_smtps_capture.py` launched its own TLS fixture with the inherited password while attempting to log in using a different hard-coded default. The fixture additionally advertised `AUTH LOGIN` even though only `AUTH PLAIN` was implemented; `smtplib` reported the fallback `504 unsupported authentication` after the initial incorrect password.
- **Fix:** independently generated temporary secret passed explicitly to the SMTPS fixture and used by its tests, without changing the production SMTP/MFA or global rate limiter. The test-only sink now requires a non-empty explicit password at startup and advertises only its supported `AUTH PLAIN` method. Two new behavioral tests cover inherited runner-password isolation and denial of startup without credentials; TLS/negative-auth/private-mail tests retained.
- **Local verification:** reproduced the exact previous CI failure with a poisoned runner password, then passed 6/6 fixture protocol tests and 25/25 focused Python regressions under a poisoned runner password; Python compilation PASS. Full Python suite attempted but did not finish in the local environment, not claimed green; production Node/build not rerun locally. New GitHub quality, container and opt-in publication gate outcomes remain PENDING.
- **RC:** conservative weighted score remains **48.0%**, status 1 accepted / 15 partial / 2 open. C2 stays partial; real MFA is proven in the new committed CI, but provider/device and operator acceptance are pending. Do not count a failing overall quality gate as D1 accepted for this commit; earlier committed green CI is historical evidence only. No commit, push, tag, or release performed by assistant.

## 2026-10-26 — Post-commit manual publication + TLS SMTP email MFA acceptance batch (uncommitted)
- **Committed baseline confirmed by user:** GitHub `40335963980` on `dd806243e2dff0c8b608ff43d5ae9848d48361ad` — production quality, container build **and publication all SUCCESS**. Actual `desalvo/quorivio:latest` was pushed. This batch is subsequent and uncommitted.
- **Publication security:** publisher is now opt-in only via `workflow_dispatch` `publish_image=true` (default false). Push/PR/tag validation and container scans do not publish. Source/ref/tag/SHA checks, strict `latest` second opt-in, production environment and `sha-<hash>` labels. See `docs/RC_MANUAL_PUBLICATION_MFA_BATCH.en.md`.
- **MFA:** disposable loopback SMTPS TLS authentication + strict cert tests and real PostgreSQL end-to-end email MFA fixture added. SMTP send failure digest-fenced against replacing a newer challenge; enrollment mail TTL corrected. Real PostgreSQL replay of new MFA fixture remains **CI PENDING**, not an accepted gate. C2 remains partial. Local Python 726/726 PASS, Node 433/433 PASS, Kubernetes reproducibility PASS. Local TypeScript build blocked by incomplete pre-existing npm @types tree (TS2688); new CI needed.
- **RC evidence:** GitHub step summary + opt-in strict RC preflight. Previous committed CI verifies D6 real database erasure, 2 replicas, DR and scans, sufficient to promote **D6 open → partial**, while independent GDPR/AGID and RWX checks remain. Weighted gate score is **48.0%** (formerly 45.5%), not RC ready; D3 open.
- No assistant commit, push, tag or publication. Next: CI push after user commit (publish must be SKIPPED), optional real Chromium, and independent acceptance.

## 2026-10-26 — PostgreSQL outbox lease timestamp precision: CI 40331628755 (uncommitted hotfix)
- **Observed real CI failure:** production quality gate job `121602250100` failed in `tools/ci_retention_postgres.mjs:69`: `physical file worker must acknowledge after actual unlink`. Before this step, unit tests **430/430**, frontend/backend compilation, server startup, bootstrap authentication and PostgreSQL profile lifecycle passed. The container gate was skipped, not failed independently.
- **Root cause:** PostgreSQL `now()` returns microsecond-resolution timestamps, but `pg` decodes `timestamptz` into millisecond-resolution JavaScript `Date` objects. An outbox claim using `claimed_until=now()+interval '5 minutes'` produced an ACK/retry equality fence with a lossy roundtrip; a successfully unlinked file could therefore remain in the outbox. This also affected profile-photo and session-directory leases.
- **Fix:** claim leases using `date_trunc('milliseconds', now()+interval '5 minutes')` in **all three worker queues**. Keep exact equality fencing (`claimed_until=$n`), `FOR UPDATE SKIP LOCKED`, deadline/backoff and existing safety guarantees; do not weaken ACK predicates or skip the physical removal.
- **Acceptance hardening:** the disposable real-PostgreSQL CI fixture now checks claimed/erased/no-retry on assets and avatars and explicitly tests the session-directory ACK and rejection of a stale lease. Added 3 Node lease-contract tests and 1 Python end-to-end source contract.
- **Local evidence:** Node **433/433 PASS**, Python **708/708 PASS**, CI script syntax PASS. Full local TypeScript build cannot run due to incomplete pre-existing `@types` dependencies (`TS2688`), but the **same GitHub run compiled the unpatched backend/frontend**. Real PostgreSQL replay with this patch and the container gate remain pending **new CI**; do not mark them successful yet.
- **Release Candidate:** 45.5% conservative score unchanged; C4 partial, D6 open and D1 accepted only for the committed baseline `40322399238`, **not** for the currently failing commit. No commit/push/tag/release performed. The new commit should only summarize this lease/acceptance hotfix if the immediately preceding erasure batch was already committed.

## 2026-10-26 — Post-commit RC batch: durable individual-file and avatar erasure
- **Baseline confirmed by maintainer:** `quorivio-0.1.0-dev-rc-acceleration-retention-erasure-preflight-cumulative.zip` is committed. GitHub workflow `40322399238`: quality `121570698068` and container `121572390069` **SUCCESS**; publication **SKIPPED** as requested. New changes below are **uncommitted**.
- **22 grouped engineering/operational changes** in independent session asset erasure, profile/account photo erasure, and privacy diagnostics/CI. Atomic metadata+cleanup outbox, row-locked avatar replacement and account deletion, lease-fenced bounded replicas with failure retry, safe filesystem paths, minute workers, admin-only aggregate backlog endpoint. Details: `docs/RC_ERASURE_RECOVERY_BATCH.en.md`.
- New behavioral regression cases: **44 Node** and **10 Python**; local **430/430 Node, 707/707 Python PASS**. Node 22 TS/JS syntax accepted. Real PostgreSQL integration acceptance authored, not executed here. TypeScript/Vite production builds locally **blocked by missing npm dependencies**; CI on the new changes pending. Previous green CI does not cover them.
- **RC score 45.5% unchanged**, D1 baseline accepted, C4 partial and D6 open. Next: PostgreSQL CI, real browser profile/media, independent operator/device/security/legal acceptance. No commit/push/tag/release performed.

## 2026-10-26 — Consolidated 40-item profile/media/admin batch (after profile cycle)
- User requested 40 substantial cycles. This delivery contains **40 numbered implementation/verification checkpoints in one cumulative batch**, not 40 independent releases or CI executions. See `docs/RC_PROFILE_ADMIN_40_INTERVENTIONS.en.md` and `.it.md`.
- Photo pipeline now checks PNG/JPEG/WebP dimensions and metadata after bounded streaming and before scanning/publication; 4096px per side, 16MP maximum; invalid media returns a client error, corrupt stored photos are not served. Real encoded format fixtures included.
- Authenticated role-neutral profile read; UI photo/save/delete operations serialized, preview refreshed and form availability improved; public session avatar privacy unchanged.
- Admin user save now atomically updates nickname, role and approval under a PostgreSQL row lock, preserves omitted nickname for legacy clients, protects primary admin/self-demotion, rolls back uniqueness collisions and revokes live sockets only on actual permission changes. UI has a single Save User action, draft approval and moderator option.
- New mandatory PostgreSQL HTTP checks for photo/administration and opt-in real Chromium photo acceptance added; **not executed on GitHub CI for this revision**.
- Local Node **375/375**, Python **692/692**, backend/frontend production builds PASS. RC weighted **45.5% unchanged**; not RC. No commit/push/tag/release performed. Last explicitly confirmed commit is the prior Chromium context-menu baseline, CI 40304413948.

## 2026-10-26 — Presenter profile and public avatar integration (after committed CI-green 40304413948)
- Maintainer explicitly confirmed the prior Chromium context-menu package was committed. GitHub run `40304413948`: production quality gate `121510438909` and container build gate `121512122765` SUCCESS; publication job SKIPPED by design. This is the new committed baseline. No earlier CI fixes belong in the next commit summary.
- **Functional fix:** the audience presenter-profile widget previously rendered `/api/auth/profile/photo/:id`, an authenticated private endpoint, so anonymous participants could not see presenters' photos. The public `/api/join/:code/presenter-profiles` endpoint now emits only `id`, `name`, and an appropriately encoded, session-scoped `photo_url` pointing at the existing public session presenter-photo endpoint. No private authenticated photo URL or user database fields are returned. Cache-Control no-store retained.
- **Unified profile save:** nickname and presenter display name are now validated and saved in one PostgreSQL transaction with a per-user row lock, a single UPDATE, primary-admin nickname protection, and unique-nickname conflict handling. A failed validation/uniqueness check cannot partially save one field. Legacy `/api/auth/profile` nickname-only updates and `/api/presenters/me/profile` name-only updates remain compatible.
- **Concurrency fix:** legacy presenter name-only PATCH no longer reads and rewrites a potentially stale `profile_photo_url`, preventing an unrelated name update from undoing a concurrent photo upload/delete.
- **Frontend UX:** presenter profile automatically loads on entering the page, offers one `Salva profilo` button instead of separate nickname/name saves and a manual load button, and keeps image upload/delete as explicit separate actions. Public widget consumes `photo_url`, not the private photo URL.
- Regression evidence: 3 new Node tests for public profile projections; 8 Python UI/API source-contract regressions; full local Node **317/317** and Python **660/660** PASS; API TypeScript and web TypeScript/Vite production builds PASS. PostgreSQL transaction + real anonymous-browser avatar visibility still need CI acceptance. Weighted RC **45.5%**, C4 remains partial. No commit/push/tag/release performed for this cycle.

## 2026-10-26 — Full Chromium PostgreSQL title editor: pointer hit-target hotfix (run 40300651081)
- Production quality gate again passed the mocked Chromium editor and real PostgreSQL audience journey. The real PostgreSQL editor reached the intentional same-label conflict scenario, then timed out at `tools/ci_browser_editor_postgres.py:66` trying to `dblclick()` a read-only widget title input. Chromium reports the widget's draggable parent intercepts pointer events; production CSS intentionally specifies `.widget-canvas-item input[readonly]{pointer-events:none}`.
- Replaced the brittle input double-click with the production-accessible `Menu contestuale text` → `Modifica titolo` flow using actual Playwright clicks, followed by editable assertion, fill, Enter and read-only assertion. Applies to all four editor conflict/recovery scenarios. Preserves readonly pointer policy, real pointer semantics, CAS, and merge behavior; no production code changes. Added browser-independent regression contracts and isolated Chromium interaction smoke. Full GitHub Chromium+PostgreSQL run still required; RC 45.5%.

## 2026-10-25 — Full Chromium PostgreSQL title-edit acceptance hotfix (run 40225491747)
- The opt-in Chromium+PostgreSQL run advanced beyond the independent-field merge, and passed real PostgreSQL editor CAS and participant Chromium tests. It failed at `tools/ci_browser_editor_postgres.py` when `.fill()` was used on an intentionally `readonly` canvas title input (`Titolo text`, value `Remote collaborator`).
- The editor deliberately requires a double-click to enter title edit mode, and Enter to commit/restore read-only canvas dragging. Replaced **all four** direct `.fill()` calls in the real-editor acceptance with a helper that double-clicks, waits for editability, fills, presses Enter, and verifies the value and return to read-only.
- Added five Python regression tests for all four scenarios and the UI contract. No production behavior, security policy or CAS/merge implementation changed. Full Chromium+PostgreSQL acceptance remains pending the next `browser_test=true` CI; RC score remains 45.5%.

## 2026-10-25 — Chromium full-gate cookie notice layering hotfix
- Maintainer confirmed standard GitHub run 40213703957: quality, container and publication jobs SUCCESS. Full opt-in run 40214402565 failed only at Chromium's functional cookie notice acknowledgement: Playwright located the enabled button, but the dashboard `.welcome` subtree intercepted its pointer events.
- Render the existing accessible cookie notice through React `createPortal(..., document.body)` so its fixed, high-z-index layer is outside the editor/dashboard stacking context. Preserve real pointer-based acceptance (no `force=True`, injected cookies or increased timeout), functional cookie semantics and existing user action.
- Three focused regressions cover portal placement, accessible real-user acknowledgement and single portal usage. Full Chromium, PostgreSQL integration and RC gate acceptance remain pending the next `browser_test=true` CI; weighted RC score remains 45.5%.

## 2026-10-25 — Chromium cookie notice acceptance hotfix (uncommitted)
- Workflow 40212671162 quality gate failed at `tools/ci_browser_editor.py:125`: Playwright found the enabled `Salva layout` button but the real fixed `Informativa cookie funzionali` dialog intercepted pointer events; retry timed out after 10 seconds. The Vite WebSocket `ECONNREFUSED` lines are separate non-fatal proxy warnings, not the click timeout cause.
- Both mocked editor Chromium and real PostgreSQL editor Chromium tests now explicitly acknowledge the functional-cookie notice via its accessible `Ho capito` button after the UI is ready; the mock test also covers its independent mobile context and verifies the banner remains dismissed after reload. No forced click, cookie pre-seeding or production behavior change. Added four Python regression contracts. Local full Python 627/627 and Node 314/314 PASS. Local npm build unavailable due to incomplete preexisting @types installation; previous GitHub CI had compiled frontend successfully. Real Chromium must rerun in CI. RC 45.5%, A1 partial.

## 2026-10-25 — CI integration hotfix after workflow 40212436677 (uncommitted)
- Production quality gate passed Node tests and frontend build, then failed at `tools/ci_editor_postgres.py:67`: creating a `slide` via `/api/sessions/:id/activities` returns HTTP 400 `invalid_activity` because that endpoint accepts poll/quiz/timed_quiz.
- Fixed the mandatory PostgreSQL smoke to create the independent canvas slide via the supported `/api/sessions/:id/pages` endpoint. Added a regression contract to guard the route. Local: 623/623 Python and 314/314 Node PASS; npm build blocked by missing local @types dependencies, while the preceding CI already passed frontend compilation. The test's per-page revision assertions and concurrent-writer checks remain unchanged. PostgreSQL and Chromium acceptance must rerun in CI. Container build/publication were skipped due to the quality gate failure. RC 45.5%, A1 partial. This hotfix is the only new change since the user-confirmed commit of the 90 editor items and the previous JSX hotfix.

## 2026-10-25 — Eleventh editor batch: 30 manual JSON recovery implementation/acceptance items (uncommitted)
- Third uncommitted editor batch since committed workflow 40192172978: **90 cumulative items**. Added v2 user-initiated JSON backup with base snapshot, validated import, same-revision local restoration, stale-backup three-way conflict recovery, safe v1 legacy handling, explicit confirmation and server freshness checks. No automatic storage or publishing.
- Node **314/314**, Python **621/621** PASS; isolated TS module typecheck and TSX syntax check PASS. Full API/web build not rerun because local npm dependencies unavailable; PostgreSQL/Chromium browser_test acceptance extended but not yet run. RC 45.5%, A1 partial. See `docs/RC_EDITOR_ELEVENTH_30_CYCLES.en.md` / `.it.md`. No commit/push.

## 2026-10-25 — Tenth editor batch, 30 three-way conflict-reconciliation interventions (uncommitted)
- Ninth PostgreSQL CAS/concurrent-editor batch remains uncommitted since green committed baseline workflow 40192172978; tenth batch is cumulative (**60 new implementation/acceptance items since that commit**). Added lossless, conservative three-way page-draft merge for independent fields, per-widget nested properties, insertions/deletions and layer ordering, with explicit choices for same-field, delete/edit, same-ID and incompatible reorder conflicts.
- Browser recovery UI now previews local/remote values, supports per-conflict and bulk choices, JSON draft export, refreshes server revision immediately before applying, detects mid-request local edits, and **never auto-publishes**. Existing PostgreSQL CAS remains authoritative; opt-in real PostgreSQL+Chromium test extended. Full inventory `docs/RC_EDITOR_TENTH_30_CYCLES.en.md` / `.it.md`.
- Local Node unit suite and API/web build PASS; 40 new merge unit tests and 12 Python source contracts PASS. Full Python suite stalled in local converter HTTP tests; real PostgreSQL and Chromium acceptance still pending CI. Weighted RC **45.5%**, A1 partial; no commit/push/tag/release.

## 2026-10-25 — Ninth batch, 30 substantial editor concurrency/persistence interventions (uncommitted)
- Maintainer confirmed **commit and all three GitHub CI jobs SUCCESS** for preceding eight conversion batches: workflow 40192172978, jobs 121165302477 (quality), 121165774432 (container), 121166223063 (publication). This is the **new committed baseline**; the 240 previous interventions/scenarios must NOT appear in the next commit summary.
- New batch: PostgreSQL `design_revision` CAS with row lock and atomic increment, 409 stale-write rejection, browser conflict notice/draft preservation/explicit recovery, corrected dirty-state signatures for both slide background colors, mandatory real PostgreSQL concurrent-writer smoke and opt-in Chromium acceptance against real production frontend/API (no mocks). Detailed 30-item inventory in `docs/RC_EDITOR_NINTH_30_CYCLES.en.md` and `.it.md`.
- Local: **244/244 Node**, API/frontend production builds PASS, 18 new Python source contracts PASS. Full Python suite and PostgreSQL/Chromium acceptance pending; CI not yet run for this new batch. A1 partial, RC score **45.5%**. No commit/push/tag/release.

## 2026-10-25 — Eighth uncommitted 30-case conversion batch: editable native PowerPoint shape paints
- Added native editable shape outline widths (0.25–12 pt), solid/dashed/dotted patterns, no-fill and no-outline across import/export, canvas inspector, projection, rehearsal and thumbnails. API/export input validation rejects malformed shape paint. 12 real LibreOffice+Poppler visual roundtrip comparisons, 18 native behavior/validation cases, 7 Node and 5 UI contract regressions.
- New 30-case suite PASS; **232/232 Node PASS; API/web production builds PASS**. **583/583 Python PASS**; GitHub CI pending. All eight conversion batches (240 acceptance/intervention items) remain **uncommitted** since green Audience 20 Cycles workflow 40144692900. Weighted RC **45.5%**, A3/D4 partial; not a release candidate. See `docs/RC_CONVERSION_EIGHTH_30_CYCLES.en.md`. No commit/push.

## 2026-10-25 — Sixth uncommitted 30-case conversion batch: real LibreOffice+Poppler 12-slide native PPTX→portable→PPTX raster comparisons, whitespace/Unicode import fixes, presenter typography and non-duplicated text, honest fidelity flags for mixed runs/theme colors/gradients/crops. Local Python 512/512, Node 221/221, API/web build PASS; CI pending. Conversion batches 1–6 (180 cases) uncommitted since green Audience 20 Cycles 40144692900; weighted RC remains 45.5%, not RC. See `docs/RC_CONVERSION_SIXTH_30_CYCLES.en.md`. No commit/push.

## 2026-10-25 — Audience journey, 20 substantial interventions (after green CI 40143475939)
- User confirmed commit of `editor-20-cycle-rc-evidence` and green quality/container jobs `121019855513`/`121020208222`. This is the new baseline; no changes from that commit are included in the suggested new commit message.
- Delivered a cohesive 20-intervention participant workflow: robust code/QR join, HttpOnly cookie participation recovery with boolean-only no-store API, loading/unavailable/retry states, join/vote concurrency guards, accessible choices and feedback, keyboard skip link, responsive mobile widget reflow, bounded WebSocket reconnection and server-authoritative result privacy.
- New opt-in Chromium test runs against the built frontend served by a disposable PostgreSQL-backed API (not a Vite mock): two isolated participants, QR and typed code, real votes, reload/idempotency, admin-report privacy, mobile, session closure and failure artifacts. Extended existing PostgreSQL HTTP smoke and Node/Python regression contracts. See `docs/RC_AUDIENCE_20_CYCLES.en.md` and `.it.md` for the 20-item inventory.
- Local validation: **215/215 Node, 282/282 Python, backend/frontend builds PASS**. Browser launch succeeds locally, but localhost navigation is blocked by `net::ERR_BLOCKED_BY_ADMINISTRATOR`; new browser acceptance is **not yet verified in CI**. Existing 500-user PASS remains from 40141894130.
- Weighted RC gate remains **45.5/100**; A1/B4 partial, A4 open. Not a release candidate. No remote commit/push/tag/release.

## 2026-10-25 — 20-intervention editor completion batch, CI evidence reconciled
- Baseline: maintainer committed the Chromium selection-state hotfix; GitHub Actions run `40141894130`, quality job `121015403855` and container build SUCCESS. Chromium PASS, 500 independent participants PASS (presenter peak >=475, zero errors), PostgreSQL two-replica WebSocket PASS, PostgreSQL 18 DR PASS. Production publication SKIPPED as intended.
- One 20-intervention cumulative batch: selected-ID sanitation, group deletion/duplication/ID collision checks, bounded group nudging and keyboard group movement/deletion, four stable group layer commands, horizontal/vertical equal-gap distribution and canvas centering, cascading group paste, expanded Chromium E2E (layer operations, keyboard, mocked PATCH/reload, 390px touch viewport), new unit/source-contract tests and bilingual status/RC reconciliation. Full inventory: `docs/RC_EDITOR_20_CYCLES.en.md` / `.it.md`.
- Local: **205/205 Node tests, 277/277 Python tests, backend/frontend TypeScript/Vite builds PASS**. New Chromium script compiles but browser navigation is blocked by local administrator policy; **expanded browser acceptance is NOT YET VERIFIED in CI**. Browser PATCH fixture is not PostgreSQL persistence; no new 500-user load run locally.
- Weighted RC gate score **45.5/100** (43.0 -> 45.5), solely because D4 becomes partial with actual 500-user and security scan evidence. A1/A4/B4/D2 remain partial/open as recorded in `docs/RC_GATE_MATRIX.json`; NOT a release candidate. No remote commit/push/release performed.

## 2026-10-25 — Chromium acceptance selection-state fix after workflow 40141207000
- The opt-in Chromium CI progressed through editor navigation, multi-selection, alignment, undo/redo, group paste and undo, but failed on a disabled `Deseleziona` button (`tools/ci_browser_editor.py:60`): the pasted widget IDs were correctly removed by undo and selection became empty; the test incorrectly attempted to click a disabled control.
- The browser script now asserts the orphaned selection is cleared and the button disabled, reselects two existing widgets using the accessible checkbox list, then checks enabled clear-selection, zero selection, and unchecked boxes. Default locator timeout is reduced to 10s; failures capture a disposable fixture screenshot, HTML and URL/JS-error diagnostics. GitHub Actions uploads the diagnostic artifact only when Chromium acceptance fails.
- CI standard was reported green by maintainer for `editor-group-operations-browser-gate` baseline; this subsequent Chromium run failed and its 500-participant test was not reached. Chromium acceptance must be rerun; browser cannot navigate to localhost in the current development environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). RC weighted score remains **43.0%**; A1/B4 are not accepted. No production code behavior was changed.

## 2026-10-25 — Group editing and opt-in Chromium acceptance (after last confirmed CI-green baseline)
- Added page-local multi-widget drag with shared clamped translation (relative spacing retained), group copy/cut/paste with fresh widget IDs and deep copies, preservation of existing multi-selection on pointer-down, group gesture cancellation rollback and single undo/redo history entry per drag.
- Added eight Node regressions for group bounds, copy identity, immutability and malformed geometry; adjusted three Python source contracts to verify restoration of the *whole group* after pointer cancellation.
- Added opt-in `browser_test` GitHub Actions workflow-dispatch path for Chromium editor UI acceptance. It installs Playwright Chromium and starts a disposable Vite server. The browser script now covers group paste/undo. **Not yet executed in CI.** Local Chromium navigation was blocked by this environment's administrator policy; browser acceptance remains open.
- Local verification: **179/179 Node tests, 272/272 Python tests, backend TypeScript build and frontend TypeScript/Vite build PASS**. No PostgreSQL or actual 500-participant load test was executed in this cycle.
- This package is cumulative after the last confirmed commit `quorivio-0.1.0-dev-ci-pg18-client-hotfix-cumulative.zip`; DR preflight, PPTX security/fidelity, editor history/clipboard and multiselect/arrange are included. RC gate score remains **43.0%**; A1/A3/A4 and B4 are not accepted.

## 2026-10-24 — Editable PowerPoint import/export security and fidelity consolidation (post DR preflight)
- One consolidated cycle of **11 PowerPoint regression scenarios**: require real OOXML presentation part; reject oversized/high-ratio ZIP members, ZIP symlinks, external OOXML relationships and embedded scripts; enforce nonzero widget geometry; validate image UUIDs, private media directory and PNG/JPEG bytes on export; prevent duplicated text when UI labels are truncated; flag text over 500 characters as lossy in fidelity reporting.
- Python tests **272/272 PASS** (261 baseline + 11 new), Node **154/154 PASS**, API TypeScript and web Vite builds **PASS**. No PostgreSQL, browser, or real PPTX corpus acceptance was performed in this cycle.
- The previous DR preflight changes remain cumulative. Latest user-confirmed CI green baseline is `quorivio-0.1.0-dev-ci-pg18-client-hotfix-cumulative.zip`; the newer DR preflight package has not been confirmed committed. **43.0% RC gate score remains unchanged**; no unverified acceptance gate was promoted. Full editable OOXML fidelity and browser acceptance remain open.

## 2026-10-24 — Live widget identity and result-data guardrails
- Reject duplicate or missing widget IDs before comparing an open timed quiz definition: a Map previously silently overwrote duplicate IDs, creating ambiguous answer attribution in live edits.
- Word-cloud result projection now drops blank and oversized labels, rather than returning malformed historical data.
- Verification: API and web production builds PASS, 154/154 Node PASS, 252/252 Python PASS (plus 10 subtests). Two additional Node regression tests added.
- No live PostgreSQL/browser/500-participant run. B1–B4 remain partial, RC weighted score 40.0%; NOT a release candidate.

## 2026-10-24 — Shared PostgreSQL timed-quiz deadline policy (post live delivery)
- Legacy timed-quiz responses and independent timed widgets now use the same PostgreSQL `clock_timestamp()` deadline calculation. Previously the legacy route used API host `Date.now()` and could diverge across replicas, with inaccurate leaderboard elapsed times. The shared helper rejects missing/future start times and invalid durations and includes the exact deadline millisecond.
- Tests: 146/146 Node PASS; full backend TypeScript and frontend TypeScript/Vite production build PASS. Python suite PASS after updating source-contract checks for the refactor.
- PostgreSQL HTTP, browser, multi-replica, and 500-client E2E remain unexecuted. B2 remains partial and RC remains 40.0%; no new gate accepted.

## 2026-10-24 — Portable archive defensive validation follow-up (after RC load audit)
- Strict canonical UUID-shape validation now rejects malformed asset identifiers both on manifest export/import and during fresh-ID remapping.
- Manifest is limited to 2 MiB **before compression on export** and before ZIP deflate inflation on import; this prevents a disproportionate allocation from a forged central directory uncompressed-length field. Existing ZIP archive and total-media quotas remain unchanged.
- Added three Node.js regressions: malformed asset UUID, oversized manifest during encode, and forged ZIP central-directory manifest length.
- Verification: 129/129 Node.js tests PASS, 232/232 Python tests PASS. Backend TypeScript compilation PASS; frontend TypeScript checking PASS. The full Vite bundling in this cycle is BLOCKED by mismatched esbuild binary versions/platform in the reused npm dependency archive (nested esbuild JS 0.25.12, root available native binary 0.28.2); this is an environment blocker, not a verified product build failure. Earlier CI-green baseline is not invalidated by this local issue.
- No real PostgreSQL, SMTP/SSO, browser/mobile, 500-client load or Kubernetes tests were run. RC gate statuses and weighted progress remain 40.0%. The product is NOT release-candidate complete.

## 2026-10-24 — 500-user shard validation follow-up (after previous local cycle)
- Offline 500-user load report reconciliation added with eight tests and strict topology/concurrency checks. No live load performed; D4 remains open.
- Local verification: backend/frontend build PASS (Vite esbuild 0.25.12 platform binary), Node 126/126 PASS, Python 232/232 PASS. RC score unchanged at 40.0%; PostgreSQL, actual load, browser and cluster tests not performed.

## 2026-10-24 — Integrated portability, verified email MFA and administration cycle (post-confirmed CI baseline)
- Fresh UUID and media cloning for portable imports and session duplication; revalidation/AV and rollback; email MFA verified enrollment independent of TOTP; atomic admin settings and profile photo locking/cleanup.
- Local API/frontend builds PASS; 126 Node tests PASS; 224 Python tests PASS. Added PostgreSQL HTTP CI smoke (NOT yet executed), and regenerated six bilingual role PDF manuals.
- RC 40.0% weighted (C2 partial, not accepted), all external/browser/cluster gates still pending; **not RC**. Details: `docs/RC_CYCLE_2026-10-24.en.md` and `docs/RC_GATE_MATRIX.json`.

## 2026-10-24 — CI repair after confirmed commit (local verification)
- GitHub Actions log `logs_108675600015.zip` failed exclusively at `apps/web/src/main.tsx:394` with TS2657 (adjacent JSX buttons without a parent element). Wrapped them in a React fragment; no feature or API changes.
- Using user-provided complete Node 22 dependencies: `npm run build` PASS (API TypeScript and web TypeScript/Vite); `npm test` PASS (121 tests); Python tools unittest PASS (224 tests).
- CI PostgreSQL/integration, Kubernetes, browser, deployment and security gates have **not** been executed for this revision. RC weighted gate remains 37.5%; this package is **not** a release candidate.
- The user confirmed a commit of the previous cumulative, so this package commit scope is strictly the post-commit JSX CI fix and verification notes.

## 2026-10-24 — Unified macroarea pass: editable PPTX table-cell recovery (local)
- Native PPTX table contents now import as individually editable text widgets with proportional cell geometry instead of being silently discarded. The same 16-widget page limit applies to all shapes, including table cells.
- Fidelity diagnostics now distinguish imported table cells from dropped overflow cells, and ALWAYS flag original native table semantics as lossy (table borders, styles, merged cells and OOXML structure are not preserved).
- Regression tests cover a normal 2x3 table and a 5x4 table exceeding capacity. Local execution: **220/220 Python unittest and 120/120 API Node tests pass**.
- Full TypeScript/Vite build ATTEMPTED on this revision, blocked by missing local `@types/node` and other dependency typings; no claim of clean build or complete integration. Earlier user-confirmed GitHub CI does not certify this cumulative revision.
- **UNFINISHED SOFTWARE:** editable grouped shapes, native charts/SmartArt, full OOXML fidelity, MFA/SSO end-to-end, live/browser integration, cross-instance portable import and clean build evidence. RC gate remains 37.5% pending verified gate closure. This package is NOT a final RC.

## 2026-10-24 — Native PPTX media verification and fidelity audit consistency (local)
- Native PPTX import now checks actual PNG/JPEG file signature as well as OOXML content type and size, preventing mislabelled media from being registered as editable images.
- The fidelity report now follows the importer's actual shape iteration order, 16-widgets-per-page limit, 200-media ceiling, unique-asset byte budget and media deduplication behavior; unsupported entries contribute to the lossy flag.
- Regression coverage checks signature mismatch and 18-text-box conversion/report agreement. Local verification: Python unittest 218 passed; Node 116 passed. Earlier GitHub CI was confirmed green by the user, but this new revision has not been built in full or deployed.
- **NOT COMPLETE:** this cycle does not implement PPTX groups/charts/SmartArt/complex themes, finalize MFA enrollment, or certify responsive browser rendering. RC weighted status remains 37.5%; no new acceptance gates were closed.

## 2026-10-24 — Accessibility and fidelity-copy consolidation (local verification)
- Improved keyboard focus, reduced-motion/forced-colors support, mobile touch targets and corrected PPTX import guidance. Python 216/216, Node 116/116. Full build/browser/Kubernetes remain unverified; RC remains 37.5%. See docs/LOCAL_COMPLETION_AUDIT.md.

## 2026-10-24 — Mobile canvas pointer semantics (local verification)
- Fixed a CSS cascade regression: the mobile layout applied `touch-action: manipulation` to editable canvas widgets, allowing browser gestures to interrupt pointer-captured drag, resize and rotation. An editor-scoped mobile override now restores `touch-action: none` without changing audience form controls.
- Removed a competing `min-height: 420px`/internal overflow from the mobile editor canvas (the 16:9 artboard and outer scroll container remain authoritative).
- Regression: 213 Python tests and 116 Node tests passed. Full production frontend build, actual touch devices and Kubernetes E2E remain unverified. Weighted RC stays 37.5%.
- Open: full editor/mobile browser acceptance, extended PPTX OOXML fidelity, MFA polish, widget live E2E, build reproducibility and security audit.

## 2026-10-24 — Editor page isolation (local verification)
- WidgetCanvas is now keyed to session and selected page, preventing canvas selection, editing mode and context menus from leaking across page changes. Orphan references are cleared when widgets are removed externally.
- Tests: 211 Python unittest tests and 116 Node.js tests passed. Browser and full production build not certified; RC remains 37.5%.

## 2026-10-24 — Editor keyboard accessibility and deletion safety
- Added Delete/Backspace on focused widget and Escape to clear selection; protected nested form controls from keyboard interception. Removed widget clears inspector and context menu.
- Local suites: 207/207 Python unittest, 116/116 Node.js. Browser/TypeScript build and Kubernetes E2E not validated; weighted RC stays 37.5%. Other feature areas remain open.

## 2026-10-24 — Independent widget duplication and quiz answer inspector fix
- Widget duplication deep-clones nested option arrays and position, selects the new copy and prevents negative position for widgets at canvas edges.
- Quiz inspector honors the legacy correctOptionId when correctOptionIds is empty, consistently with backend scoring semantics.
- Three targeted regression checks added. Full TypeScript/Vite and browser/Kubernetes validation not claimed; weighted RC remains 37.5%.

## 2026-10-24 — Canvas selection and activity inspector persistence
- Fixed selection being cleared on pointer release, which made the question/timed-quiz property inspector disappear during normal editing. Widget selection now persists after pointerup, supports keyboard focus and click, and clears when the selected widget is deleted.
- Local checks: 198/198 Python, 116/116 Node.js. Production build/browser and Kubernetes acceptance remain pending; weighted RC stays 37.5%.

## 2026-10-24 — Mobile authoring geometry stabilization (local verification)
- Removed the <480px CSS reflow that overwrote all widget positions, sizes and rotations inside the editor, despite the pointer engine using absolute canvas coordinates.
- The mobile editor now uses a horizontally scrollable 16:9 artboard (minimum 600px) while keeping persisted geometry intact. The separate participant-facing view may still reflow.
- Added two mobile-geometry regressions: **195/195 Python** and **116/116 Node.js** tests pass locally.
- Attempted offline `npm install --ignore-scripts`: **blocked** by uncached `@types/bcryptjs`; no clean TypeScript/Vite build or browser validation is claimed.
- **Still open**: full mobile/device accessibility testing, PowerPoint complex-object fidelity, widget live E2E, full MFA acceptance, dependency lockfile, and Kubernetes performance/security acceptance. RC matrix remains 37.5%; software completion cannot be claimed.

## 2026-10-24 — Async editor save consistency (local verification)
- Guarded the editor against overlapping asynchronous saves and navigation while a save is pending.
- The saved baseline is now the exact draft submitted to the API, not a later in-memory edit. Subsequent edits remain marked unsaved even if an older request finishes later.
- Added Ctrl/Cmd+S inside the editor, with browser default suppressed only when editor is active; Save button is disabled during pending requests.
- Regression: Python unittest 190/190, Node.js 113/113. Full TypeScript/Vite build and real browser/Kubernetes acceptance not performed. RC matrix unchanged (37.5%).
- **Still open:** complete PowerPoint complex-object fidelity, asset-inclusive session portability, mobile E2E, integration acceptance, reproducible clean npm dependency installation, real 500-user benchmark. No claim of release-candidate completeness.

## 2026-10-23 — Page editor selection and closed-session UX hardening
- After duplication the editor selects the new page using snapshot identity comparison; keyboard navigation on page thumbnails supports arrows/Home/End; destructive/editor page controls are disabled for closed sessions.
- Added 3 targeted regression tests. Browser/full production build and Kubernetes acceptance are pending. RC remains 37.5%.

## 2026-10-23 — Dedicated full-page session editor and page lifecycle repair
- Fixed blank page creation: SQL statement had five parameter placeholders but the code supplied four values, causing `internal_error`.
- Added authorized transactional DELETE endpoint for pages, resetting the currently published page when needed, compacting positions safely, notifying connected clients. **Deletion is destructive and removes associated responses**.
- Added a fullscreen-style editor workspace, vertical page thumbnails with drag-and-drop and keyboard/button reordering, page creation, duplication and deletion, and a horizontal widget toolbar; main “Edit pages” now opens this workspace.
- Regression checks: 177 Python tests passed; 113 Node tests passed in this cycle. Production frontend compilation and browser/Kubernetes acceptance have not been rerun. RC gate remains 37.5%.

## 2026-10-23 — Native PPTX decorative shape round-trip
- Empty rectangle, rounded rectangle, ellipse and isosceles triangle auto-shapes now import as editable `postit` widgets even without text, retaining supported RGB fills and outlines, geometry and rotation. Export reconstructs native PowerPoint shapes. The fidelity report counts decorative shapes separately.
- Verified locally with Python unittest 174/174 and Node.js 113/113; browser and Kubernetes acceptance not performed. Unsupported vector shapes, charts and themes remain open. Weighted RC unchanged at 37.5%.


## CI hotfix — 2026-10-23

GitHub Actions run 108461560295: backend/frontend compiled successfully; Python integration suite failed because the CI dependency setup installed reportlab but omitted python-pptx and aiohttp (16 import errors, 3 load-test CLI failures). CI now installs and imports both dependencies before tests; the load tool validates CLI arguments before importing aiohttp. Local Python suite: 171/171 passed. Real rerun of GitHub Actions remains pending; RC gate 37.5% unchanged.

## 2026-10-23 — Native PowerPoint rectangular shape round-trip (local tests)
- Imported PowerPoint rectangle/rounded-rectangle auto-shapes with text are mapped to editable Quorivio `postit` widgets instead of generic text widgets. Standard text boxes remain `text`.
- Export of `postit` widgets now creates a native editable PPTX rectangle rather than a text box. Text, position, text style and rotation follow the existing converter path.
- Fidelity limitation: PowerPoint fills, outlines, original corner radius, grouped shapes and unlabelled vector shapes are **not** preserved. Rounded rectangles export as standard rectangles. This is a partial native shape authoring step, not full vector fidelity.
- Local verification: Python unittest **171/171**, Node.js **113/113**, including a new native auto-shape round-trip regression. Full TypeScript/Vite build and browser/Kubernetes acceptance not validated. Weighted RC stays **37.5%**.

## 2026-10-23 — PPTX image export round-trip (local validation only)
- Completed image/logo PPTX export from the browser worker: the authenticated API stages only session-owned, explicitly referenced PNG/JPEG assets, enforcing 200 files, 10 MiB/file, 50 MiB total, matching DB byte size and SHA-256 before passing them to the private conversion workspace.
- The isolated Python converter restores editable picture geometry and rotation into PPTX; missing/private media is rejected rather than silently omitted. Existing text, quiz and question static-export behavior is preserved.
- Local checks: Python unittest 165/165, Node tests 112/112. Full TypeScript/Vite build, browser execution and actual PostgreSQL/Kubernetes E2E are NOT verified; RC remains 37.5%. Unsupported vector formats, charts, SmartArt, themes and animations remain open.

## 2026-10-23 — PPTX embedded pictures as session image widgets (local validation)
- Editable PPTX browser imports now extract supported embedded PNG/JPEG pictures in the isolated worker as separate widget images, with original editable geometry and rotation. Media is placed in conversion scratch space, never exposed through portable JSON as binary data.
- During new-session creation the API checks declared asset IDs, MIME types, per-file and aggregate size bounds, count, SHA-256 and widget references; stores files under the new session and registers corresponding session_assets in the same PostgreSQL transaction. Failed imports roll back the database and remove the new session directory.
- The worker limit is 200 imported images / 50 MiB in total, each image <=10 MiB. Unsupported formats, images beyond the supported widget cap, grouped graphics, SmartArt and PPTX image export remain open. JSON Quorivio export still needs an asset-inclusive portable bundle for full media portability; static PPTX export currently omits image widgets.
- Local tests: 158 Python unittest and 111 Node.js tests passed, including new embedded picture extraction and updated fidelity report regression. Production TypeScript build and browser/PostgreSQL/Kubernetes integration NOT validated. RC 37.5% unchanged pending acceptance.

## 2026-10-23 — Widget statistics defensive aggregation (local verification)
- Hardened per-revision widget aggregation for invalid historical revision values and malformed answer payloads. Only positive safe integer revisions are emitted; answer statistics count validated unique option IDs with safe own-properties (including reserved JavaScript names). Malformed text and attachment values are ignored. No API shape or schema changes.
- Added Node regression covering invalid revisions, malformed option IDs and null/non-string payload values. Local verification: **147/147 Python unittest**, **111/111 Node.js** passed.
- **Build blocker clarified:** the supplied archive has no `package-lock.json` / shrinkwrap file, so `npm ci --offline` cannot execute; no installed frontend/backend build dependencies were present in this runtime. Production build and real browser/PostgreSQL/Kubernetes E2E remain **not validated**. Regenerate and commit a lockfile in a trusted connected build environment, then run clean `npm ci && npm run build`.
- Weighted RC gate remains **37.5%**, pending acceptance evidence. Remaining: full widget E2E, multi-replica live, MFA/photo profile and non-PDF documents.

## 2026-10-23 — Safe widget answer aggregation (local)
- Hardened per-revision widget result aggregation against JavaScript reserved object keys (`__proto__`, `constructor`) and duplicate option IDs in historical payloads. Count each unique choice at most once per submission; avoid polluted or miscounted result objects. No API or database migration.
- Verification: 147 Python unittest tests passed, 110 Node.js tests passed (one additional aggregation regression). npm install could not complete in the available environment; full build, real PostgreSQL, browser and Kubernetes end-to-end tests are **not validated**.
- RC weighted progress remains **37.5%** until acceptance gates are verified.

## 2026-10-23 — Timed widget submission deadline final validation (local)
- Fixed expiry enforcement using a fresh PostgreSQL `clock_timestamp()` sample immediately before response insertion, after attachment and revision checks; elapsed-time ranking uses this same sample. This avoids accepting an answer based on an earlier clock sample when checks take time. API/schema unchanged.
- Verification: Python unittest **147/147 passed**; Node.js **109/109 passed**. npm dependency installation timed out; production TypeScript/Vite build **not validated**. No live PostgreSQL, browser, or Kubernetes end-to-end acceptance performed.
- Weighted RC **37.5% unchanged**; outstanding: confirm deadline behavior with a real PostgreSQL instance including slow attachment check and multi-replica exercise, plus complete existing RC gates.

## 2026-10-23 — Timed widget answer-key compatibility (local validation)
- Fixed disagreement between timed-quiz validation and grading: single-choice widgets with legacy `correctOptionId` and empty `correctOptionIds` now consistently use the legacy key. Multiple-choice widgets still require `correctOptionIds`; duplicate keys are rejected before accepting a submission.
- Uses one resolver in validation and grading; no database/API migration. Regression tests added for fallback and consistent scoring.
- Local checks: Python pytest **160 passed + 7 subtests**, Node.js **107 passed**. Production `npm run build` attempted but blocked by missing Node type declarations (TS2580). Browser, PostgreSQL and Kubernetes acceptance not run. **Weighted RC 37.5% unchanged.**
- Remaining: browser E2E for widget authoring and submissions, multi-replica live, MFA, profile photo, and other RC acceptance gates.

## 2026-10-23 — Widget-first dashboard authoring
- Consolidated dashboard page creation into the Pages widget-first commands; removed the duplicate legacy creation form from the visible UI while retaining its API and existing edit route for historical activities. Clarified widget editor handoff and button labels. Local regression only; browser E2E pending.
- Verification: 158 pytest passed (+7 subtests), 107 Node tests passed; production build blocked by absent Node typings (TS2580). No browser/PostgreSQL/Kubernetes E2E run.
- RC: 37.5% unchanged pending production and Kubernetes acceptance.

## 2026-10-23 — Transactional live widget submission guard (local verification)
- Fixed a race between the initial participant identity check and widget response insertion: the handler now locks and rechecks the active, unexpired session, current published page, anonymous access and open activity inside the response transaction, before saving any answer.
- Session row lock precedes activity row lock to align with presenter page transitions. No API or database migration; historical responses remain intact.
- Verified: pytest 156 passed (+7 subtests), Node 107 passed. `npm run build` attempted but blocked by missing installed @types/node (TS2580 Buffer). Browser, live PostgreSQL, Kubernetes and multi-replica validation not run. RC unchanged at 37.5%.
- Remaining: full widget-first activity creation and acceptance, live rendering/browser checks, profile/MFA checks, non-PDF documents and other outstanding RC gates.

## 2026-10-23 — Projected media widget rendering (local verification)
- Replaced label-only projection placeholders for image, logo, video and PDF widgets with actual session-owned asset rendering (image, controlled video, PDF viewer/open link). Empty assets display a safe placeholder. Kept existing projection geometry, timed widgets and live lifecycle behavior; no API or database migration.
- Added responsive media containment styles and regression checks for asset URL encoding, supported media and safe external link attributes.
- Verification: Python unittest **142 passed**, Node **107 passed**; `npm run build` **blocked** by missing installed TypeScript Node typings (`TS2580 Buffer`). Browser, PostgreSQL and Kubernetes E2E **not run**. Weighted RC **37.5%** unchanged.
- Remaining: verify media authorization/visibility in actual browser and presenter/participant pages, widget-only activity authoring, non-PDF documents, multi-replica live sync, MFA and profile photo acceptance.

## 2026-10-23 — Canvas-first blank page creation (local verification)
- Added authenticated `POST /api/sessions/:id/pages` to create a blank slide directly in the page sequence, with title validation, presenter permissions, session closure checks, transaction and sequential positioning. Reuses existing JSONB layout; no migration.
- The Pages section has a **New blank page · Widget editor** button; the newly created page is selected and its canvas editor opens immediately. Existing poll/quiz form remains explicitly marked compatibility; full widget-only poll/quiz authoring is NOT complete.
- Verification: Python **144 passed** (+7 subtests), Node.js **107 passed**. Browser/PostgreSQL/Kubernetes E2E pending. Weighted RC remains **37.5%** pending verified acceptance.
- Remaining: fully widget-only poll and timed quiz creation, production build, live E2E, MFA/profile-photo acceptance, documents beyond PDF.

## 2026-10-23 — Page creation to widget editor handoff (local verification)
- Creating an interactive page now retains the returned activity identity, refreshes the session snapshot, selects the Pages tab and loads the newly created page directly into widget-layout editing. This removes the extra manual selection step and makes widget editing discoverable.
- The existing create-activity API remains unchanged for compatibility. The initial poll/quiz form is **not yet fully replaced** by a widget-only creation workflow; activity migration/creation from widgets is still open. No migration was added.
- Validation: pytest **141 passed** (plus 7 subtests); Node **107/107 passed**. Production build **blocked** by missing Node TypeScript declarations/dependencies; browser, PostgreSQL and Kubernetes E2E not tested. Weighted RC **37.5%** unchanged.
- Remaining: design and implement widget-only creation with full API validation, verify live presenter/participant workflow on Kubernetes, and complete remaining acceptance gates.

## 2026-10-23 — Live page unpublish and audience snapshot safety (local verification)
- Closing a published activity now atomically clears `sessions.current_activity_id` with a session row lock and broadcasts the updated snapshot. This prevents a closed page from remaining selected on the public presenter display.
- Participant WebSocket snapshots now expose an activity/results only while the session is active and that activity is explicitly open; paused, closed or unpublished pages return empty public activity/results arrays. Owner snapshots retain their editing information. No database migration is required.
- Validation: Python pytest **139 passed** (plus 7 subtests), Node **107/107 passed**, including three regression checks. Build and Kubernetes/browser/PostgreSQL E2E not validated. RC matrix stays **37.5%**.
- Outstanding: exercise open/close/resume with two live browsers and test multi-instance broadcasts on Kubernetes; widget-only activities, documents beyond PDF, MFA and profile image acceptance are pending.

## 2026-10-23 — Projection lifecycle states and session controls (local validation)
- Corrected public presenter projection to explicitly distinguish **not started**, **active with no published page**, **paused**, and **closed** sessions. Previously active sessions with no selected page could render a blank area, and paused sessions continued rendering the last page without explanation.
- Added dashboard guidance that changing session status to active does not itself publish a page; the presenter must open the desired page in Pages and contents. Paused controls explain that new participant answers are disabled by the API. Retained existing status and page-open endpoints without migrations.
- Verification: Python **136/136**, Node.js **107/107** PASS, including three new projection lifecycle regression checks. No live browser, PostgreSQL or Kubernetes end-to-end validation; full production build not certified in this environment.
- Still open: end-to-end state synchronization on live deployment, participant reconnect/pause UX, pointer-positioned canvas menus, other document formats and widget-only activities. RC gate **37.5%** unchanged.

## 2026-10-23 — Native empty-canvas background context menu (local validation)
- Added a right-click background menu on **empty canvas** only, with existing session image-library selection, authenticated image upload, clearing the uploaded background and explicit save guidance. Existing widget right-click menus remain independent. Keyboard-accessible expandable page/result background controls remain available.
- Existing `questionBackgroundAsset` state, upload handler, and design PATCH are reused; no API or database changes. The contextual menu is anchored inside the canvas rather than at precise pointer coordinates.
- Verification: Python 133/133 PASS; Node.js 107/107 PASS. Production build attempted and BLOCKED by unavailable Node typings / workspace dependencies. No browser, PostgreSQL or Kubernetes E2E. RC gate **37.5%** unchanged.
- Still open: contextual menu for results backdrop itself, other document formats, widget-only activity workflow, live presenter/audience end-to-end checks and real browser validation.

## 2026-10-23 — Context-accessible page/result backgrounds (local validation)
- Added separate keyboard-accessible expandable background menus in the page editor, offering library selection, authenticated image upload and explicit removal for question pages and results independently. Original editor controls remain for compatibility.
- Fixed persisted design clearing: blanking either background URL now explicitly clears the previously stored URL instead of preserving stale values on PATCH merge. Uploaded asset IDs can also be cleared. Saving remains explicit.
- Verification: Python 130/130, Node.js 107/107 PASS. Full production build attempted but BLOCKED by missing installed Node typings/dependencies. No real browser, PostgreSQL or Kubernetes E2E; weighted RC still 37.5%.
- NOT COMPLETE: true right-click on an empty canvas (current controls are accessible expanded menus), other document formats, live presentation synchronization and widget-only activity workflow. No backend schema modifications.

## 2026-10-23 — Contextual media selection for canvas widgets (local verification only)
- Canvas widget context menus now expose stored-asset selection and authenticated file upload for Image, Logo, Video and PDF. Selection changes `assetId` via the same layout state and requires explicit Save layout; no new public upload endpoint or asset privileges.
- MIME options are filtered by widget type, existing `uploadWidgetMedia` is reused, and input is disabled during uploads. Legacy widget properties and layer commands are preserved.
- Python 127/127 and Node.js 107/107 PASS. Full build attempted but BLOCKED by missing workspace dependencies and Node typings; no browser or Kubernetes integration acceptance. Weighted RC remains 37.5%.
- OPEN: document types beyond PDF, page-background context control, presenter's live rendering and synchronization, widget-only activities, comprehensive editor/UI E2E; validate selectors and uploads on deployed instance.

## 2026-10-23 — Canvas widget contextual actions (local verification; RC pending)
- Added right-click and touch/keyboard button menus for duplicate, front/back layer ordering, title editing and deletion; underlying widget geometry and saved schema unchanged.
- Python 126/126 and Node.js 107/107 pass. Full frontend build blocked by unavailable `vite/client` dependencies. Live browser/Kubernetes acceptance is outstanding; per-widget contextual media picker is still pending. RC 37.5% unchanged.

## 2026-10-23 — Session media widget extension (local, Kubernetes acceptance pending)
- Extended the graphical editor palette with separate Logo and PDF widgets, in addition to Image and Video; existing private session uploads and media library are reused. Asset selection and direct upload support images for logo and PDF for document widgets.
- Extended page-design validation to require a stored UUID asset for every media widget, and design-save API now checks ownership by the same session, presenter-owned origin and MIME/widget compatibility. Public media access remains limited to the currently opened page in an active session. PDF uses a direct download/open link; arbitrary documents are not yet accepted (the strict asset allowlist remains unchanged).
- Tests: Python 124/124 and Node 107/107 locally. Full TypeScript/Vite build unavailable (vite/client type definitions not installed), and browser/PostgreSQL/Kubernetes end-to-end acceptance remains pending.
- Remaining: per-slide uploaded background asset with audience-safe delivery, document formats beyond PDF, contextual asset choice on canvas, final presenter multimedia rendering and end-to-end checks. Do not promote the media macroarea or RC gate. Weighted RC remains 37.5%.

## 2026-10-23 — Session scheduling UI consolidation (local, pending live acceptance)
- Unified session-date editing around date, start time, duration and explicit IANA timezone; added timezone validation, duplicate prevention, sorted entries, and an opt-in import of old date-only entries. Legacy API and stored data remain intact; its parallel editing form is removed.
- Regression contracts in `tools/tests/test_session_dates_consolidation.py`. Browser/PostgreSQL/Kubernetes acceptance pending. RC weighted 37.5% unchanged.

## 2026-10-23 — Full-page session navigation and dashboard layout (partial acceptance)
- Separate New/Open/Calendar main views and selected session control room, explicit page-editor entry, session date naming, improved labels/responsive grid, and corrected Terminate control.
- Python 118/118 and Node 107/107 PASS locally; full build, browser and K8s tests not confirmed. Media widget overhaul and legacy schedule consolidation remain open. RC 37.5% unchanged. Details: `SESSION_NAVIGATION_REWORK.en.md`.

## 2026-10-23 — Multi-method MFA / calendar / Kubernetes asset-volume cycle (local, uncommitted)
- Login now returns a five-minute database-backed MFA challenge after valid primary credentials, with independently selectable TOTP or email verification. Email OTP is delivered only on explicit method selection; TOTP or a recovery code consumes the same single-use challenge under row lock, with bounded attempts. Both methods are not required sequentially. Existing email challenge verification remains compatible.
- Updated second-factor screen; primary login no longer asks for recovery/TOTP. Profile email MFA activation no longer depends on supplying an active TOTP code.
- Consolidated user save action for nickname/role/approval fields (approval-state button still has its existing immediate semantics). Modern day/week/month calendar uses existing appointments, timezone metadata and session navigation; no schema migrations.
- Kubernetes Kustomize and Helm pod fsGroup=1000 and OnRootMismatch for non-root persistent asset write access, a likely cause of upload failures; runtime volume permissions and ClamAV must still be tested on the real cluster. Profile photo upload now removes the superseded private file.
- OIDC provider inventory confirmed to be environment-driven via OIDC_PROVIDERS_JSON / OIDC_GOOGLE_* and optional social provider configuration. Empty list alone does not imply an application fault. Real provider credentials and callback testing not performed.
- Verification: Python unittest 115/115 PASS and Node (experimental TypeScript stripping) 107/107 PASS. Full production build BLOCKED: npm dependency installation stalled / npm idealTree error; global compiler parser showed no TS1xxx syntax errors but lacks installed React/Node dependencies. No Kubernetes/browser/PostgreSQL E2E. Weighted RC remains 37.5% as no new gate has sufficient end-to-end evidence.
- OPEN: unified overall MFA switch and independent email ownership confirmation, avatar runtime acceptance with volume/AV diagnostics, mobile visual acceptance, admin-save transaction atomicity and complete browser e2e. The package is NOT RC.


## 2026-10-23 — CI Kubernetes credential-generation acceptance hotfix (uncommitted)
- CI run 108303599236: 115 Python tests and PDF conversion passed, but the previous `diff -ru /tmp/q-a /tmp/q-b` step failed because independent new wizard outputs correctly generate different credentials.
- Replaced the unsafe comparison with `tools/check_k8s_generation.py`: regenerate the *same* directory and compare all file SHA-256 digests; verify independent installations have distinct admin/database/application secrets; check generated credential files' POSIX permissions. Never print secret contents in CI.
- Local verification: new acceptance check PASS and Python suite 115/115 PASS. CI must be rerun by maintainer. Build/image jobs after the failed gate were not proven successful.
- Baseline: maintainer confirmed a commit of the generated-credentials cumulative package before this change; suggested commit covers this hotfix alone. Version remains 0.1.0-dev.

## K8s wizard credentials — 2026-10-23
2026-10-23: Kubernetes wizard creates stable internal DB/admin/auth credentials and an application Secret (base64, not encrypted), with 0600 overrides, reuse on repeat generation and protected external-DB password input. See K8S_SECRETS.en.md. Real cluster acceptance pending.

## 2026-10-23 — Kubernetes test deployment and image correction (uncommitted after latest confirmed green CI)
- Default application image corrected to `desalvo/quorivio:latest` in Compose/Kustomize/Helm/CI; Helm converter image reference renamed to `desalvo/quorivio-converter:0.1.0-dev` (registry availability not confirmed).
- Wizard supports TLS termination without a named ingress TLS secret (controller default certificate required), explicit TLS disable, and independent app/PostgreSQL pod node selectors. Helm supports optional TLS secret and shared pod nodeSelector.
- Verification: 111/111 Python, 107/107 Node.js and backend/frontend production build PASS; generated Kustomize YAML parsed. No Helm binary, real Kubernetes cluster or registry publication validation. See `K8S_TEST_DEPLOYMENT.en.md` / `.it.md`. GitHub not changed; new maintainer commit and CI required before deploying. Version unchanged 0.1.0-dev.


## 2026-10-23 — Chromium editor validation: local-server access blocked
- Chromium 144 and Python Playwright are installed and launch successfully, but the managed browser blocks navigation to the local Vite server at 127.0.0.1 (`ERR_BLOCKED_BY_ADMINISTRATOR`). No browser E2E or PostgreSQL acceptance was performed (PostgreSQL server unavailable).
- Fixed accidental drag gestures when interacting with widget input fields; lost pointer capture now cancels the active gesture and restores the previous geometry. Regression tests were updated.
- Backend/frontend builds passed; Node 107/107 and Python 104/104. RC gate score remains 37.5% under the existing matrix; source tests are not counted as real browser acceptance.

## 2026-10-23 — Editor gesture stabilization (cycle 3, partial)
Delta-based rotation preserving stored orientation, cancellation rollback of geometry, pointer capture cleanup and touch gesture isolation. Backend/frontend builds passed; Node suite and 102 Python tests passed. Browser/touch, PostgreSQL and assistive-technology acceptance not executed. RC gate score remains 37.5% per matrix; editor is not E2E accepted. See EDITOR_STABILIZATION.en.md.


## 2026-10-23 — Responsive editor and accessible controls (cycle 2)
- Added a gesture-free widget management panel with 5%-step position controls, duplication and layer ordering, 44px touch targets and accessible names.
- Responsive layout and visible keyboard focus; existing widget persistence path and database schema remain unchanged.
- Backend/frontend builds passed, 107 Node and 99 Python tests passed. Real devices, screen readers and PostgreSQL E2E are not validated. RC gate remains 37.5%; editor acceptance is still open.

## 2026-10-23 — Editor composition grouped cycle (after latest cumulative; uncommitted)
- Added optional 5% drag/resize snap, widget duplication with fresh IDs and widget stacking front/back controls in the 16:9 composer; existing page persistence and keyboard geometry retained.
- Node 107/107, Python 99/99 including 3 static composition contracts, TypeScript/Vite production build PASS; no live browser/DB E2E. No RC gate closed; weighted matrix **37.5%** unchanged. See `EDITOR_COMPOSITION.en.md`.
- Last confirmed maintainer commit remains the green-CI baseline before configurable results and timed-quiz changes. No git write operations.

## 2026-10-23 — Audience slide synchronization correction (partial)
Participant WebSocket snapshots now resolve the active page by server `current_activity_id` and open state, replacing the previous incorrect first-activity fallback. Both production builds PASS, Node 107/107 and Python 96/96. Browser/PostgreSQL E2E remains open. RC acceptance stays 37.5% as no gate has been accepted end-to-end. See `AUDIENCE_PAGE_SYNC.en.md`.

## 2026-10-23 — Per-widget result word cloud (partial)

Added option-frequency word cloud for individual question widgets, with explicit counts and revision isolation; this is not a free-text word extraction cloud. Backend/frontend builds and Node tests PASS. Browser/PostgreSQL E2E not run. RC gate score **37.5%** unchanged; see `RESULT_WORD_CLOUD.en.md`.

## 2026-10-23 — Email MFA cryptographic and SMTP groundwork (NOT ENABLED)

Six-digit CSPRNG OTP, domain-separated per-user/per-challenge HMAC and constant-time validation, TLS SMTP delivery helper, three tests. Login and activation deliberately unchanged until persisted challenge, atomic use, rate limiting and UI are implemented. **Email second factor remains OPEN**, no RC gate change. See `EMAIL_MFA_FOUNDATION.en.md`.

## 2026-10-23 — Strict write Origin policy

Full scheme/host/port Origin comparison for write APIs; preserves existing no-Origin client behavior. 97/97 Node and 95/95 Python tests PASS; backend TypeScript and Vite frontend production build PASS. No reverse-proxy/browser E2E. See `docs/ORIGIN_POLICY_HARDENING.en.md`. Weighted RC acceptance remains **37.5%**, see `docs/RC_GATE_MATRIX.json`.

## 2026-10-23 — RC acceptance gate re-baseline (authoritative)

**RC 37.5% weighted evidence, not 67%.** See `docs/RC_GATE_AUDIT.en.md` and `docs/RC_GATE_MATRIX.json`. All earlier 67% entries below are historical, superseded estimates. No new end-to-end acceptance is claimed.

## 2026-10-23 — Established presenter WebSocket revocation audit

Implemented per-replica ten-second PostgreSQL authorization checks for existing authenticated presenter WebSockets, closing revoked or unapproved connections and failing closed when the database is unavailable. Build API + Vite PASS, Node tests 95/95, Python tests 93/93. Multi-replica/PostgreSQL end-to-end NOT run; email MFA and other RC gates remain open. RC gate baseline remains 67%; no new complete gate accepted. See `docs/LIVE_WEBSOCKET_REVOCATION.en.md`.

## 2026-10-23 — Live timed-widget answer protection (partial)
- Reject live timed-quiz answer/duration/removal edits with HTTP 409; preserve geometry edits, version later semantic changes for historical response separation. 91/91 Node tests PASS. Vite production build attempted but not confirmed (environment timeout). PostgreSQL/browser E2E outstanding. RC 67% unchanged. See `TIMED_WIDGET_LIVE_LOCK.en.md`.

## 2026-10-23 — Independent timed quiz widgets (partial)
- Separate widget-scoped submissions and rankings, configurable answers/duration, presenter pagination. Local builds PASS; no PostgreSQL/browser E2E. RC **67%** unchanged. See `TIMED_WIDGET_INDEPENDENCE.en.md`.

## 2026-10-23 — Per-question-widget Results (partial)
- Presenter Results: independent aggregates for each question widget and revision with a per-widget editor selection (bars/pie/table). TypeScript/Vite build and 90 Node tests PASS. Multiple independent timed quizzes remain unimplemented. RC gates **67% unchanged**. See `WIDGET_RESULTS_PER_WIDGET.en.md`.

## 2026-10-23 — Timed quiz and presenter Results (partial)
- See `TIMED_QUIZ_RESULTS.en.md`: distinct timed activity, authoritative server start and score timing, protected rankings, palette markers, presenter-only Results overlay, passing API/frontend production build and 90 Node tests. **Not RC complete.** 67% unchanged. Previous entry and earlier uncommitted features remain part of the cumulative baseline.

## 2026-10-23 — Administrative user MFA recovery
- Implemented privileged per-user TOTP MFA reset with password/TOTP step-up, primary-admin/self-reset protection, transactional credential and recovery-code deletion, websocket closure, directory status flag and administrator UI. Existing stateless login cookies are **not revoked**: production security gate remains open.
- Source, TypeScript and Vite production build validated locally; 87 Node and 91 Python checks after change. No PostgreSQL/browser E2E. See `ADMIN_MFA_RESET.en.md`. RC gate closure remains **67%**, pending live acceptance.

## Current gate snapshot — 2026-10-23 (latest cumulative package)
- **RC acceptance gate closure: 67% (unchanged).** The previous estimate is retained because source-level preview/keyboard features have not passed build/browser acceptance. This is not functional test coverage or production readiness.
- Newly implemented: geometry-backed slide filmstrip with up to 24 widget boxes, preserved placement and rotation, optional background; keyboard Alt+Arrow reordering uses the existing transactional API. Thumbnails are approximate (media glyphs, not actual image/video frames).
- Local tests: 85/85 Node.js and 88/88 Python; the latter includes 2 new static feature regressions. Full `npm install --offline` fails due to absent cached `@types/bcryptjs`; TypeScript/Vite build **not executed**, no claim of CI green on these changes.
- Still open: all live PostgreSQL/browser/container/Kubernetes/SSO/email MFA/admin MFA/accessibility/security/HA acceptance gates in prior status; PDF manuals are older editions and are **not** authoritative for recently added UI. See `SLIDE_THUMBNAILS_KEYBOARD.en.md`.
- No repository mutations; last confirmed CI predates the user-specified uncommitted changes.


## RC editor grouped cycle 2026-10-23 — see docs/RC_EDITOR_BATCH.en.md and .it.md
## 2026-10-23 — Phase 2 field-validation follow-up

See `docs/VALIDATION_PHASE2_ISSUES.it.md` / `.en.md` for completed work, unverified UI, and pending calendar/editor work.

## 2026-10-22 — Streaming asset upload hardening

- Replaced 100 MB whole-body buffering for presenter and participant raw uploads with bounded streaming to private temporary files, incremental SHA-256 and signature checks, atomic file placement and cleanup on error.
- Added three streaming regression tests (normal upload, fake media signature, excessive/truncated body). Local: **46/46 Node and 23/23 Python tests passed**. No container/PG/browser E2E verification; antivirus, distributed object storage, atomic participant quota and durable orphan cleanup are still open.
- Prior functional estimate 87%; new estimate **88%**, production readiness **35%** unchanged. Requested +10 points not achieved.

## 2026-10-22 — Page sequence and safe page duplication

- Added an authenticated presenter-only transactional `PUT /api/sessions/:id/pages/order` endpoint for exact activity-ID permutations, and `POST /api/sessions/:id/activities/:aid/duplicate` for page-definition-only copies. Both reject closed sessions and broadcast updates on success.
- Added up/down ordering buttons and per-page duplication in presenter UI, with accessible labels. These controls do not yet offer a freeform drag-and-drop page canvas.
- Added dedicated unit tests and bilingual `docs/PAGE_SEQUENCE.*.md`. PostgreSQL/browser integration and full frontend build remain unverified. Prior functional estimate 78%; revised estimate 80% (+2 points), production readiness 35% unchanged; requested +10 is not achieved.

## 2026-10-22 — Session binary asset API (new cycle)

Implemented: authenticated raw binary upload/download for session presenters, signature and size validation, PostgreSQL metadata and SHA-256, Compose persistent asset volume, tests and bilingual `docs/ASSET_UPLOADS.*.md`. Local verification: 11/11 Node tests and 14/14 wizard tests passed. Unverified: TypeScript full build, CI, browser, Docker, PostgreSQL integration, antivirus, cleanup and shared Kubernetes object storage. **Not production ready.**

# Quorivio · Development status

Version: **0.1.0-dev** · 2026-10-22

## Implemented in source

- NPM workspace; React/TypeScript application and TypeScript Node/Express backend.
- PostgreSQL schema and startup bootstrap of one local admin.
- Login/logout, owner-scoped presenter session management, single-answer poll and quiz creation.
- Session join code/URL, anonymous participant token, downloadable QR PNG/SVG.
- Start/close session; open/close activities; server-validated answers, duplicate suppression with database unique key, optional quiz timer.
- WebSocket session snapshots, participant-only redaction, projector view, simple live bar charts, CSV export.
- Container build, local Compose draft, experimental Helm chart, initial security and architecture documents.
- Pure-domain automated test files.

## Verification status

- Local Node.js 22/npm toolchain available.
- Docker and Podman executables **not available** in this execution environment; container start **not tested**.
- PostgreSQL execution and multi-user end-to-end verification **not yet tested**.
- `npm install` **BLOCKED**: npm registry not reachable from this runtime (offline cache lacks @types/bcryptjs; online attempt timed out).
- 4 pure-domain tests **PASSED** with Node 22 TypeScript stripping (2026-10-22).
- Backend and frontend entry files **PASSED** TypeScript transpilation syntax diagnostics (no dependency typecheck); full `tsc`/Vite build **BLOCKED**, not verified.
- Helm chart templates written but `helm template` **BLOCKED**: Helm CLI unavailable.

## Open / backlog

1. Finish multi-user E2E tests and robust auth/session security; CSRF, distributed throttling and audit logs.
2. Kubernetes Helm chart, rootless Podman verification, OCI image scans, health metrics and CI matrix.
3. Full i18n, WCAG keyboard/screenreader assessment, aesthetic refinements and offline font bundling.
4. Session duration settings/revocation; role-based and organization-based authorization.
5. SSO: Google, Facebook, GitHub, OIDC/SAML 2.0 and authorized generic OIDC validation.
6. Word clouds, open responses, multiple-choice, rating, ranking, Q&A/moderation, leaderboards and fair-time scoring.
7. Integrated presentation builder, document conversion sandbox and previews.
8. PDF/XLSX export, templates, history/reporting, collaboration.
9. Durable multi-replica events and replay, load tests and operational observability.
10. AgID guideline mapping, privacy policy, consent/retention, SBOM, vulnerability processes and penetration tests.

## Risks

Current implementation is a prototype and **must not be described as fully end-to-end validated, AgID certified, SSO-enabled or production-ready**. Project license selected: EUPL-1.2; full verified official license text inclusion and external/transitive dependency license review are pending.

## Second delivery — documentation, CI and Kubernetes (2026-10-22)

- Added repository metadata (Alessandro De Salvo, `braket71@gmail.com`, `github.com/desalvo/quorivio`), EUPL-1.2 SPDX notice, bilingual root READMEs, bilingual operations/release/architecture/security/versioning and CI setup documents. **Official full EUPL-1.2 legal text still needs vendoring before public release.**
- Added GitHub Actions workflows with test/build/npm audit/gitleaks/Trivy gates and Docker Hub publication from main -> `latest`, release tags -> exact tag; production environment approval rules must be set manually in GitHub. No CI execution in this environment.
- Added original SVG application logo/icon, photographic/artistic cover asset and four PDF manuals (administrator and user, IT and EN). Copied the assets to Vite `public/docs` and added manual links to the web navigation. PDF creation and rendering checked locally, but in-app link and frontend build unverified.
- Added standalone Python 3 Kubernetes wizard, interactive/unattended, reuses stored delta overrides, deterministic Kustomize manifests. Four Python tests **PASSED**, repeatable output **PASSED** (2026-10-22). It does not deploy or create secrets.
- `npm install --package-lock-only --offline` **BLOCKED** (missing cached @types/bcryptjs); dependency lockfile and fully reproducible installation are still open. GitHub CI currently uses npm install rather than npm ci for this reason; convert to a committed lockfile + npm ci as a release hardening requirement.
- Production posture remains **NOT VALIDATED**: running CI and release security gates, browser E2E, PostgreSQL integration, image signing/digest, multi-replica WebSockets, full EUPL licence text and real Kubernetes deployment remain pending.

## Third delivery — PostgreSQL variants, ingress and GDPR (2026-10-22)

- Updated Compose DB image from PostgreSQL 17 to `postgres:18.6-alpine` and volume target to `/var/lib/postgresql`. **Major upgrades require migration**, not image replacement.
- Kubernetes wizard can generate internal PostgreSQL StatefulSet/PVC/service or use external PostgreSQL without generating database resources; stale database manifests are removed on regeneration.
- Added ingress choices NGINX / HAProxy community / HAProxy Technologies and implementation-specific legacy class annotations; ingressClassName also provided.
- Added secret reference for DATABASE_URL and PostgreSQL connection metadata. Secrets and TLS certificates are **operator-supplied**; TLS enforcement in actual application DB URL and PostgreSQL HA/backup are not validated.
- Added GDPR IT/EN implementation registers with data inventory, known gaps, required external legal/operational decisions. Added automated check for presence of both registers.
- Python wizard suite expanded to **11 passing tests** (confirm with command output); PostgreSQL, ingress, CI, Kubernetes and complete app tests are **not validated in runtime**. Existing PDF manuals remain the previous edition and need regeneration when runtime behavior is verified.
- No git commit, tag, release or production deployment performed.

## CI hotfix — missing npm lockfile (2026-10-22)

- Inspected GitHub Actions run logs `logs_107772108116.zip`: `actions/setup-node@v4` failed before package installation because `cache: npm` requires an npm lockfile, which is absent.
- Removed npm cache configuration from setup-node, preserving the remaining production quality gate, image build gate and publication gate. This unblocks the *setup-node* failure only, not a guarantee of overall CI success.
- Attempt to generate a real lockfile via `npm install --package-lock-only` timed out due unavailable npm registry access in the build environment. Do NOT fabricate a lockfile. Next release-hardening step: generate and commit `package-lock.json`, change installation to `npm ci`, restore npm caching and rerun the full CI.
- `python3 -m unittest discover -s tools/tests -q`: 11 tests passed; npm build/tests and GitHub CI not executed locally.

## CI hotfix — Trivy Action tag resolution (2026-10-22)

- Inspected `logs_107774225598.zip`: production quality gate passed (four domain tests, frontend/backend build, audit 0 findings, Kubernetes validation and secret scan). Container build job failed **during action resolution** before image build: `aquasecurity/trivy-action@0.33.1` is not an available tag.
- Fixed `.github/workflows/ci.yml` to use the published release `aquasecurity/trivy-action@v0.36.0` (note the `v` prefix), keeping the blocking HIGH/CRITICAL scan.
- GitHub CI must be rerun to verify image build and scanning. Container scanning and deployment are not yet validated.

## CI runtime image vulnerability remediation (2026-10-22)

- Examined GitHub Actions `logs_107776665722.zip`: all quality checks and Docker build passed, but Trivy correctly blocked publication due to **10 HIGH CVEs** reported against bundled npm tooling in the Node 22 Alpine runtime image (`brace-expansion`, `ip-address`, `pacote`, `picomatch`, `sigstore`).
- Updated `Dockerfile` to delete npm, npx and corepack from the runtime stage **after** installing production dependencies, including explicit assertions verifying removal. Node.js itself and application dependencies remain. The build stage retains npm.
- The HIGH/CRITICAL Trivy exit-code 1 gate remains in place, unchanged. No suppressions or ignore rules added.
- Verified Dockerfile configuration and archive integrity locally. **Docker/Podman not installed here**; rebuilt image and Trivy scan must run in GitHub CI. A clean scan is not claimed before that run.
- Remaining production work: implement committed `package-lock.json` and `npm ci`, verify end-to-end deployment and GDPR technical controls.

## Data lifecycle and participant safety cycle (2026-10-22)

- User confirms prior GitHub CI was entirely green and the previous cumulative package has been committed; current changes are **not committed**.
- Implemented owner-authorized session deletion, access revocation with rotated join credentials and WebSocket disconnection, and configurable retention (1–3650 days, default 60).
- Added hourly purge of closed/expired sessions past retention, backed by PostgreSQL cascading deletes. Added idempotent participant rejoin with an existing valid cookie.
- Hardened CSV exports against spreadsheet formula injection. Added domain tests for retention and CSV escaping.
- Verification: **6/6 Node domain tests passed**, **11/11 Kubernetes wizard tests passed**. Runtime API integration, Postgres migrations, CI, Docker and GDPR effectiveness remain **unverified** on this cycle.
- Next: automated PostgreSQL API integration tests, secure TLS/CSRF/session checks, backup expiration policy, multi-replica event delivery, SSO and new activity types.
- Archive retention: library inspected; 6 Quorivio ZIP packages exist, below the requested 10-package cap; no old packages eligible for removal at that time.

## Delivery progress — evidence-based estimates (2026-10-22)

These are **engineering estimates**, NOT CI pass percentages or certifications. Each category counts toward a fixed equal-weight functional rubric (10 items) or operational-readiness rubric (10 items). Recalculate every cycle from verified functionality; do not silently promote source implementation to tested release capability.

**Functional completion: 34%** (scores / 10). Rubric: core architecture 80, session lifecycle 65, participant UX 40, polls/quizzes 30, results and exports 25, advanced activity types 0, integrated presentations 0, IAM/SSO/tenancy 45, documentation 35, operations tooling 20 = 340 / 10. Documentation 35 refers to completeness across all required deliverables, not quality of the new manuals alone.

**Production readiness: 36%** (355 / 10, rounded). Rubric: baseline CI 80, basic Docker runtime 70, database integration 30, Kubernetes deployment 40, auth hardening 30, GDPR controls 20, multi-replica 0, operational docs 55, disaster-recovery verification 10, production E2E/load/security verification 20. CI success was reported by the user for the **previous** cumulative archive; this new artifact has not run in GitHub Actions.

Progress bars (10 blocks):

- Features: **34%** `███░░░░░░░`
- Production readiness: **36%** `████░░░░░░`

## Current delivery — UI GDPR controls and illustrated manuals

- Added presenter UI for editing session retention (on blur), revoking access and deleting a session with confirmation. The backend handlers already existed. UI/browser integration **not tested**.
- Added third documentation navigation link for the dedicated presenter manual (IT/EN).
- Added reproducible `tools/generate_manuals.py` PDF generator: six role-specific PDF manuals (participant, presenter, administrator × IT/EN), cover imagery, navigable table of contents, total page numbering, illustrated UI/workflow diagrams, results chart, procedures, troubleshooting, and appendices. Contents distinguish implemented vs planned features.
- Copied manuals to `apps/web/public/docs/manuals/` for delivery by web UI; frontend build not run locally (npm packages unavailable).
- Local automated regressions: 6/6 Node domain tests and 11/11 Kubernetes wizard tests passed. PDF generation and PDF page geometry inspected. User-reported previous CI green remains separate.
- Next priorities: executable CI for current package, PostgreSQL integration and frontend E2E, GDPR audit/rights workflows, SSO, activity breadth, load and Kubernetes cluster verification.


## Identity, content and governance cycle (2026-10-22)

- Added PostgreSQL additive migrations: user approval, compulsory bootstrap password rotation, `user` role, named anonymous participants, session access policy, page design JSON, admin settings and session closure timestamp.
- Implemented preliminary account self-registration API, admin role/approval/list/deletion API, administrator URL/retention settings, mandatory password-change endpoint and access middleware. The admin UI provides listing, approval and editing of roles/settings; user creation UI remains pending.
- Anonymous participants are prompted for pseudonym and necessary functional-cookie acknowledgment in UI. Rejoin continues using an HttpOnly random token; pseudonym is saved locally for convenience. Implemented per-session `allow_anonymous` API. **Authenticated participation is not yet implemented.**
- Added typed HTTPS media/layout model (background, logos, image/video/PDF references) and a simple presenter form for session theme and current activity media; per-page WYSIWYG and content upload are pending.
- Configurable public external URL for QR; session closure retention uses `closed_at` or expiry plus global admin setting (default 60 days).
- Requested demo admin password `000000` is explicitly restricted to opt-in non-production setups and forced rotation. Production refuses weak bootstrap passwords.
- Validation: **8/8 Node domain tests**, **11/11 wizard tests** locally. Frontend/backend builds, DB migrations on a populated PostgreSQL instance and CI for this package **not tested**. This is not a production release.
- Remaining: SSO, MFA, SMTP and test emails, media upload/security, cookie policy, registered-user join, result layout and full editor, spreadsheet export, GDPR and E2E.
- Estimates: functional **39%**, production readiness **34%**. Operational readiness decreases because new auth/migration surfaces are untested; prior CI green applies only to user's earlier commit.

Progress: Features `████░░░░░░` 39%; readiness `███░░░░░░░` 34%.

Additional source changes: registration page, admin account creation/deletion UI, websocket owner-role checks, opt-in publishing of aggregate participant results, and session theme display. Requires real PostgreSQL/API/browser integration tests.

## 2026-10-22 — Collaboration, portable sessions and ingress sizes
Partial API implementation: collaborators, definition-only JSON import/export, draft duplication, audit-preserving invalidation, live option edits and configurable ingress upload size. 8/8 Node tests, 14/14 Kubernetes wizard tests passed. Full database backup/import, file uploads and UI remain pending. New CI build unverified. Functional estimate 43%; production readiness 33%.


## 2026-10-22 — Expanded professional manuals

- Expanded and regenerated six bilingual PDF manuals for participants, presenters and administrators. Added full event walkthroughs, preflight checklists, troubleshooting decision paths, privacy explanations, backup/restore safety practices, Kubernetes configuration, API-vs-UI capability boundaries and detailed collaboration/export limitations.
- Source: `tools/generate_manuals.py` + `tools/manuals_extra.py`; generated PDFs stored in `docs/manuals/` and mirrored to the web static manuals directory. Tables of contents and page counts are generated by ReportLab. Illustrations are conceptual; actual screenshots remain pending browser verification.
- Manual counts: 11+ pages participant, 14+ presenter, 15+ administrator, per language; verify individually in PDF info. This cycle updates documentation only; functional completion remains **43%**, production readiness remains **33%**; these are estimates, not CI results.
- Browser build and current CI not rerun. No software behavior was newly validated.

## Presenter workflow UI cycle (2026-10-22)
- Added browser controls for session duplication, definition-only JSON import/export, collaborator management, live activity edit and explicit response invalidation.
- Regenerated six bilingual PDF manuals with workflow sections. Browser diagrams remain illustrative.
- Node domain tests: 8/8 passed; Kubernetes wizard: 14/14 passed. Full TypeScript/Vite build and real PostgreSQL/browser integration NOT executed here.
- Full instance backup/restore, file uploads, SSO, MFA, SMTP and full rich media editors remain open.
- Estimated functional completion 46%; production readiness 33% (unverified new UI).

## 2026-10-22 — Asset UI and aggregate reporting cycle

Implemented in source: authenticated presenter asset list/delete operations scoped to session, upload/list/open/remove controls in presenter UI, platform administrator upload-size setting, and one-way session report export with activity totals, invalidation audit and asset hashes. Report deliberately excludes participant identifiers and is not a portable archive or an instance backup. Local verification: 11/11 Node tests and 14/14 Kubernetes wizard tests passed. Open: dependency-enabled TypeScript build, actual PostgreSQL/browser integration, distributed asset storage, malware scanning, GDPR purging of orphaned disk files, complete admin backup/restore, SSO/MFA and production tests.

Estimated functional coverage: 53% (previous 48%, engineering estimate reflecting completed API+UI workflows; not an acceptance-test percentage). Production readiness: 33% unchanged pending integration and security validation. Suggested commit must cover uncommitted work since the user's last confirmed actual commit (runtime npm security hotfix); later package commits have not been confirmed by the user.

Additional deletion hook: session deletion and retention-based purging now attempt to remove the session's private on-disk asset directory after successful database deletion. Cleanup failure is logged for operator remediation; there is no durable retry queue yet, so GDPR deletion assurance remains open.

## 2026-10-22 — Offline backup tooling and persistent Kubernetes assets

- Added `tools/instance_backup.py`: offline database/asset archive, per-file SHA-256 manifest, archive verification and guarded restore to empty targets.
- Added bilingual operational documentation `INSTANCE_BACKUP.it.md` and `INSTANCE_BACKUP.en.md`.
- Kubernetes wizard now generates asset PVC and mounts `/app/assets`, with validated size, access mode and StorageClass overrides.
- Local checks: 11/11 Node tests, 19/19 Python wizard/backup tests. No live PostgreSQL backup/restore, container CI, browser or Kubernetes deployment was tested in this cycle.
- **Open**: administrative UI backup/restore, encrypted/scheduled offsite backups, real PostgreSQL restore drills, shared object storage, comprehensive production security validation. Do not treat offline backup tooling as complete production disaster recovery.
- Previous completion estimates of 53% functional and 33% readiness are historical estimates. This cycle adds useful capabilities but does **not** substantiate +10 percentage points of fully validated functionality.

## 2026-10-22 — Image defaults, page layout editor and re-voting
- Default container reference changed to `desalvo/quorivio:latest` in Compose and Kubernetes wizard; publish target updated to Docker Hub `desalvo/quorivio` without renaming the GitHub source repository.
- Fixed session creation to persist the reference date and added authorized live metadata editing.
- Added presenter page-specific editor for question/result headings and backgrounds.
- Changed response uniqueness to partial unique active vote; invalidated history is retained and same participant may submit again after invalidation. Requires PostgreSQL schema migration before backend deployment.
- Local regression: 11 Node tests and 19 Python tests passed. No integration PostgreSQL or browser tests.
- Prior estimate 55% functional/35% production readiness. Given incomplete acceptance tests, do not claim the requested additional 10 percentage points.


## Quiz modes and reactions (2026-10-22)
Implemented answer-mode schema and validation, required flags, reaction persistence and presenter statistics, basic web controls. Local tests: 17 Node and 23 Python passed. No PostgreSQL or full browser E2E; file-upload from participants remains pending. Estimated functionality 63%, readiness 35%.

2026-10-22: widget composer question-page ordering, rating 0–10 endpoints, PostgreSQL uniqueness and aggregate stats; no full browser/DB CI yet. Timer/QR placeholders. Docs build dev-20261022.

Progress estimate: functional 66% (previous 63%); readiness 35% unchanged. Browser, TypeScript full build, DB integration and actual container release not yet verified. Note: 10% increase requested but not substantiated.

## Runtime widget and portable quiz fix — 2026-10-22
- Export/import of session definitions now includes quiz answer modes, required flags, and multiple correct option IDs; duplicate definitions preserve these fields.
- Participant timer widget now displays a countdown using server-side opening timestamp and configured duration; scoring deadlines remain server-side.
- Participant QR widget now displays a locally served SVG for the session's public invitation (with no presenter credential).
- Unit tests: 20/20 Node; 23/23 Python. Runtime integration and browser build **not verified**. These improvements do not warrant +10 percentage points of verified functional completion.

## Audience Q&A and word cloud — 2026-10-22
- Implemented normalized single word/short-phrase contribution per participant per active page (max 48 characters), durable in PostgreSQL and scoped to its session.
- Added Q&A: up to three questions per participant per page, moderation states pending/approved/rejected, protected presenter moderation endpoints, public approved-only listings and idempotent upvotes.
- Added presenter management panel (word-frequency visualization, pending questions, approvals and counts) and participant contribution/upvote panel.
- Added `apps/api/src/audience-tools.ts` with focused validation and unit regression tests.
- **Local verification:** 25/25 Node domain tests, 23/23 Python operational tests. Real database migrations, TypeScript full build, browser flow and multiplayer authorization still not validated.
- User requested +10 percentage points from 68%. **Not achieved by this cycle**: no defensible evidence to assign +10 points from two new modules without full integration. Engineering estimate functional 72%; production readiness remains 35%.

## Presenter profiles and multi-target rating widgets (2026-10-22)
- Implemented: owned vs invited collaboration labels; approved presenter public profile name/photo URL; selectable profile widgets; multiple widget-scoped 0–10 ratings with question/quiz/session/presenter target kinds; per-target rating aggregates; independent widget removal.
- Unit tests: 29/29 Node.js with `--experimental-strip-types`; 23/23 Python.
- Limitations: profile photo uses remote HTTPS URL, no direct photo upload; quiz target is activity scoped; multi-question quiz grouping, all-page rendering, PostgreSQL migration and browser E2E remain unverified.
- Overall functional estimate: 75% (previous 72%); operational readiness: 35% (unchanged). Estimates, not production acceptance.

## Page widgets cycle (2026-10-22)
- Added backend validated text styles, optional descriptions and obligatory rating titles.
- Added question widget configuration and rich text controls in presenter editing panel.
- Added tests for rich widget schema and validation.
- LIMITATION: independent question-widget submissions, per-rating audience comments, freeform page canvas and graphical page sequence are not completed.
- Pending: browser build, database integration, UI screenshot verification.

**Cycle assessment:** estimated functional scope 78% (previous 75%); production readiness 35% unchanged, pending database/browser/CI verification. The requested +10 percentage points are not verified.

### 2026-10-22 — Independent question widgets
Implemented: standalone widget-specific response endpoint, PostgreSQL `widget_answers` table and aggregate presenter endpoint; question widget UI with single/multiple/text/file inputs, independent choices and required flag; validation and tests. Node tests must be rerun in CI. Not completed: browser/PostgreSQL integration, participant upload, widget editing with historical revisions, all question widget analytics. Functional baseline 80%; provisional 83%, production readiness unchanged 35% pending integration validation.


## Question-widget revision cycle — 2026-10-22
- Added row-locked page design updates with numbered historical definitions of question widgets when their answer semantics change.
- Each widget submission stores the definition revision, with uniqueness per participant/widget/revision.
- Presenter-only aggregate/detail endpoints break down counts by revision, options and response type; text responses are not returned.
- Tests: 43/43 Node and 23/23 Python locally. PostgreSQL migrations, real browser build, multi-client concurrency and CI not yet verified.
- Engineering coverage estimate: 85% (was 83%); operational production readiness 35% unchanged. Requested +10 points not achieved.

## 2026-10-22 — Participant file widget uploads
- Added participant-scoped upload endpoint and file picker for independently submitted file widgets.
- Added participant ownership tracking to assets and enforced authorization when submitting file-widget and primary file answers.
- Enforced a provisional ten-asset upload limit per participant/session.
- Known gaps: in-memory buffering, malware scanning, orphan cleanup, concurrency-safe quotas, PostgreSQL/browser tests and production validation.

## 2026-10-22 — Offline presentation import staging
- Implemented `tools/import_presentation.py` for bounded PDF/PPTX-to-PNG conversion and SHA-256 manifest generation, without changing application version.
- Repaired invalid TypeScript SQL string quoting in session listing route; a full TypeScript build is pending dependency installation.
- Verification: 46 Node tests and 27 Python tests passed (including 4 presentation import tests). PDF page rendering tested locally; real PPTX fidelity remains unverified.
- Not complete: web upload/import API, database persistence for presentation slides, sandboxed worker deployment, slide previews, interactive editing, animation/video fidelity, browser end-to-end testing, PostgreSQL integration, CI execution.
- Functional coverage assessment: 89% (previous 88%, +1 approximate point). Production readiness remains 35%. Do not interpret as end-to-end certification.


## Ciclo pagine slide — 2026-10-22

Integrated slide pages: the web workspace creates slide activities from already uploaded or batch-uploaded PNG/JPEG/WebP images. Public media endpoint limited to current page of active session. Offline PDF/PPTX conversion exists, but direct web conversion and isolated worker are still pending. PostgreSQL/browser tests and production readiness are pending. Functional estimate 90% (previous 89%); readiness 35% unchanged.

## 2026-10-22 — Experimental direct PDF/PPTX import
- Implemented presenter-only upload endpoint, 100 MiB ceiling, conversion subprocess timeout, validation of page checksums, transactional slide insertion, file cleanup on error, and browser file picker.
- Default OFF via QUORIVIO_ENABLE_CONVERTER; separate sandboxed conversion worker NOT implemented. Docker runtime does not include converter tools.
- Verified 46 Node and 27 Python existing regression tests, TypeScript/TSX parser, and real two-page PDF offline conversion. No API PostgreSQL integration or production safety validation.
- Functional estimate 91% from 90% (not +10); readiness remains 35%.

## 2026-10-22 — Authentication foundation (TOTP MFA + SMTPS)
- Implemented: TOTP enrollment, confirmation, password+TOTP login enforcement, disabling with both factors, AES-256-GCM encryption of pending and enabled secrets, and the browser-side TOTP controls.
- Implemented: SMTPS environment validation, non-secret administrative status view, authenticated test-email endpoint, TLS certificate validation and SMTP test UI; nodemailer declared as runtime dependency.
- Added tests for RFC 6238 vector, Base32, time windows, encryption/authentication, configuration validation and SMTP credential redaction.
- Verified locally: Node unit tests and Python project tests; complete npm build, delivery with a real mail server, PostgreSQL migration and browser flow have NOT been run.
- Open: social/generic OIDC SSO, OIDC/SAML provider callbacks, verified SMTP delivery, MFA backup codes/recovery, per-account/distributed brute-force controls, replay prevention, secure administrator-configured SMTP credentials, all production integration tests.

## 2026-10-22 — Password recovery
Implemented short-lived SHA-256 hashed single-use password reset tokens, generic account enumeration-resistant responses, SMTPS delivery, account/IP throttling, reset UI and password-change revocation check for protected API routes. TOTP remains required. Unit tests 57/57 Node and 27/27 Python pass. Not tested against a live SMTP server, PostgreSQL migrations, browser flows, or multiple nodes. SSO remains open.

## MFA recovery codes — 2026-10-22
Implemented: 10 one-time 128-bit recovery codes at MFA confirmation, keyed HMAC hashes stored in `mfa_recovery_codes`, atomic consumption on login, password+TOTP-protected rotation, web setup/entry interface, invalidation upon MFA disable. Verified: Node tests 60/60, Python 27/27. Pending: live PostgreSQL migration and browser integration, SSO, distributed rate limiting, production security review.

## 2026-10-22 — OIDC federation foundation
- Added configurable Google/generic OIDC/custom OIDC Authorization Code + PKCE provider support, explicit linking to an already signed-in account, RS256 JWKS verification, state/nonce checks, UI login/link controls, and `oidc_identities` schema.
- Existing accounts are not automatically linked by email; enabled local TOTP is not bypassed by OIDC login.
- Tests: 64/64 Node and 27/27 Python pass; includes new crypto and claim verification tests. Full npm build, real OIDC callback/browser, and PostgreSQL migrations remain **untested**.
- BLOCKED/OPEN: real Google and generic OIDC credentials/federation validation, GitHub/Facebook OAuth (or broker), SAML, distributed state persistence, OIDC MFA step-up, unlink controls and security review. Do not claim SSO production-ready.
- Functional estimate: 96% (from 95%, +1), production readiness: 35% (unchanged); estimates are not deployment certification.

## 2026-10-22 — GitHub/Facebook OAuth2
**Implemented:** OAuth2 start/callback, strict state cookie, immutable identity lookup, explicit approved-user linking, TOTP-bypass prevention, UI links, 5 helper tests. **Verified:** 69 Node tests, 27 Python tests. **Pending:** live provider tests, multi-replica state, PostgreSQL integration, frontend full build and end-to-end tests.

## 2026-10-22 — Page drag-and-drop cycle
- Implemented native HTML5 drag and drop of page rows in the presenter workspace, backed by the existing transactional page sequence endpoint. Stable page IDs preserve existing answers; keyboard-friendly Up/Down controls remain.
- Added pure page ordering helper and four new automated regression tests.
- Corrected an obsolete presenter help note about direct PDF/PPTX import; it is experimental and config-gated, rather than altogether unavailable.
- New docs: `PAGE_STORYBOARD.it.md`, `PAGE_STORYBOARD.en.md`. Six role/language PDF manuals regenerated with page-sequence instructions.
- Not verified: full npm build and TypeScript type checking, actual browsers/PostgreSQL, multi-user race conditions, OAuth IdPs, conversion-worker isolation.
- Feature completion estimate 98% (previous 97%); production readiness still estimated 35%. These are project planning estimates, not certification or E2E validation.


## 2026-10-22 — Freeform widget canvas (experimental)
- Implemented visual percent-based widget positioning, pointer dragging, in-canvas title editing, width controls, individual removal and persistence in page designs. Existing list/keyboard controls remain available.
- Added strict server-side coordinate validation and two tests; full regression: 71/71 Node and 27/27 Python.
- Parsed modified TSX/TS files with TypeScript parser: zero syntax diagnostics. Browser and PostgreSQL integration, full frontend build, collision avoidance and accessibility verification remain open.
- Functional coverage estimate: 98% unchanged (experimental addition within an already-counted macroarea). Production readiness: 35% unchanged. **Do not claim 100% complete**; worker isolation and distributed storage remain pending.

## Antivirus upload scanning cycle — 2026-10-22
- Added optional streaming ClamAV `INSTREAM` client (`apps/api/src/malware-scan.ts`), with fail-closed `QUORIVIO_AV_REQUIRED=true` configuration, bounded scan size and timeout.
- Integrated scans ahead of PostgreSQL asset insertion for presenter and participant uploads, and ahead of conversion for PDF/PPTX web imports. Failed presenter/participant scan removes the received asset.
- Added four local scanner protocol/validation tests and bilingual operations guides `docs/ANTIVIRUS_UPLOADS.*.md`.
- Requires operator action: deploy private ClamAV service, maintain signatures, configure host and required policy, and test using the real deployment. Scanner not bundled in default Compose/Kubernetes manifests. No assertion of complete production readiness.

**Current handoff:** Antivirus source is locally verified (75/75 Node, 27/27 Python); production readiness **35% estimated** and overall functional coverage **98% estimated** remain unchanged because infrastructure integration is not deployed or validated. User action is required only for provider credentials and actual production acceptance tests; all other features below remain open for autonomous work.

**Still incomplete (do not mark complete):** isolated document converter worker; cross-replica socket, OAuth state and rate-limit coordination; real shared-object media storage; complete canvas collision/accessibility behavior; comprehensive browser+PostgreSQL tests; actual SSO/SMTPS/ClamAV and Kubernetes production validation.

## Generic OIDC provider configuration (2026-10-22)
Removed the former institution-specific provider preset and all branded references. Additional OIDC providers are supported via OIDC_PROVIDERS_JSON (up to 32); strict validation and two focused unit tests. No externally hosted provider has been tested. Remaining independent engineering work includes isolated document conversion, distributed WebSocket/auth state, shared media storage and E2E validation. Do not claim full feature completion or production readiness.


## Managed antivirus and SSO defaults (2026-10-22)

Docker/Podman Compose now bundles a private ClamAV service and persists its signatures. Helm includes a ClamAV sidecar with fail-closed scanning. Public provider endpoints are documented for Google, GitHub and Facebook; client registrations and secrets remain operator tasks. Offline source-level tests do not constitute deployment validation. Multi-replica synchronization and isolated document conversion are still outstanding.

## 2026-10-22 — Cross-replica WebSocket synchronization and persistent Helm assets

**Implemented:** dedicated PostgreSQL LISTEN/NOTIFY fan-out for session snapshots, UUID-only notification payloads, reconnecting listener, persistent Helm assets PVC with optional existing claim, Kustomize wizard multi-replica option gated on RWX storage, and focused Node/Python tests. Bilingual operator guides: `MULTI_REPLICA_SYNC.*.md`.

**Verified locally:** 79 Node tests and 33 Python tests; static Helm configuration checks. **Not verified:** PostgreSQL integration, network split recovery in a real cluster, browser load-balancing, full frontend build. OAuth/OIDC temporary login state and rate limiting remain per-process, therefore production multi-replica remains incomplete. No claims of total functional or production completion. Functional estimate **98%**, production readiness **35%** unchanged pending integrated evidence.

**Remaining autonomous work:** isolated PDF/PPTX worker container; shared OAuth login state and distributed rate limiting; browser/SQL integration test harness, responsive canvas refinements. **External acceptance:** OAuth provider credentials, SMTP delivery, deployment on actual Kubernetes/Docker environment and security/privacy validation.

## 2026-10-22 — PostgreSQL-backed federated authorization and distributed API throttling

**Implemented in this package:** Replaced instance-local OIDC and GitHub/Facebook authorization-state Maps with short-lived `auth_flows` rows. Each callback consumes its SHA-256 state key using atomic `DELETE ... RETURNING` and checks the browser state cookie, provider, and expiry. Added database-backed minute-window API request throttling keyed by the hash of the incoming IP address, with an atomic UPSERT and fail-closed 503 on database errors. Added periodic cleanup and regression/contract tests. SQL is included in the idempotent schema bootstrap.

**Validation:** 82/82 Node domain/contract tests and 33/33 Python tests passed. **Not performed:** TypeScript/npm full build, real PostgreSQL migrations, multi-replica browser/SSO provider integration, Kubernetes container startup and load testing. The tests do not demonstrate these integrations.

**Remaining autonomous work:** isolated document-conversion worker and queue; full end-to-end automated application tests; comprehensive canvas responsiveness/accessibility; cleanup and lifecycle of shared uploads; observability and review of SQL migration compatibility. **Requires user infrastructure/provider setup later:** OAuth application registrations, real SMTP credentials, actual PostgreSQL, clustered storage/Ingress and Kubernetes smoke/load testing. Avoid claiming 100% readiness until validated.

## 2026-10-22 — Isolated presentation conversion worker
- Added dedicated non-root Python conversion service, authenticated HTTP job dispatch using opaque IDs, private temporary shared volume, Compose service and Kubernetes Helm sidecar. API no longer executes document conversion subprocesses.
- Verification: 82 Node tests; 37 Python tests, including new worker path and deployment tests.
- Unverified: real worker container builds/runs, production DB/browser and multi-replica runtime, full build and security review. Other backlog items remain open; functional coverage and production readiness not increased without E2E proof.

## 2026-10-22 — CI PostgreSQL boot and converter build gate
- Replaced the remaining instance-local password recovery request throttle with a PostgreSQL atomic UPSERT fixed-window limiter, preventing cross-replica bypass.
- Added GitHub Actions temporary PostgreSQL 18 integration service, application boot from compiled artifact, live/readiness and public homepage checks, explicit bootstrap-user and selected schema assertions, plus a denial check for unauthenticated account access.
- Added a separate Docker build of the converter image to the container gate; retained the blocking Trivy scan of the main app image. Dedicated converter CVE scanning is **still required**.
- Added Python CI contract tests and bilingual handoff instructions (`CI_INTEGRATION.it.md`, `.en.md`).
- Local Node/Python suite passes; **not verified in this container:** npm install/build, actual PostgreSQL startup, Docker/Podman image build, GitHub CI execution, real-cluster deployments. The repository owner can now run the CI gate and return first failing logs. Do not claim 100% product completion or production acceptance.
- Estimates unchanged pending live evidence: **98% functional coverage**, **35% production readiness**.


## CI run 107927415489: dependency security fix (2026-10-22)
- Confirmed PASS: unit tests (82), frontend/backend compilation, live PostgreSQL 18 bootstrap, health probes, initial authorization checks.
- Confirmed FAIL: npm production dependency audit. Nodemailer 6 flagged HIGH.
- Code change: `apps/api/package.json` now requires `nodemailer: ^10.2.1` and removes `@types/nodemailer` (bundled TypeScript declarations).
- PENDING: updated npm install, full build/audit on GitHub Actions, and container gates. **Do not claim CI green before the rerun.**
- Commit baseline: the user confirmed committing the prior CI integration gate package; the suggested next commit only contains this security dependency remediation plus docs.

## GitGuardian TOTP fixture follow-up (2026-10-22)
- Replaced the literal public RFC 6238 Base32 vector in `apps/api/test/totp.test.ts` with a runtime-generated key from RFC byte data; generated non-RFC test secrets at runtime.
- Verified Node test suite 82/82 and Python test suite 40/40.
- Source: `docs/CI_TOTP_SECRET_SCANNER.en.md`; original report should be triaged in GitGuardian. No actual production credential was identified in this fixture.
- Other CI errors have **not** been diagnosed; requires the latest failed job logs.
- No git commit/push/tag performed.


## Python cache cleanup (2026-10-22)
- Added root .gitignore patterns for Python bytecode and tool caches: __pycache__/, *.py[cod], .pytest_cache/, .mypy_cache/, .ruff_cache/.
- Excluded all Python cache directories and compiled bytecode from the cumulative source ZIP; Python source/tests remain intact.
- Note: caches already committed to Git remain tracked until the maintainer explicitly untracks them with `git rm --cached`; no Git history rewrite is required.
- Latest confirmed commit is the Nodemailer security hotfix. Changes since that commit include the TOTP test-fixture fix and this Python cache cleanup; commit only at user discretion.
- Functional coverage and production readiness estimates remain 98% / 35%; pending live CI validation.

## CI-green baseline and converter concurrency hardening (2026-10-22)
- Maintainer confirmed committing the Python-cache cleanup and reported green CI. This supersedes earlier historical CI-pending/failed status above; the latest user-confirmed commit is the baseline for future commit descriptions.
- Hardened private conversion worker: reject pre-existing output directories and symlink outputs, prevent simultaneous conversion of the same job in a worker instance, release reservation on success/failure, and return HTTP 413 for oversized requests.
- Added high/critical Trivy image scan for `quorivio-converter:gate` to CI without relaxing the runtime-image security gate.
- Added 3 regression tests. Current local verification: 82/82 Node and 43/43 Python PASS, Python executed with bytecode generation disabled.
- Still requires CI rerun for the new converter image scan; live multi-pod/multi-process and browser conversion checks are not yet demonstrated. In-process duplicate-job protection is not a distributed lock; separate converter replicas must coordinate via storage/queue in a production HA design.
- No commit, push, release or tag performed.

## 2026-10-22 — Cross-process conversion reservation (uncommitted)
- Extended private PDF/PPTX conversion worker with an atomic per-job `.conversion-lock` directory on its shared conversion volume. Protects against duplicate conversions across worker processes or pods mounting the same filesystem, in addition to the in-process reservation.
- Preserve lock on abrupt process termination to fail closed; operator must investigate abandoned jobs before manually clearing such a reservation. Do not automatically delete a lock whose owner status is unknown.
- New regression tests cover pre-existing shared reservations, lock lifecycle during conversion, and cleanup on conversion failure. Local tests: Node 82/82, Python 46/46 pass.
- Baseline is the last maintainer-confirmed CI-green Python-cache cleanup commit. No subsequent commit confirmed; package cumulatively includes earlier converter hardening and converter-image Trivy gate.
- Pending: rerun CI for these changes; live multi-worker shared-volume and crash-recovery tests, end-to-end browser and real deployment acceptance. No commit/push/tag performed.

## Manual recovery of crashed shared conversion jobs (2026-10-22, uncommitted)

- Added `tools/recover_conversion_lock.py`, an operator-only, offline lock inspection and recovery utility. Read-only by default; removal requires `--recover --workers-stopped` after **all** workers on the shared conversion volume have been stopped.
- The recovery tool refuses invalid IDs, unsafe or symlinked lock paths, nonempty reservations, ambiguous source files, and jobs with existing output. It intentionally does **not** attempt to infer that an active worker has stopped or automatically steal a lock.
- Added `docs/CONVERSION_RECOVERY.en.md` and `.it.md` with safety steps, plus seven tests for safe recovery behavior.
- Local verification: Node **82/82**, Python **53/53** passed. Full container, concurrent worker, PostgreSQL and browser end-to-end verification remain pending. Keep version `0.1.0-dev` and preserve uncommitted status. Commit summary must include all changes since the last user-confirmed commit: converter hardening, Trivy gate, cross-worker locking, and manual recovery.

## 2026-10-22 — Conversion publish integrity and source ambiguity (uncommitted)
- Reject ambiguous PDF/PPTX jobs with two valid sources; require exactly one.
- Generate page manifest in private staging before atomically renaming the completed page directory into place, avoiding partially published output.
- Unit tests: 82/82 Node, 55/55 Python pass. Real image builds, multi-worker NFS/PVC semantics and browser import remain to be confirmed in CI/deployment.
- Last confirmed commit: Python cache cleanup with green CI. All converter/Trivy/recovery changes since then remain uncommitted. Version unchanged: 0.1.0-dev.

## 2026-10-22 — RC readiness integration batch (uncommitted)
- Added private HTTP worker integration tests: authenticated conversion, malformed requests, 413 size limits, 503 not-ready response and safe lock release.
- Strengthened API validation of converted slide manifests: expected format/version, exact source type and SHA-256, sequential page names/positions and PNG magic bytes in addition to existing per-file SHA-256 and size checks.
- CI now explicitly installs and checks PDF rendering test prerequisites; runs actual Poppler/ReportLab conversion rather than silently permitting the optional rendering test to skip.
- Added `docs/RELEASE_CANDIDATE_READINESS.{en,it}.md` to distinguish offline checks from required operational and GitHub acceptance.
- Local: 82/82 Node, 60/60 Python. Last maintainer-confirmed commit is the Python-cache-cleanup CI-green baseline. All converter hardening, Trivy, shared locking, manual recovery, atomic publishing and this batch are uncommitted cumulatively.
- **RC status: BLOCKED** until fresh CI (with image scans) and real Docker/Podman/browser/HA acceptance. Preserve version 0.1.0-dev. No commits, tags or releases by assistant. Historical status sections above reflect their time, not the current latest gate.

## 2026-10-22 — Field validation (phases 1–2) corrections, pending CI (uncommitted)
- ARM64 Compose: managed ClamAV default changed to `clamav/clamav:stable-debian` based on maintainer deployment feedback; image existence/build must still be validated in CI or real deployment.
- Authentication: the mandatory initial password change now signs out client-side and shows the login screen rather than attempting to reuse a revoked cookie. Login accepts either email or the optional globally unique, case-insensitive nickname. Primary administrator has the reserved, immutable nickname `admin` but may change email via a separate audited-by-API administration action. Existing databases migrate primary identity at startup when absent.
- User administration: principal administrator can never be demoted, unapproved or deleted; current-user self-demotion protection remains. User approval toggles immediately and visibly between red and green states. Admin account identity may change its email without changing the stable login identifier.
- Web UI: functional navigation routes to main-area panels for Users, Server Settings, SSO, MFA, Presenter Profile and Workspace. Workspace distinguishes owner/collaborator roles by color. Each session may have zero or several explicit schedule dates via new API and date-selection controls. Session creation still retains legacy reference_date defaults for compatibility.
- Server SMTP/SMTPS settings: admin configuration can now persist with AES-256-GCM encryption under `AUTH_SECRET` and never returns the password. Existing environment configuration remains as fallback. MFA enrollment requires a configured SMTP transport. MFA provides both otpauth URI and authenticated, no-store PNG QR code; actual notification/email fallback behavior is not yet implemented or validated.
- Added additive SQL migrations for primary admin identity, nickname uniqueness, session schedule dates, encrypted SMTP settings. For production, back up the database and test migrations on a clone; avoid changing `AUTH_SECRET` without migrating encrypted settings.
- Validation: Node and Python offline suites, TypeScript/TSX syntax checks; full npm CI, PostgreSQL migration, browser interactions and real SMTPS connectivity remain **unverified** for this cycle. Version remains `0.1.0-dev`, RC acceptance blocked.
- Last user-confirmed commit: RC-readiness-integration cumulative with green CI. All the changes above are subsequent, uncommitted work.
- Next priorities: operational end-to-end verification, UX polishing, MFA notification path, SSO configuration UI, full calendar presentation, and validation that the database migration works against existing installations.

## CI TypeScript navigation hotfix (2026-10-23)
- **Observed CI failure:** `apps/web/src/main.tsx` TS2345 in admin navigation: the conditional administrator entries were inferred as `string[][]`, widening `key` beyond the dashboard page union.
- **Fix:** preserve literal tuple types on the conditional entries (`as const`), so `setDashboardPage(key)` remains statically checked without casts or widening the state type.
- **Regression:** `tools/tests/test_dashboard_navigation_types.py` asserts literal typing and state setter usage. A fresh full npm build in GitHub Actions is still required to confirm compilation.
- **Scope:** all previous field-validation changes remain included; no version bump, commit, push or release.

## Cycle 2026-10-23 — server pagination, scheduling and session lifecycle (uncommitted)
- Added authenticated, owner/collaborator-scoped server-side search and paginated listings for users and sessions (1–100 entries per page); legacy unpaginated array responses retained to avoid breaking existing clients.
- Introduced `session_appointments` with explicit date, HH:MM start time, duration (5–1440 minutes), and IANA timezone. Added session-specific CRUD and a scoped global calendar API, plus monthly calendar and appointment editor UI.
- Added `paused` session state with pause/resume transitions and UI controls; responses remain restricted to active sessions.
- Introduced initial editor section tabs and responsive calendar styling.
- Local checks: Node test suite 82 passed; Python suite 75 passed. A complete TypeScript frontend build, database migration against an existing DB, real browser testing, and multi-container verification were not available in this cycle and remain release gates.
- **Still open**: full administrative MFA enforcement flow, email second-factor, full web management of configurable SSO providers, accessibility/responsive audit, broad UI toggles, and end-to-end tests with seeded PostgreSQL and external services. Do not call RC validated yet.

## Post-validation UI and profile update (23 October 2026)
- Added private streamed profile-image uploads (PNG/JPEG/WebP, 5 MB), antivirus scanning, replacement and deletion via authenticated API; presenter public image delivery is scoped to session and membership.
- Profile nickname now initializes from the authenticated account; profile images no longer accept externally hosted URLs.
- Added drag-and-drop from existing widget toolbox into the graphic canvas; positioned widgets remain draggable and removable.
- Notifications support click to dismiss, explicit close and Escape, with improved stacking.
- Added regression contract tests. **Remaining**: full PowerPoint-like page editing (dedicated image/video widgets, complete widget types, slide thumbnails, advanced management), responsive browser QA, full CI compilation and deployment testing.


### 2026-10-23: Browser-only session rehearsal and sticky-note widgets
Added a dashboard-launched participant rehearsal dialog with local-only mock responses, per-page navigation and reset. No submissions reach the API; this is not a full networked participant end-to-end test. Added sticky notes to the page canvas and shared validation. Local Node and Python tests pass. Still pending: production image/video widget asset delivery, full presentation-grade canvas ergonomics, admin-managed MFA, full web SSO configuration, and real browser/CI integration tests.

Media widgets, filmstrip navigation and binary controls implemented in source; RC gate estimate 63%, not E2E approved.

## 2026-10-23 — Fullscreen slide canvas and graphical page ordering
- The slide composer uses a 16:9 editing surface, with inside-body pointer dragging and eight edge/corner resize handles. Width and height are persisted as percentages, with a backward-compatible optional `height` in the validated page schema.
- Removed the old embedded width `+`/`−` buttons. A small dismiss control remains on the widget border; the widget fits its explicit rectangle.
- Added the browser fullscreen editor control; direct drag-to-reorder is available on the slide filmstrip as well as the existing slide list, using the transactional order API.
- Updated the rehearsal display to respect stored widget heights; added geometry regression coverage.
- Verification performed: Node unit tests and Python tests. Browser rendering/fullscreen behavior and complete TypeScript build await CI and field testing. The full RC remains gated on SSO/MFA completion and operational E2E checks.

## 2026-10-23 — Widescreen slide rulers, rotation, mobile reflow, topic Q&A and presenter preview

- White 16:9 editor canvas with percent rulers; draggable interior, edge resizing, dedicated arbitrary-angle rotation handle and stored `position.rotation` (-360..360). The earlier fullscreen and slide reordering controls remain.
- Reflow live widgets into readable stacked blocks on small screens; desktop layout retains stored rotation, mobile presentation does not rotate controls.
- Presenter dashboard previews projection/results in an iframe and links to a separate presentation screen.
- Added independent `topic-question` widgets, topic-specific PostgreSQL submissions, anonymous-by-default presenter listings with optional pseudonyms, ten questions per page, ten submissions per participant/widget, and periodic refresh. Presenter rehearsal remains browser-local.
- New focused Node rotation validation regression, migration and contract tests; see `docs/SLIDE_RULERS_ROTATION_TOPICS.en.md`. **Not yet E2E validated:** frontend npm build, browser gestures, real DB migration, mobile devices, historical live-results preview.
- Estimated RC gate closure **67%** (prior 65%); this is not production certification.

## 2026-10-23 — Accessible keyboard geometry on slide canvas (uncommitted)
- Focusable widget canvas items now provide arrow-key positioning (1 percentage point), Shift+arrows width/height resizing, and Alt+arrows rotation (5 degrees). Ctrl permits finer changes (0.1 position/size points, 1 degree rotation). All changes use existing widget position state and persistence pathways, and remain bounded by canvas dimensions. Interactive form controls are excluded from keyboard geometry handling. Visible keyboard focus styling and accessible instructions were added.
- Verification in this cycle: production backend TypeScript compilation and frontend TypeScript/Vite build **PASS** (1,579 transformed modules); Node tests **85/85 PASS**; Python tests **91/91 PASS**, including three new source/contract regressions. Keyboard interactions have **not** been exercised in a real browser with assistive technology; this is not a closed accessibility acceptance gate.
- Overall RC gate estimate remains **67%** pending real browser, database, CI, multi-replica and deployment checks. Last maintainer-confirmed CI green remains the prior baseline; all subsequent changes are uncommitted. No commit, push, tag or release performed.

## 2026-10-23 — Presenter results canvas placement and topic questions (uncommitted)
- The `results-button` on the projection screen now uses its saved complete rectangle and rotation; a legacy fallback remains available. Results stay presenter-only and use an accessible toggle region.
- The presenter Results panel includes the current activity aggregates, the timed-quiz leaderboard when applicable, and one paginated (10/page) topic-question list per topic widget.
- Local validation: backend TypeScript and frontend Vite production builds PASS; Node 90/90 PASS; Python 93/93 PASS, including two new presenter-results contract tests. No browser or PostgreSQL E2E validation in this cycle.
- **RC gate closure estimate remains 67%**. Remaining widget-specific graph settings, fully independent timed quiz widgets, and real synchronization/deployment tests are not completed. No maintainer-confirmed new CI, commit or release.

## Current cycle (2026-10-23)
2026-10-23 — Presenter `results-button` persists page aggregate visualization bars/pie/table. Backend/frontend builds and 90 Node + 93 Python tests PASS. **Still open:** per-widget configuration, multiple independent timed quizzes on a single page, browser/PostgreSQL E2E and PDF manual updates. Previous baseline CI green confirmed by user; this cycle not committed. RC gates remain 67%.

## 2026-10-23 — Timed leaderboard pagination (post-commit, pending user CI)
- Maintainer confirmed **commit and green CI** for `quorivio-0.1.0-dev-presenter-results-canvas-cumulative.zip`. This is the current commit boundary; the results-visualization cycle and this pagination cycle remain uncommitted. Older notes describing pre-boundary work as uncommitted are historical.
- The authorized presenter timed-quiz leaderboard now paginates at 20 correct responses per page with stable ordering by server-recorded elapsed time, submission timestamp and response ID. Rank numbering remains global across pages; page navigation is present in the presenter results screen and refreshes every two seconds.
- Backend and frontend production builds **PASS**; Node tests **90/90 PASS**, Python tests **93/93 PASS**. Database/browser E2E for this pagination remains outstanding.
- **RC closure remains 67%**. Independently scored concurrent timed widgets, per-widget chart settings, email MFA, cookie invalidation after MFA reset and infrastructure acceptance remain OPEN. This increment is not a release candidate.

## 2026-10-23 — MFA session revocation (uncommitted)
- Administrative MFA reset now transactionally sets `users.auth_revoked_at`, invalidating previously issued signed cookies on protected API calls and preventing revoked presenter cookies from authenticating new WebSocket connections. Existing instance-local sockets are closed as before.
- An additive SQL migration, two focused regression checks, and IT/EN technical notes were added. This addresses the previously identified stale-cookie risk, but **multi-replica socket termination and real PostgreSQL validation remain open**.
- Last user-confirmed commit/green CI was `presenter-results-canvas`; all subsequent changes remain uncommitted. RC closure estimate stays **67%** until integration gates are verified.

## 2026-10-23 — Batch security hardening (after last confirmed commit)
- WebSocket upgrade Origin now uses exact public URL origin comparison (scheme/hostname/port) instead of hostname-only comparison, matching mutating HTTP API protection; browsers from other schemes or ports cannot use a signed cookie for cross-origin live socket access. Origin-free authenticated non-browser clients retain existing behavior.
- Both presenter leaderboard endpoints reject invalid/fractional/overlarge page values with HTTP 400 instead of silently clamping or coercing. Response ranking order and page size are unchanged.
- Verified: backend TypeScript build PASS; frontend Vite production build PASS (1579 modules); Node tests 99/99 PASS; Python tests 95/95 PASS. No PostgreSQL, full browser, SSO-provider or Kubernetes E2E acceptance performed.
- RC gate audit still **37.5%** (40.0/100), with no gate advanced absent acceptance evidence. This is deliberately not a code-completion percentage.
- All developments since the maintainer-confirmed `presenter-results-canvas` commit remain uncommitted. No commit, push, tag or release performed.


## 2026-10-23 — Email MFA flow
Email MFA: login challenge endpoint, single-use PostgreSQL digest, UI and setting added; builds and code-contract tests pass; production E2E still pending.
RC weighted gate score unchanged at 37.5%; email MFA is partial until PostgreSQL/SMTP/browser integration passes.


### 2026-10-23 – Email MFA issuance hardening
Rate limit shared across replicas (3/account/minute), atomic single active challenge, migration cleanup and unique index. Build and regression evidence in `docs/EMAIL_MFA_ISSUANCE_HARDENING.en.md`. RC acceptance unchanged pending integration tests.

### 2026-10-23 — per-page uploaded backgrounds (partial multimedia cycle)
- Added `backgroundAssetId` to page/result design validation; server verifies image MIME, presenter ownership and session boundary at save time.
- Added per-page/result background asset selection and upload in the editor, and image background in presenter and participant rehearsal views.
- Public asset delivery recognizes backgrounds only on the currently open activity, preserving restricted access.
- Still open: canvas context menu, live audience visual parity, full browser/build and Kubernetes acceptance. RC weighted score held at 37.5%.

## 2026-10-23 — Canvas-first interactive page templates
- Added direct page actions for poll, quiz and timed quiz; each calls the existing authenticated activity API, uses starter options (and 30-second timed-quiz duration), refreshes the session and opens the created page in the widget editor.
- The legacy activity creation form is retained; option editing and answer-key management still use the existing activity editor. Full widget-only activity authoring is **not closed**.
- Validation: Python 146 passed (+7 subtests), Node 107 passed; production build attempted but blocked by unavailable Node typings/dependencies (`Buffer` TS2580). No browser/PostgreSQL/Kubernetes acceptance. RC remains **37.5%**.

## 2026-10-23 — canvas interactive widget configuration
- Added in-canvas configuration controls for question and timed-quiz widgets: response modes, answer options, correct answers, required responses, quiz duration.
- Preserved legacy activity APIs and editing paths. No version change.
- Local checks: 140 Python unittest cases; 107 Node tests passed. Full frontend build and browser/Kubernetes end-to-end acceptance pending.
- See `docs/CANVAS_WIDGET_ACTIVITY_EDITOR.en.md`.

## 2026-10-23 — Presenter interactive widget rendering
- Projected `question` and `timed-quiz` widgets now render their saved prompt, description, answer options, answer-mode guidance and (for timed quizzes) live countdown instead of a label-only placeholder. Correct answers are intentionally not exposed to the presenter projection.
- Text/post-it widgets also render their descriptions. Added responsive overflow handling and 3 static regression tests.
- Local validation: Python unittest discovery 145 passing (runner also prints a recover-CLI diagnostic during import), Node 107 passing. `npm run build` attempted and failed due to missing Node typings (`Buffer`, TS2580); browser, PostgreSQL and Kubernetes acceptance not performed. Weighted RC remains 37.5%.
- Open: participant/presenter end-to-end parity, full widget-only authoring, browser builds and Kubernetes verification.

## 2026-10-23 — Canonical timed-widget revision semantics
- Normalized timed-quiz answer-key comparison to match the live scorer: for single choice the nonempty legacy `correctOptionId` takes precedence; a one-element `correctOptionIds` array is equivalent when the legacy field is absent. Multiple-choice widgets use `correctOptionIds`. Default timed-quiz mode is single and duration is 30 seconds.
- Prevents spurious answer-revision increments and unnecessary rejection of live cosmetic/format-preserving edits. Genuine answer-key and duration changes remain protected.
- Added two Node regression tests; 109/109 Node tests passed and 145/145 Python unittest cases passed. Full TypeScript production build and Kubernetes/browser/PostgreSQL acceptance not validated in this cycle. RC remains 37.5%.
- Open: full widget-only authoring, live end-to-end, MFA/profile asset checks, production build and Kubernetes acceptance.

### 2026-10-23 — Timed widget database-clock consistency
- Timed widget submission checks expiry and computes elapsed milliseconds from the same PostgreSQL `clock_timestamp()` captured on the locked activity read, instead of each Node.js replica's system clock.
- Regression tests: `tools/tests/test_widget_database_clock.py`; local Python unit discovery 147 passed, Node API suite 109 passed.
- Production TypeScript build and real PostgreSQL / Kubernetes multi-replica browser validation remain pending; RC gates and baseline 37.5% unchanged.

### 2026-10-23 — PowerPoint editable portability groundwork
- Added `tools/pptx_portable.py` for PPTX text boxes -> portable Quorivio editable text widgets and portable JSON -> PPTX static text slides (opt-in `python-pptx`).
- Fixed the proprietary JSON importer to accept exported slide pages (previous export/import incompatibility).
- Added mobile editor/participant layout constraints and touch targets without altering stored canvas geometry.
- Verified standalone converter tests; full graphical format fidelity, direct in-browser PPTX editable import/export and touch-device acceptance remain OPEN. See `docs/POWERPOINT_PORTABILITY.md`.
- Release gate percentage unchanged pending full build, browser and Kubernetes acceptance.

### 2026-10-23 — Editable PPTX text-style round-trip
- Extended the optional text-box converter to retain explicit font family, point size, bold, italic and fixed RGB color on PPTX import/export. Local styled PPTX round-trip passed. Mixed formatting, master/theme semantics, in-browser export, production build and device acceptance remain OPEN. RC gate score unchanged at 37.5%.

### PPTX editable import hardening (2026-10-23)
- CLI: pre-parse OOXML ZIP size, entry-count and macro/executable checks, plus permitted-font filtering for portable import. New Python regression tests.
- Pending: editable PPTX import/export in browser, faithful rendering of non-text shapes, complete mobile E2E and acceptance gates.

### 2026-10-23 — Incremental editable PPTX + mobile interaction
- PPTX CLI: derive page headings from source text and round-trip text-box rotation; regression test added.
- Mobile: increase participant radio/checkbox touch targets and normalize response text areas without changing stored geometry.
- Validation: Python unittest discovery 153 passed; `npm test` 111 passed. Full frontend build and browser/Kubernetes acceptance not verified.
- PowerPoint fidelity, browser PPTX import/export, embedded shapes/assets and mobile device acceptance remain OPEN; weighted RC stays 37.5%.

### 2026-10-23 — Browser-integrated editable PPTX import/export
- Added authenticated `POST /api/presentations/import-editable` (creates a new editable session) and owner-authorized `GET /api/sessions/:id/export.pptx`, with Dashboard controls.
- Conversions run in the existing isolated converter service through `/portable-import` and `/portable-export`, with opaque job IDs, worker token, reservation locks, bounded input/output, malware scanning on import and temporary workspace cleanup. Converter image installs pinned python-pptx 1.0.2.
- Imports editable text boxes, positions, rotation and a subset of formatting; only supported text/interactive widget representations export to PPTX. Interactive activities become static visual content in PowerPoint. Original image-based PPTX/PDF import remains available as a separate fidelity-first option.
- Validation: 155 Python unittest cases and 111 Node.js tests passed; isolated PPTX worker round trip passed. Production TypeScript build FAILED owing to missing installed Node type definitions; no browser, cluster or database E2E run. Browser integrated fidelity and service deployment remain UNACCEPTED; RC gate unchanged at 37.5%.

### 2026-10-23 — PPTX import fidelity reporting / Rapporto di fedeltà PPTX
- Extended editable PowerPoint conversion to round-trip explicit underline formatting; added metadata-only import fidelity counts for skipped pictures, charts, tables and unsupported shapes and page overflow, returned from worker to API without including slide text or media bytes. / Estesa la conversione PPTX alla sottolineatura; aggiunto resoconto delle forme non convertite restituito dall’API senza contenuti privati.
- 157 Python and 111 Node tests passed locally. Image/shape editability, frontend build and real browser/mobile/Kubernetes testing remain open. Weighted RC unchanged at 37.5%.


## 2026-10-23 — Demo, presenza e carico
Added demo session transactional provisioning on registration/admin account creation (five activities), live cross-replica distinct participant presence widget, and authorized 500-audience staging load script. End-to-end cluster acceptance pending.

### 2026-10-23 — 500-user anonymous QR load topology
- Reworked `tools/load_500.py` to use anonymous QR invitation flow, cookie-isolated virtual participants, optional presenter and sharding across distinct load generators, optional locally bound source IPs, JSON metrics.
- Added `docs/ARCHITECTURE_500.md`, Italian counterpart, and an optional Helm staging capacity values profile; made ingress annotations configurable.
- **Open RC gate:** no actual 500-client measurement; cross-pod websocket event distribution, ingress capacity, resource sizing and synchronization require Kubernetes acceptance testing. Percentage unchanged (37.5%).


### 2026-10-23 — Fan-out reconnect hardening
Cross-pod PostgreSQL notification listener now re-synchronizes local WebSocket sessions after reconnect; tests cover recovery. Real multi-pod validation pending.

### 2026-10-23 Native PPTX geometry cycle
- Removed forced 12% × 8% minimum widget geometry from native PPTX import and API validation to preserve small objects. Added off-canvas loss reporting and round-trip geometry tests.
- RC weighted progress remains 37.5%; browser/Kubernetes acceptance and full frontend build remain unverified.

### 2026-10-23 — Native PPTX deduplicated media and OOXML validation
- Editable PPTX import now reuses a single stored asset for byte-identical PNG/JPEG objects repeated across slides; their widget instances and geometry remain independent.
- Preflight rejects unsafe/duplicate OOXML archive member names and encrypted ZIP entries.
- Regression coverage: repeated media import/export and unsafe ZIP entry rejection. Local test run: 169 Python tests and 113 Node.js tests passed.
- Browser/full TypeScript build and real PostgreSQL/Kubernetes acceptance **not validated**. Overall verified RC gate value remains **37.5%**.

### 2026-10-23 — Native PPTX import media guard
- Fixed MIME/size versus remaining media-quota precedence in `tools/pptx_portable.py`; unsupported picture formats can no longer enter staged session assets.
- Added regression coverage to `tools/tests/test_pptx_portability.py`.
- Local checks: 170 Python unittest cases passed; 113 Node tests passed. Browser, PostgreSQL, Kubernetes and production frontend build not certified in this cycle.
- PPTX native vector shape fidelity and full editing remain open. RC gate matrix unchanged pending end-to-end acceptance.


### 2026-10-23 native PPTX shape color round-trip
Post-commit development: native rectangular/rounded shape fills and strokes preserved in PPTX import/export and projection widget style. Local Python/Node checks passed; browser/K8s acceptance pending.

#### 2026-10-23 — Native PPTX ellipse and triangle shape round-trip
- Added editable shapeType support for oval and isosceles-triangle PPTX text autoshapes, including validated API styles and presenter approximations; preserved rectangle compatibility.
- Round-trip regression added, 173 Python tests and 113 Node tests passed locally. Full production build/browser/Kubernetes acceptance not claimed.
- RC gate percentage remains 37.5%; no external changes or commits performed.

### 2026-10-24 — Full-page editor unsaved edits
Added a baseline signature for widgets, headers and backgrounds; unsaved-change indicator, save-state guard, confirmation on page navigation/close and beforeunload. Full browser validation pending.

### 2026-10-24 — Full-page editor thumbnail fidelity and draft safety
- Page filmstrip previews now render the saved page's widget positions, sizes, labels, and supported background URLs instead of only the title. The preview remains read-only and is capped at 24 widgets per page.
- Reordering pages (drag-and-drop or arrow buttons) and returning to the dashboard now guard against discarding unsaved canvas edits.
- Verification: 186 Python unit tests and 113 Node tests pass locally. Full TypeScript/Vite build and actual browser/Kubernetes tests have **not** been verified in this cycle.
- RC acceptance stays **37.5%**; other features (PPTX complex elements, full mobile interaction, end-to-end multi-replica synchronization and accessibility) remain open.

## Portable Quorivio archive cycle (2026-10-24)
Implemented native self-contained `.quo` ZIP export/import, with asset manifest, SHA-256 verification, strict ZIP validation, fresh join credentials and a dashboard import/export flow. Legacy JSON definition-only API remains. Local checks: 190 Python and 116 Node tests passing. Real browser/database cross-instance acceptance and complete TypeScript/Vite build remain pending. RC gate stays at 37.5%.

### 2026-10-24 — Editor geometry stabilization
- Matched pointer and keyboard resize minimums to the 0.01%-sized shapes already accepted by the server and native PPTX conversion. Preserved four decimals instead of one to avoid silently enlarging tiny imported objects.
- Confirmed that keyboard geometry shortcuts ignore editable input fields.
- Local tests: 193 Python and 116 Node.js passed. No full browser/production build or Kubernetes acceptance in this cycle; RC remains 37.5%.

### 2026-10-24 — Editor ordering race hardening (post-commit cumulative)
- Serialized page-order requests while preserving unsaved-edit confirmation and full-screen editor navigation.
- Added an `aria-busy` state, disabled filmstrip dragging/reordering while a reorder persists, and ignored late order snapshots belonging to a previously selected session.
- Added targeted Python regression tests. No database migration, public API change, GitHub modification, or cluster deployment.
- This is **not** completion of the full software backlog: PPTX complex OOXML fidelity, MFA and mobile acceptance, integration/production build, security review, and Kubernetes E2E remain open. RC gate stays **37.5%**.
- Validation in this cycle: 204 Python unittest cases and 116 Node tests passed; ZIP integrity passed. Local `npm run build` did **not** pass (Node typings unavailable in this container, TS2580 in `totp.ts`); CI/browser/Kubernetes not re-run.

## 2026-10-24 — Canvas multipointer gesture ownership
- Added pointer identity to in-progress canvas gestures: secondary touches cannot start over an active drag, resize or rotate operation, and unrelated pointer moves/releases/cancels are ignored. Mouse gestures accept only the primary button.
- Updated gesture regression contracts and added two multipointer tests. Local checks: 209 Python tests and 116 Node tests passing.
- Local reproducible npm installation remains blocked: `npm install --offline` reports ENOTCACHED for `@types/bcryptjs`; TypeScript/Vite build, browser/device and Kubernetes acceptance remain unverified. This change does not close the editor or RC gates.
- Verified RC score: 37.5%, unchanged. No commits or remote mutations.

### 2026-10-24 — Unified completion audit: independent authenticator enrolment
- Removed the erroneous SMTP prerequisite from TOTP authenticator setup. TOTP is available independently of email delivery; email MFA continues to require SMTP.
- Protected the authenticator provisioning response from intermediate HTTP caching with `Cache-Control: no-store, private`; the QR endpoint already carried the same header.
- Added Node regression contracts covering independent TOTP/email enrolment and changed the older Python contract that enforced the incorrect coupling.
- Validation of this cumulative revision: Python unittest 218 PASS, API Node tests 118 PASS. Local `npm run build` FAILED because the container has no installed Node typings; this is **not** evidence of a clean production build. Integration/browser, real PostgreSQL, multi-replica, advanced OOXML, security and GDPR acceptance remain OPEN.
- RC score remains at the last validated gate level (37.5%). Do not mark the software complete.

### 2026-10-24 — Unified completion cycle / portable bundle integrity
- Hardened local/central ZIP consistency, canonical and disjoint entry layout, MIME signature checks and adversarial bundle regressions.
- Tests: 218 Python and 120 Node passing; production build and real integration are not certified here.
- See `docs/UNIFIED_COMPLETION_PROGRESS_2026-10-24.md`. RC gate remains 37.5%, not complete.

## 2026-10-24 — Native PowerPoint grouped shape recovery
- Flatten nested OOXML shape groups into independently editable widget candidates with child-coordinate transforms.
- Fidelity report explicitly marks flattened groups as lossy.
- Local verification: 223 Python, 120 Node.js API. Fresh build blocked by missing installed Node typings; not RC.
- See `docs/UNIFIED_COMPLETION_PROGRESS_2026-10-24.md` for detailed open gates.

## 2026-10-24 — Integrated macroarea continuation: chart titles and OIDC boundaries

- Native PPTX chart titles are now imported as independently editable text widgets, respecting the existing 16-widget/page limit. Chart series, axes, plot and styles remain unsupported and are explicitly counted as lossy in fidelity reports.
- OIDC ID-token claim checks reject excessively old `iat`, non-finite validity claims and validity intervals longer than 24 hours, in addition to existing issuer/audience/nonce/signature requirements. Regression tests added.
- Local evidence: 224 Python unittest tests PASS; 121 Node.js tests PASS. The full npm build was attempted but could not complete because Node TypeScript declarations are not installed in this environment (`TS2580`), not because compilation success has been established.
- **Not closed:** whole-product RC, complex PowerPoint charts/SmartArt, end-to-end MFA/SSO, PostgreSQL live participant flows, across-instance bundle import, browser/device accessibility, real 500-participant capacity, security/GDPR and reproducible CI for this revision. All require additional implementation or external validation.
- No changes to repositories, running servers or Kubernetes.

## 2026-10-24 — Cumulative integrated package handoff
- See `docs/CYCLE_DELIVERY_2026-10-24.en.md` for a verified baseline delta, performed tests, explicit blocks and acceptance next steps.
- Local compilation PASS, Node 126/126 PASS, Python 224/224 PASS; CI PostgreSQL end-to-end step added but not run locally.
- Matrix remains 40.0/100; no RC claim; no external mutations.

### 2026-10-24 integrated hardening follow-up
- `.quo` importer now enforces aggregate declared ZIP expansion quota before payload inflation and decodes manifest as strict UTF-8 (rejecting ill-formed bytes); exporter enforces the total compressed ZIP size bound.
- Added portable archive rejection tests. PostgreSQL, real browser/device, external SSO and 500-user live load are **not** validated in this environment.
- Local API TypeScript compilation and Node/Python suites exercised; Vite bundling blocked by archived esbuild binary platform mismatch. Do not promote RC gates solely on these tests.

## Cycle 2026-10-24 — mobile pointer gesture CSS reconciliation
- Fixed the 700px mobile breakpoint overriding canvas widget `touch-action:none` with `manipulation`, which could cancel pointer capture during drag, resize and rotation. Native form-control touch interaction retained.
- Added 3 mobile pointer regression tests (`tools/tests/test_mobile_touch_capture_contract.py`).
- Local verification: API TypeScript build PASS; frontend TypeScript noEmit PASS; Node tests 131/131 PASS; Python tests 235/235 PASS. Full Vite bundling BLOCKED by mismatched offline esbuild native binaries; retest in GitHub Actions. No browser/device or live database acceptance was performed. RC matrix unchanged: 40.0%.

### 2026-10-24 — Page reorder validation hardening
- Replaced permissive UUID-shape matching with strict UUID version/variant validation.
- Reject duplicate existing page identifiers and use linear-time set membership instead of repeated scans.
- Added three Node.js regressions; focused suite: 8/8 PASS.
- RC gate A2 remains partial pending browser and cross-device acceptance. No production infrastructure was touched.

### 2026-10-24 — Multi-gate acceleration: live authorization lifecycle
- Strategy switched to full vertical-slice acceptance; see `docs/RC_ACCELERATION_PLAN.en.md` and `.it.md`.
- Hardened the 10-second WebSocket audit to revalidate all sessions, presenter role/membership and participant membership against PostgreSQL, with fail-closed behavior on database errors. Added policy regression tests for expiration, presenter removal, role/credential revocation and participant removal.
- Local: backend TypeScript PASS; frontend TypeScript/Vite PASS; Node 138/138 PASS; Python 235/235 PASS. No PostgreSQL/multi-replica E2E evidence; B1–B4 remain partial. Matrix remains 40.0%.

## 2026-10-24 — Live delivery reliability

- Added per-session snapshot coalescing and 2 MiB slow WebSocket consumer protection; five Node regression tests. Full frontend Vite and backend TypeScript builds PASS, Node 143/143, Python 235/235. B1 remains partial pending real PostgreSQL/multi-replica and browser acceptance. See `LIVE_DELIVERY_RELIABILITY.en.md`.

### 2026-10-24 — Session-bus reconnection hardening
- PostgreSQL LISTEN reconnects if the mandatory local snapshot resynchronization fails, instead of silently leaving stale browser clients.
- Added regressions for both failed LISTEN and failed resynchronization.
- Acceptance gate B1 remains partial: no PostgreSQL multi-replica browser validation was performed.

### 2026-10-24 — Session bus stale-listener fencing and error recovery
- Fence PostgreSQL LISTEN notifications by active listener identity and lifecycle, preventing callbacks from retired connections or after shutdown from sending obsolete updates.
- On a rejected notification handler, log and force a reconnect/resnapshot rather than silently discarding the update.
- Two additional Node regressions. Full local checks: backend TypeScript and frontend Vite PASS, Node 150/150 PASS, Python 252 passed (+10 subtests).
- Gate B1 remains partial; these are simulated listener tests, not PostgreSQL multi-replica acceptance. No live infrastructure was changed.

## 2026-10-24 — Live queue error propagation and completion semantics

Changed the per-session snapshot queue so all concurrent callers await the same final coalesced update, failed reads are reported to callers after pending refreshes drain, and queue entries are cleaned after errors. Listener resynchronization no longer discards failures. Added two regression tests. Local builds PASS, Node 152/152, Python 252/252 (10 subtests). B1 remains partial until PostgreSQL multi-replica browser acceptance.

## 2026-10-24 — PostgreSQL-backed live lifecycle acceptance gate (B1–B4)

- Added `tools/ci_live_http.py` and made it a mandatory CI step following the existing PostgreSQL-backed portable/profile smoke, reusing the changed disposable admin password.
- The test creates and activates a session, opens a poll, enrolls **24 separate participants** with independent cookie jars, submits concurrently, checks exactly-once storage and duplicate idempotency, verifies aggregate report privacy, closes the poll, and rejects late answers.
- The same smoke opens a **five-second timed quiz**, checks one accepted answer, PostgreSQL-clock expiry rejection, and the report's exact count. It then closes the session and verifies public join denial.
- Added two static CI contract tests to ensure the new real-database gate cannot silently disappear or execute before the password transition.
- **Verified locally:** backend and Vite builds PASS; Node 154/154 PASS; Python 239/239 PASS; Python script compiles. **Not executed locally:** PostgreSQL HTTP smoke, WebSocket cross-replica, browser/device, or 500-client load. The CI workflow must execute the new gate on the next authorized push; no claim of green remote CI is made.
- **RC matrix remains 40.0%**. B1–B4 remain partial until runtime evidence and browser/distributed acceptance are available. This is test infrastructure, not a closed gate.


## CI hotfix after commit 22daad0 (2026-10-24)

GitHub Actions run 40128742733, job 120975700188: the PostgreSQL-backed portable HTTP test failed on first bundle import with `invalid_bundle_definition` (HTTP 400). Root cause: `portableSession()` selected PostgreSQL `reference_date` (DATE) without casting; node-postgres returns a JavaScript Date, and bundle JSON serialized it as an ISO timestamp rather than the required `YYYY-MM-DD`. Fix: select `reference_date::text AS reference_date`. Added an HTTP assertion on `/api/sessions/:id/export.json` to catch future regressions. Local API TypeScript build PASS; 154/154 Node tests PASS; 254 Python tests PASS (10 subtests). The PostgreSQL HTTP workflow must be rerun after commit; do not mark the gate accepted before CI succeeds.


### 2026-10-24 — CI concurrent live throttle hotfix
CI hotfix: PostgreSQL HTTP portable test now passes; live concurrent smoke reached the database-backed shared IP rate limit (429). Added ephemeral, 64-hex-character CI-only load token to the existing non-production bypass, preserving production throttling. CI rerun required.

## 2026-10-24 — Mandatory PostgreSQL two-replica WebSocket acceptance (after green CI baseline)

- Added `tools/ci_live_replicas.py`, a real two-process HTTP/WebSocket integration test with both API replicas connected to the same PostgreSQL 18 service.
- CI now starts the second API on port 8081, verifies readiness, executes the two-replica test, and always terminates both processes while printing their logs.
- The test validates presenter and participant sockets on opposite replicas, cross-replica activity opening, answer aggregation, activity closing, session closing, and withholding unpublished results from participants.
- CI test uses an ephemeral, non-production-only load token; production rate limits remain enforced.
- The user confirmed the previous `ci-live-throttle-hotfix` baseline committed and CI green. This change is **after** that baseline.
- Gate B1/B4 **remain partial** pending execution of the new CI gate and independent browser/500-client acceptance; do not infer success from static tests.
- Local verification for this cycle: 154/154 Node tests PASS, 242 Python tests PASS (unittest discovery), backend TypeScript and frontend Vite builds PASS. New two-replica runtime smoke is not executable locally (no PostgreSQL daemon/container); awaiting CI.

### Ten-cycle consolidated capacity / multi-replica acceptance batch (2026-10-24)

**Single-package policy:** no intermediate archives; this batch consolidates ten focused
implementation/validation interventions before the next maintainer commit.

1. Fixed aiohttp loopback IP cookie persistence for anonymous load clients.
2. Enforced UUID session identifiers and safe QR token syntax in the load CLI.
3. Enforced participant WebSocket snapshot privacy and session identity during load.
4. Recorded measured shard elapsed time for operator reconciliation.
5. Validated finite, ordered percentile summaries in the shard aggregator.
6. Added an HTTP test proving participant cookies cannot access presenter reports.
7. Asserted unpublished results remain hidden when a cross-replica activity opens.
8. Tested cross-replica duplicate response idempotency.
9. Added a post-vote WebSocket privacy check on the second replica.
10. Added an opt-in disposable 500-participant same-session CI acceptance runner, with
    ephemeral load credentials, a single presenter observer and guaranteed cleanup.

**Gate audit correction:** D2 moves from `open` to `partial` (40.0% -> 43.0%) because
the maintainer explicitly confirmed a green PostgreSQL 18 CI baseline including the
schema bootstrap and portable/profile HTTP smoke. This is a correction to the
conservative evidence ledger, not a claim of completed backup/restore or migration.
No additional gate has been accepted. The two-replica test and the 500-client test
are **not claimed passed** until the remote CI reports their results. The capacity
run is explicitly opt-in under GitHub Actions `workflow_dispatch` / `capacity_test`;
normal commits do not generate 500 clients. PostgreSQL 18 local execution, multi-
architecture runtime, browser and production-provider acceptance remain open.

**Local validation for this batch:** 154 Node unit tests, 248 Python tests, API
TypeScript and Vite production builds PASS. No live PostgreSQL or browser run in
this environment. See `docs/RC_GATE_MATRIX.json` for the 43.0% audit.

## 2026-10-24 — consolidated functional batch: disaster recovery and replica acceptance

**Baseline:** maintainer-confirmed green `ci-live-throttle-hotfix` commit. The previous ten-cycle
archive was **not confirmed committed**, and this cumulative batch retains its changes.

**Ten substantive internal interventions, one package:**

1. **Atomic backup publication:** write a private temporary archive on the destination filesystem,
   verify it and publish with an exclusive hard link, refusing overwrites and incomplete archives.
2. **Bounded archive generation:** cap individual objects, total bytes, file count and manifest size;
   hash source files without loading whole assets into memory.
3. **Strict archive path validation:** enforce canonical two-component asset paths and reject
   traversal, absolute paths, backslashes, duplicate archive members and malformed records.
4. **Backup integrity before publication:** re-open and verify the completed archive, catching
   checksum mismatch or source mutations during capture.
5. **Restore staging:** verify and stage all assets in a temporary sibling directory before
   attempting PostgreSQL restore; publish only after database restore succeeds.
6. **Destination safety:** refuse symlink/nonempty asset destinations and re-check before publication.
7. **Adversarial regression coverage:** seven additional tests cover traversal, duplicates,
   corrupt metadata, symlink destinations, failed database restores and overwrite refusal.
8. **Real PostgreSQL 18 DR acceptance:** new `tools/ci_backup_restore.py` backs up the disposable
   CI database, restores to a separate fresh database, compares user/session/activity/answer
   row counts and verifies asset bytes and overwrite rejection.
9. **Mandatory CI integration:** run the DR acceptance against the existing PostgreSQL 18 service
   and clean up the temporary restored database even on failure.
10. **WebSocket replica acceptance accuracy:** discard queued pre-vote snapshots before requiring
    a fresh participant notification; avoid falsely passing the post-vote privacy check.

**Locally verified:** 154/154 Node tests, 255/255 Python tests, backend TypeScript and
frontend Vite production builds PASS. PostgreSQL 18 fresh-database restore and the two-replica
WebSocket scenario require the next CI run. No claims of remote execution or RPO/RTO
acceptance are made. D2 remains `partial` and the overall gate audit remains 43.0% until
its PostgreSQL acceptance evidence is available. No GitHub commit/push/tag/release was made.

### CI PostgreSQL 18 client hotfix (2026-10-24)
- GitHub Actions run 40133452409 failed during DR backup: Ubuntu supplied pg_dump 16.15 against PostgreSQL 18.6.
- CI now installs PostgreSQL client 18 explicitly and checks pg_dump/pg_restore versions before integration.
- Live HTTP and two-replica WebSocket acceptance passed in the failing run. DR acceptance remains pending until the next CI run.
- No RC gate was marked accepted solely on the basis of this fix.


### 2026-10-24 — PostgreSQL DR operational safety batch (post-green baseline)

Maintainer confirmed green CI with PostgreSQL 18 two-replica WebSocket and fresh-database disaster recovery acceptance. This batch makes restore refuse populated databases before `pg_restore`, rejects unreadable preflight output, verifies staged dump and assets against the original manifest again before database modification, checks regular files at archive creation, and expands adversarial tests. The mandatory CI DR smoke now verifies refusal to restore into its populated source database, schema parity, private asset permissions, and reports backup/restore durations as **CI samples only**, not RTO/RPO guarantees. Local Python suite: 261 tests PASS. The next CI has not run on these changes. D2 remains partial pending operational rehearsal, retention/encryption and production-like RPO/RTO validation; the overall audit remains 43.0%.

### 2026-10-24 — Editor functional batch: history and widget clipboard

Based on the latest cumulative PPTX/DR package (not yet confirmed committed). The
editor now offers page-scoped Undo/Redo with toolbar and Ctrl/Cmd+Z, Ctrl/Cmd+Shift+Z
(or Ctrl/Cmd+Y) outside text inputs. A pointer drag/resize/rotation is one undo
operation, even when it produces many intermediate updates; cancellation restores
the original geometry without adding a history entry. The bounded 60-step history
is reset on page changes, preserves unsaved-draft detection, and clears redo after
new edits. Widget Copy/Cut/Paste operates inside the canvas, assigns fresh widget
IDs, preserves editable options/media/style, and constrains placement to the slide.
Keyboard clipboard shortcuts are scoped to the canvas and never intercept form inputs.

**Ten functional checks:** undo, redo, divergent-edit invalidation, gesture grouping,
gesture cancellation, page isolation, history limit, copy independence, paste bounds,
and duplicate-ID rejection. **Verified locally:** 163/163 Node tests, 272/272
Python tests, API TypeScript and web TypeScript/Vite builds PASS. No real browser,
mobile device, 500-participant capacity, or new CI run in this batch. A1/A3 remain
partial and RC audit remains 43.0% until browser acceptance evidence is available.
No commit/push/tag/release performed.

### 2026-10-25 — Editor multi-widget layout batch (after last green CI baseline)
- Delivered shift-click multi-selection, Ctrl/Cmd+A, accessible selection checkboxes and deselection, ten alignment/size/distribution actions (left/right/top/bottom/center X/Y, same width/height, distribute X/Y).
- Geometry is constrained to the 0–100% canvas; operation updates are atomic and share existing per-page undo/redo. Selection remains page-scoped because the editor is keyed by session/page.
- Evidence: 171/171 Node tests, 272/272 Python tests, TypeScript API/web builds PASS; new arrange-widget unit suite PASS.
- Browser acceptance NOT passed: headless Chromium was available but navigation to localhost and file URLs was blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). Optional `tools/ci_browser_editor.py` provided for an unrestricted Playwright host. No fabricated browser sign-off.
- RC A1 remains partial and verified score unchanged at 43.0%; real-browser interaction, persistence, PPTX corpus and 500-participant capacity remain open.


### Chromium browser acceptance navigation hotfix (2026-10-25)

The GitHub Actions browser gate failed because the Playwright fixture expanded the session details but never clicked the nested Open session button. The test now opens the session dashboard before requesting the page editor. Browser rerun is pending; no A1 acceptance claimed.

### 2026-10-25 — 30-intervention conversion/atomic-publication batch

**Committed baseline:** audience 20-cycle package; GitHub run 40144692900 quality and container build SUCCESS, browser editor + real PostgreSQL participant acceptance PASS, publication SKIPPED. The earlier 500-user opt-in PASS remains valid.

Delivered 30 grouped functional/security interventions across flattened PPTX admission, PDF rendering, input identity, numeric slide order, PNG validation and quotas, private atomic import/export, strict worker HTTP and mandatory CI conversion prerequisites. See `docs/RC_CONVERSION_30_CYCLES.en.md` and `.it.md` for the exact 30-item inventory, remaining criteria and tests.

**Local:** 215 Node, 340 Python (58 new), TypeScript API and Vite web builds PASS; real 12-page Poppler PDF and LibreOffice PPTX conversion PASS. **New CI not run.** D4 remains partial; overall RC audit stays **45.5%**. No commit/push/tag/release.

### 2026-10-25 — Second 30-intervention batch, both conversion batches uncommitted

The confirmed committed baseline is Audience 20 Cycles. Both the preceding conversion 30-intervention batch and this second 30-intervention batch remain **uncommitted** and are combined in the new cumulative package. Improved full PNG/JPEG stream verification, OOXML admission and XML relationship parsing, fail-closed export preflight, media budgets, atomic exclusive PPTX/JSON publication, private permissions, SHA-256 source identity and worker-root symlink rejection. Detailed inventory: `docs/RC_CONVERSION_SECOND_30_CYCLES.en.md`. Local checks: **375 Python, 215 Node, API/web builds PASS**. New GitHub CI has not run. D4 remains partial; RC **45.5%**. No commit/push/tag/release.


### 2026-10-25 — Third 30-intervention conversion batch, still uncommitted

The cumulative package now includes **90 interventions since the confirmed Audience 20 Cycles commit**. Added full PNG chunk CRC and pixel decoding, encrypted/JavaScript PDF rejection, complete OOXML XML/DTD/URI/ActiveX/OLE/macro preflight, and strict worker HTTP Bearer/framing handling. **43 new behavioral tests** (418 Python, 215 Node); backend/frontend builds PASS. See `docs/RC_CONVERSION_THIRD_30_CYCLES.it.md` and `.en.md`. New GitHub CI and container build are still pending; D4 remains partial, **45.5%**. No commit/push/tag/release.

### 2026-10-25 — Fourth 30-case conversion hardening batch (still uncommitted)

Added OOXML relationship, encoded URI/path, traversal, numeric geometry, font, color, shape-type, media-ID and symlink safeguards. Export now serializes verified image bytes without reopening mutable media paths. 30 new behavioral regressions: **448/448 Python PASS**. Node/build not rerun because npm dependencies are absent locally. New CI and container build pending. Details in `docs/RC_CONVERSION_FOURTH_30_CYCLES.en.md`. Declared cumulative total since Audience commit: **120 interventions/checks**; **45.5%** unchanged, D4 partial. No commit/push/tag/release.


### 2026-10-25 — Fifth conversion batch: native slide backgrounds and text alignment (uncommitted)

Thirty real PPTX behavior scenarios now cover editable solid RGB backgrounds, horizontal text alignment and vertical anchoring, negative export admission and truthful fidelity warnings for gradients/mixed alignment. API validates the new style and page properties; editor, presenter projection and rehearsal expose them. Added six Node API tests. **221 Node, 478 Python, API/web production builds PASS locally**. The five conversion batches since the committed Audience 20 Cycles baseline total **150 distinct interventions/checks**, not 150 new macrofeatures. CI and independent real-world PPTX visual corpus pending; RC remains **45.5%**, no commit/push/tag/release. Inventory: `docs/RC_CONVERSION_FIFTH_30_CYCLES.en.md`.

### 2026-10-25 — Seventh 30-case conversion batch (210 uncommitted cumulative)

Native PowerPoint picture crop now survives editable import/export as fractional metadata, with deduplicated original images, crop-aware projection/rehearsal, keyboard-accessible crop editor and reset, strict API/export validation and truthful loss reporting for unsupported negative overscan. 30 acceptance scenarios include 12 actual LibreOffice/Poppler image comparisons. Local **225 Node / 548 Python PASS**, API/web builds PASS. See `docs/RC_CONVERSION_SEVENTH_30_CYCLES.en.md`. CI not yet run; A3/D4 partial, RC **45.5%**. No commit/push/tag/release.

### 2026-10-25 — CI TS17001 hotfix after committed editor 90-cycle batch

Maintainer confirmed the 90-cycle editor package was committed. GitHub run `40209267607`, quality job `121216807167`, failed at the web production build (`apps/web/src/main.tsx:568`, TS17001): the conflict-inspection button declared `disabled` twice. Fixed by combining both disable predicates into a single JSX attribute (`pageSavePending || !!mergeCandidate?.local`), preserving both guards. Added `tools/tests/test_editor_jsx_duplicate_disabled_hotfix.py` regression. GitHub quality gate stopped after 314/314 Node tests passed; container build and publication were skipped, not failed. The next commit contains **only this hotfix**; no new 30-intervention batch. The new GitHub CI and Chromium/PostgreSQL end-to-end acceptance remain pending. RC gate A1 remains partial; overall audit **45.5%** until new evidence. No commit/push/tag/release by the assistant.

### 2026-10-25 — Full Chromium native top-layer cookie hotfix
GitHub CI standard 40213703957: quality, container and publication SUCCESS (maintainer confirmed, independently checked). Full CI 40215782964 / quality job 121236484765 FAILED in `tools/ci_browser_editor.py` because the `.welcome` dashboard intercepted the real `Ho capito` click, even after the prior body portal change. A portal with high `z-index` alone did not pass the browser hit test. Changed the accessible functional-cookie notice to a native HTML `<dialog>` opened via `showModal()` (browser top layer), with Escape cancellation disabled and an explicit cookie acknowledgement required. Both mock and real PostgreSQL browser acceptance assert `:modal` before attempting the real click. Local: 314 Node, 630 Python, API and web TypeScript/Vite builds PASS; independent Chromium native top-layer hit-test PASS. Full application Chromium acceptance remains UNVERIFIED locally: localhost navigation blocked by environment (`ERR_BLOCKED_BY_ADMINISTRATOR`); new GitHub `browser_test=true` CI required. RC audit remains 45.5%; no commit/push by assistant.

### 2026-10-25 — Full Chromium mobile visual viewport hotfix
The CI artifact `chromium-editor-failure` was inspected. A Chromium local replay of the saved mobile DOM reproduces the same click timeout. With a 390×844 touch-capable browser viewport, the overflowing page can produce a **layout viewport 574×1243**, while the **visual viewport is 390×844**. Bottom-fixed modal placement puts the button near **y=1173**, below the touchable visual viewport; Playwright reports the dialog as intercepting the click. Merely increasing timeouts, raising z-index, or forcing the click does not address the defect.
Mobile dialog now top-anchored; actual browser regression desktop/mobile PASS, 314 Node and 633 Python PASS, API/web builds PASS. Full CI rerun pending; RC 45.5% unchanged. See `docs/RC_CHROMIUM_MOBILE_VISUAL_VIEWPORT_HOTFIX.en.md`. No commit/push by assistant.

### 2026-10-25 — Full Chromium real PostgreSQL editor fixture hotfix
GitHub full CI 40220288310 / quality job 121250301296 passed the preceding opt-in browser editor, PostgreSQL HTTP CAS, and Chromium participant acceptance steps, but failed at real PostgreSQL editor rebase assertion (`ci_browser_editor_postgres.py:101`). The browser correctly detected a same-coordinate conflict (local x=12, server x=10), caused by the test's collaborator payload resetting the already-saved x=11 coordinate while changing a label. The test now constructs a label-only remote CAS PATCH from the latest server snapshot and asserts the saved x positions remain [11,41,75]; deliberate same-label conflict resolution remains enforced. Eleven behavioral regressions added. See `docs/RC_CHROMIUM_REAL_EDITOR_MERGE_FIXTURE_HOTFIX.en.md`. Local verification: **644/644 Python**, **314/314 Node**, backend TypeScript and frontend TypeScript/Vite builds PASS; isolated Chromium desktop/mobile viewport PASS. Full real PostgreSQL Chromium rerun pending. RC 45.5% unchanged. No commit/push by assistant.


### 2026-10-26 — RC acceleration batch: retention, durable cleanup and fail-closed preflight

Fixed a concrete privacy defect: automatic purge ignored per-session retention. Administrator policy now defaults new sessions without overriding existing session choices, and only the owner can change retention. Added a transactional PostgreSQL filesystem cleanup outbox with persistent retry and replica-safe leases. New PostgreSQL acceptance and a fail-closed RC preflight were added. See `docs/RC_RETENTION_AND_RELEASE_PREFLIGHT.en.md`. Local checks: 386 Node, 697 Python (recheck at delivery), API/web builds PASS. **Not RC-ready:** new CI/PostgreSQL tests and independent sign-offs pending; audited score remains 45.5%. No commit/push/tag/release.

### 2026-10-26 — GitHub CI MFA shared-IP quota hotfix (after committed opt-in publication)

**Committed baseline**: SHA `723dda022eedb6412bb305f58f6ddab48be0e8ef` from the opt-in Docker publication and TLS SMTP MFA acceptance batch; GitHub Actions run `40349577790`, quality job `121675471288` FAILED at `tools/ci_email_mfa_postgres.py` (final `GET /api/auth/me`: expected 200, got **429**). All **433 Node tests**, production frontend/backend build and PostgreSQL profile lifecycle passed; container build was SKIPPED; importantly, Docker publication was SKIPPED as intended.

**Root cause**: the older portable/profile HTTP E2E and the new MFA E2E share the same loopback IP and PostgreSQL-backed fixed window of **100 API requests/minute**. The MFA scenario reached that quota before its final assertion; it did not demonstrate an OTP verification failure. The existing ephemeral `LOAD_TEST_TOKEN` exception is already restricted to `NODE_ENV != production`, requires at least 32 characters and is compared with `timingSafeEqual`. The MFA script now requires this token for **explicitly local disposable CI only**, sends it in both its HTTP request helpers (including parallel OTP checks), and the workflow explicitly supplies it. The generic production limiter and MFA OTP-specific attempt counters/expiry/replay controls remain unchanged.

**Adjacent CI log hardening**: both generated test tokens are registered with GitHub `::add-mask::` before being exported; the disposable SMTP startup reads its password from the runner environment instead of expanding a GitHub expression into visible script text. Secrets are test-only, never committed. Added a 5-case Python regression covering both request paths, invalid OTP status, loopback/token guards and fail-closed production policy.

**Not yet verified on GitHub**: run standard CI after this hotfix commit, requiring MFA PostgreSQL + TLS SMTP acceptance, retention, live concurrency, container build PASS and publication SKIPPED. The RC matrix remains **48.0%** (1 accepted / 15 partial / 2 open); no gate promoted on local tests. No commit/push/tag/release performed by the assistant.

### 2026-10-26 — Real moderation and concurrency batch after green GitHub baseline

After committed SHA `c44a3cb...` and fully green Actions run `40359804334`, implemented one coherent 40-item B3 batch: atomic question limits under PostgreSQL row locks, page-close fencing, safe/idempotent votes and words, private paginated moderator queues, filtered counters, reversible and atomic bulk decisions, participant/presenter accessibility feedback, real PostgreSQL/Chromium acceptance scripts. **442 Node PASS, 52 relevant Python PASS.** New real CI tests not yet run; no complete local Python discovery or API/web build due unavailable dependencies. Gate B3 remains partial, RC **48.0%**, publication opt-in; no commit/push/tag/release. Details: `docs/RC_MODERATION_CONCURRENCY_BATCH.en.md`.

### 2026-10-27 — Full Chromium accessible Save-locator strict-mode hotfix

Maintainer reported GitHub workflow `40479089027`, quality job `122104572150`, SHA `238e184e16b658fa97f9ef57de5c3e352ce05615`: **FAILED** at `tools/ci_browser_editor.py:190` with Playwright strict-mode violation. Browser bootstrap and the real nested contextual CSS desktop/mobile preflight both **PASSED**. Root cause: substring accessible-name matching for `get_by_role('button',name='Salva layout')` matched BOTH the exact text button and the new icon-only `Salva layout della pagina` button. The same ambiguous locator appeared ten times in the PostgreSQL browser fixture. Both fixtures now use the shared `editor_save_button(page)` helper, scoped to the graphical editor region and `exact=True`, for clicks and disabled/enabled assertions. Added Python AST/static-contract regression and an isolated real-Chromium desktop/touch acceptance fixture with deliberate collision, actual click, and disabled state. Opt-in CI runs that preflight before the full application editor. No changes to production React UI, API, database or publishing. **Full application browser CI remains pending after commit**, and RC gate score remains **48.0%** until confirmed. No commit/push/tag/release executed by assistant.


## 2026-10-27 — Chromium mobile accessible-disclosure overlay (CI 40510491774)

- Commit inspected: `a26ce48ea7d90bfdfe06e114398e2971e7846810`. The Chromium CSS and Save locator preflights passed, but mobile editor failed when the open alignment popup intercepted the accessibility disclosure summary; no page errors.
- Fixed overlay stacking and React disclosure toggle; updated mock and PostgreSQL browser acceptance, added mandatory overlapping-hit-target Chromium preflight and six regression contracts. Previous stylesheet reproduced failure; corrected stylesheet passed desktop/mobile Chromium checks. Local Node 447/447; focused Python 182/182. Full CI pending; **RC 48.0% unchanged**. See `docs/RC_CHROMIUM_ACCESSIBLE_DISCLOSURE_HOTFIX.en.md`.

### 2026-10-27 — Chromium real-PostgreSQL editor Save overflow hotfix (post-commit)

Run `40513571247` (commit `45145d73c23b3466c2944e385decd336df129765`): Chromium mock editor, real participant PostgreSQL/browser and contextual CSS/tool preflights **PASS**; real PostgreSQL editor browser **FAIL** at first Save after accessibility controls were expanded: `Porta in primo piano Third` intercepted `Salva layout` in the overflowed flex stage. Production CSS now gives the canvas slot, bottom actions and secondary workflow natural nonshrinking flex heights; the existing stage scrolls instead of overlapping its own Save controls. New mandatory real Chromium preflight reproduces the original pointer blockage and checks desktop/mobile Save plus subsequent accessible layer controls; previous CSS fails, updated CSS passes locally. See `docs/RC_CHROMIUM_EDITOR_SAVE_OVERFLOW_HOTFIX.en.md`. Real full GitHub CI rerun is **pending**; RC remains **48.0%**; no assistant commit/push/tag/release.


### 2026-10-27 — Mock-aligned editor and autosave (uncommitted)
New responsive three-column shell with local Quorivio branding, distinct widget icons, right-click/touch context menus, per-thumbnail JSON import/export, and server-verified revision-CAS debounced autosave. Replaced obsolete Chromium preflights referring to removed Save controls. 447 Node PASS, 832 Python PASS before one additional targeted regression, isolated Chromium preflights PASS. **Production web build and full PostgreSQL browser E2E still pending in CI.** RC 53.0% unchanged; details `docs/RC_EDITOR_MOCK_AUTOSAVE_20261027.en.md`. No assistant commit/push/tag/release.


## RC batch 2026-10-27 — resilient autosave & visual parity

Formal weighted score **53.0%** (unchanged until new CI + independent acceptance). Baseline `67a7be939a5930e2f9a49ce3932a4b7f29a682ac`; changed recovery after ambiguous PATCH responses, bounded retries, common CSS geometry, and mandatory frontend Node test step. Local Python 842/842, backend Node 447/447, frontend Node 12/12 PASS. New Full GitHub CI pending. Detailed report: `docs/RC_AUTOSAVE_RECOVERY_VISUAL_PARITY_20261027.en.md`. No automatic commit/push/release.


## RC batch 2026-10-28 — linked presenter results, dual interactive rehearsal and formatting toolbar

**Version:** 0.1.0-dev (unchanged). **Last verified complete GitHub CI:** run 40595463258 on e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9 (earlier baseline, not this batch). **This batch:** local checks only; new GitHub Full CI pending. Overall conservative RC readiness remains **53.0%**; A1–A4 remain partial.

Delivered:
- Each Results widget is now an on-canvas presenter-only chart, independently bound via `targetWidgetId` to an eligible statistical widget already on the same page (question, timed quiz, rating or reactions). Source selection is available in the editor property drawer, new results default to the first eligible source, invalid/deleted sources are unlinked, and API validation rejects self-reference, invalid or non-statistical targets and foreign-page references. Older unlinked widgets remain loadable and show a configuration prompt.
- Live presenter results poll source-specific private endpoints (answer revisions, timed leaderboard, rating aggregates and page reactions) without publishing statistics in the participant widget tree. Topic-question visual statistics are still deferred until a dedicated backed aggregation is implemented; no fabricated live counts are claimed.
- Dashboard and editor expose presenter, participant and side-by-side rehearsal. They use one 16:9 draft page geometry per pane, synchronized local responses/reactions, sample statistics seeded afresh per rehearsal, and native full screen; no rehearsal write APIs are called. Participant rehearsal does not render presenter-only results.
- Participant reaction controls already submitted in real sessions; rehearsal controls now work locally and update simulated presenter results; the redundant page-level reaction bar is suppressed when a reactions widget is present.
- Copying a Results widget with its source rewires the duplicate to the duplicate source; copying only Results keeps its existing source. Editor quick palette retains font family, font size, color, and inline range styles, with improved focus handling and rounded rectangle container.

Evidence: local backend TypeScript build PASS; frontend `tsc --noEmit` and Vite build PASS; **455/455 API Node tests, 44/44 frontend Node tests, 58/58 focused Python tests PASS**; existing geometry Chromium offline PASS at 1440px and 390px, new dual-preview CSS and actual reaction pointer Chromium offline PASS at the same widths. **Local authenticated browser test blocked** by `net::ERR_BLOCKED_BY_ADMINISTRATOR` on localhost. Global Python suite TIMED OUT; it is not marked as passed. PostgreSQL 18, multi-user real browser and GitHub CI for this specific batch remain UNVERIFIED. The opt-in workflow now invokes `tools/ci_preview_layout_offline.py` before full editor Chromium acceptance.

Outstanding: end-to-end browser and PostgreSQL user/presenter synchronization, real visual compare of all widgets, independent accessibility on physical devices/assistive tech and Firefox/WebKit, true WYSIWYG during typing, multiple separately editable questions per widget, topic-question linked live statistics. No auto commit/push/tag/release or Docker publication.

Detailed notes: `docs/RC_LINKED_RESULTS_DUAL_PREVIEW_20261028.en.md` and `.it.md`.


## RC development batch — 28 Oct 2026: live WYSIWYG and independent questions

**Baseline:** previous cumulative linked-results/dual-preview package. **Version:** `0.1.0-dev` unchanged. **Formal global RC score:** 53.0% (unchanged). The 18-gate weighted matrix retains 1 accepted and 17 partial gates. This is a conservative release-readiness score, not a metric of lines coded. Do not promote A1–A4 without the new full GitHub/real PostgreSQL/browser and independent device/visual/accessibility acceptance.

**Implemented in code:**
- Actual inline rich-text `contentEditable` on the canvas: double-click to edit, immediate visible styled spans, character-range formatting from the contextual palette, per-caret insertion formatting, selection restoration across React re-renders, bounded plain-text paste without arbitrary HTML, and rendering parity with presenter and audience. Whole-widget style remains available when no text range is being edited.
- Up to five additional separately editable/answerable questions in each `question` or `timed-quiz` widget, as well as its legacy primary question. Each subquestion has a stable ID, independent title, description, answer mode, choices, correct choices (quiz), requiredness and rich-text ranges. Inspector and canvas context support add/remove/edit; preview, projection and audience show all parts.
- PostgreSQL migration adds `question_id` to `widget_answers` with `''` default for historical answers and a unique `(activity_id, participant_id, widget_id, question_id, revision)` constraint; duplicate submissions remain idempotent per independent question and answer revision. Backend enforces the selected subquestion's answer mode, options, scoring, deadlines and file-attachment ownership. Question definition edits bump the parent widget revision to preserve historical interpretation.
- Results widgets can choose a specific subquestion, with per-question statistics and demo previews. The presenter answer summary and timed leaderboard are also question-scoped. Participant-facing activity serialization strips answer keys from nested timed quiz questions.
- Full CI opt-in adds actual-production-component offline Chromium desktop/mobile rich editing and a disposable PostgreSQL 18 multi-question API lifecycle test. Security checks remain enabled; no deployment or publication has been performed.

**Local evidence:** `npm run build` PASS (backend TypeScript, frontend TypeScript and Vite), **461/461 Node API** and **46/46 Node frontend** PASS; **33/33 focused Python** PASS (component, projection, database clock, timing, canvas and new RC contracts); actual Chromium headless component PASS at 1440px and 390px, including selected-run bold and italic insertion visible in projection. The full Python suite did not finish within the local execution limit; do not treat it as PASS. Authenticated browser requests to localhost are blocked by the local browser environment. PostgreSQL service/container tools are unavailable locally, so the **new database E2E has NOT passed locally and GitHub Full CI has not run for this batch**.

**Open:** GitHub opt-in Full CI browser+PostgreSQL, real presenter/participant interaction and page fidelity, Firefox/WebKit, physical devices and assistive technology, historical revision migration on a populated staging database, independent accessibility and AGID/GDPR acceptance. This batch does not establish release-candidate readiness. No assistant commit/push/tag/release or Docker publication.


## RC cycle — 28 Oct 2026: live participant slide parity and modal resilience

**Baseline:** 740-file cumulative ZIP (singleton/mobile Chromium hotfix). **Version:** `0.1.0-dev`, EUPL-1.2 unchanged. **Observed GitHub main:** `8899c24155473ab8ff88cfa1ba767aa949be1ded`; last user-confirmed commit: `1a0bea5918098af52fdf9958b8e8e664d09c11d5`. Last GitHub full run `40689633215`: FAILED at Chromium editor UI acceptance before PostgreSQL steps; this ZIP's singleton hotfix is still unverified on GitHub.

**Implemented:** real participant 16:9 slide and persisted x/y/width/height/rotation parity; authorized slide background and picture crop; inline text marks in the live text/post-it widgets; a selectable linear reading mode defaulting on phone-size screens, with slide horizontal scroll when fidelity mode is manually selected. Rehearsal modal now isolates dynamically inserted sibling portals from assistive technology and restores their previous `inert`/`aria-hidden` state, with improved Tab navigation. Added Chromium regression runners and wired them before real editor acceptance in opt-in CI.

**Local verification:** `npm run build` PASS (API TypeScript, frontend TypeScript, Vite). `node --test`: 474/474 API PASS, 58/58 frontend PASS. Full Python suite: 965/965 PASS; RC-focused Python suite 383/383 PASS. Chromium: built React dashboard/editor singleton PASS at 1440 and 390px; actual rehearsal TS focus/dynamic portals PASS both; public participant CSS fixture 16:9/saved rotation/reading-mode 44px target PASS both. The failed full-Python first attempt was rerun successfully; results are not inferred from previous cycles.

**RC:** 32 weighted gates (15 accepted, 17 partial), score **67.0% → 67.0% (+0.0 percentage points)**. Local evidence did NOT promote a gate. Strict release candidate remains blocked.

**Still required:** a fresh maintainer-triggered full GitHub run `browser_test=true`, `publish_image=false` after commit; authenticated React participant and editor against PostgreSQL 18, independent side-by-side visual and screenshot comparisons of real sessions, Firefox/WebKit, physical Android/iOS touch, screen readers and AGID/WCAG independent sign-off; Kubernetes/Helm multi-replica/failover operational tests. No commit, push, tag or Docker publication was performed.

**Evidence/report:** `docs/validation/RC_PUBLIC_STAGE_REHEARSAL_PORTALS_LOCAL_20261028.json`; the RC gate matrix documents pending work without changing accepted gate statuses.


## 2026-10-28 — Extended GitHub CI 40709447219 and SHA-256 secret-scanner regression

**Verified upstream:** main commit `ac4b4e23c90afe44b3fa8d2deb0177222af8f16c`, GitHub Actions run `40709447219`, job `122891045579` (failed). The failed step labelled “Kubernetes wizard and worker integration tests” actually failed while executing `PYTHONPATH=tools python3 -m unittest discover -s tools/tests -v`: **965 tests, five `KeyError`** exceptions. Four tests read `pending_local_batch.new_feature_promoted`; one reads `pending_local_batch.new_ci_required`. The preceding TypeScript build and PostgreSQL integration completed far enough to reach the Python gate. The step label does NOT imply a proven Kubernetes provisioning defect.

**Fix:** restore both backward-compatible JSON keys with strict semantics (`new_feature_promoted=false`, `new_ci_required=true`) and retain all 32 weighted RC gates, with no new acceptance. Add regression tests for those keys, actual evidence score and fail-closed handling. This is a documentation/CI contract fix, not new evidence for any RC gate.

**GitGuardian:** all five reported incidents were shown under `docs/validation/RC_PUBLIC_STAGE_FILE_INVENTORY_20261028.json`. One incident's displayed `Password` prefix was confirmed as the stored SHA-256 checksum of `docs/validation/RC_PASSWORD_RECOVERY_AUTH_GATE_66_20261028.json`, not a password. The other four specific values were not individually shown. Convert all 746 historical file hashes and the baseline archive checksum losslessly into eight ordered groups of eight lower-case hex characters. Add a strict checksum validator with explicit source-baseline vs post-stage checks and CI regression tests; preserve GitLeaks action and existing security policy. Previously raised incidents may remain visible because the Git history remains unchanged; do not automatically dismiss unverified secrets.

**Verification:** real source ZIP (740 files) and original public-stage ZIP (746 recorded files) independently rechecked against the grouped checksums. TypeScript backend/frontend/Vite build PASS, Node backend 474/474 PASS, Node frontend 58/58 PASS, targeted RC Python 24/24 PASS. Fresh full Python suite **971/971 PASS**; prior interrupted local attempt is not counted. No fresh GitHub full CI or external security/browser acceptance occurred after this code correction.

**RC readiness:** 32 gates, 15 accepted, 17 partial, **67.0% → 67.0% (+0.0 pp)**. Strict RC release remains blocked. Report: `docs/validation/RC_CI_40709447219_AND_GITGUARDIAN_HOTFIX_20261028.json`. User must commit and rerun GitHub Actions with `browser_test=true`, `publish_image=false` when ready. Do not publish Docker or change the version `0.1.0-dev`.


## 2026-10-29 — CI hotfix after commit ee8f77b (standard and extended)

**Verified upstream:** commit `ee8f77b640b0d8bafcf3f2f291488557cddcd011` is the latest maintainer-confirmed baseline. Standard run `40796695726`, job `123194777341`, failed in the step named Kubernetes wizard and worker integration tests, *actually* due to one Python check for `docs/validation/RC_WIDGET_STYLE_LOCAL_BUILD_TESTS_20261027.log`, which Git ignored (`*.log`) despite its presence in the earlier ZIP and checksum manifest. Extended run `40797106013`, job `123196122032`, failed in Chromium editor UI acceptance on the 390px fragment-link recovery test: an asynchronous cookie dialog remained open while the test asserted a hidden password-mismatch status.

**Fixes:** `.gitignore` now explicitly permits the immutable validation log to be staged and committed; the cycle-12 inventory is preserved as historical evidence, and a cycle-13 manifest verifies the current tree/ZIP (and Git index when present). The real-React recovery browser test explicitly waits for the cookie modal to appear, dismisses it, and checks its removal before interacting with the reset form; no security guard, credential test, or production cookie consent was bypassed. Six new/incremental CI contracts cover packaging, history preservation, and browser synchronization.

**RC:** remains **74.0%**, 40 gates, 23 accepted and 17 partial. No promotion from local-only evidence. Run both standard and extended CI after the next maintainer commit; include the previously omitted `.log` in `git add -A`. Firefox/WebKit, physical-device/assistive-tech acceptance, and strict RC gate remain pending.

**Final local evidence:** TypeScript/Vite build PASS; Node backend 474/474, frontend 65/65 PASS; Python entire suite 1005/1005 PASS; real React Chromium recovery 12/12 (three full passes, both viewports and URL styles); current Git index and grouped SHA-256 inventory parity PASS. Next GitHub full CI remains unverified.


## 2026-10-31 — RC89 editor functional review (0.1.0-dev)

Baseline validated on one SHA `4d0901d8805f99f696e85414038ff543d694272a`: standard workflow 41243609282 and extended workflow 41244919887 both successful. This is the latest maintainer-confirmed Git baseline; subsequent work remains uncommitted until maintainer action.

User review scope: a persistently visible horizontal widget palette with labels, pointer resize/rotation affordances, top-right delete, free-answer fields in editor and presenter/participant rehearsals, independently styled answer background, single heading for result/reaction/participant-count widgets, background-picker/upload feedback, visible submit labels, preview-mode controls, Title/Footer scheme panel, and disambiguation of the retained live operations dashboard section. Implemented front-end and API style validation as RC89 changes, with semantic/regression preflight. The live operations panel remains available as it includes nonduplicated statistics and page operations; it is labelled advanced rather than silently removed.

Verification scope: local TSX parsing, Node tests, Python contract tests and integrity catalog. Real browser drag/rotate, background upload using authenticated server, and screenshot parity require manual/CI smoke acceptance on the new commit; do not mark verified before evidence. Overall weighted RC score remains **84.75% (42 accepted, 17 partial)**; prior full CI green applies only to RC88 baseline, not RC89 changes. No commit/push/tag or publication by assistant.

## 2026-10-31 — RC90 session sidebar, global slide schemes and editor cleanup (uncommitted)

**Upstream:** maintainer-confirmed standard and extended CI green on `4d0901d8805f99f696e85414038ff543d694272a`. RC89 is not yet committed; RC90 is cumulative from RC89. Version `0.1.0-dev`, EUPL-1.2 unchanged.

**Session sidebar:** in an open session, a dedicated action panel offers leave view (without ending the live session), terminate session (confirmation), duplicate as a clean draft (existing guarded endpoint), rename (inline form, authorized metadata PATCH, 1–160 chars), delete (owner-only, confirmation), and open the dedicated master editor. Permission is taken from authenticated `GET /sessions/:id`, not the live/public snapshot. The dashboard section previously named “Anteprima presentatore” is now “Schermo presentatore”.

**Presentation master:** session-level Title/Footer templates use the same interactive `WidgetCanvas` drag/resize/rotate UI and are saved through the validated session theme. Presenter screen, participant screen, rehearsal and PowerPoint export inherit missing Title/Footer widgets automatically; local page widgets override the corresponding master kind. Explicit “Applica schema…” adopts the template on a page while preserving unrelated widgets. Dynamic page number is 10 CSS px from the canvas bottom/right; default footer moved inside the canvas to avoid clipping. The export worker uses the same 10 px-equivalent inset.

**Legacy cleanup:** removed the duplicated dashboard page/quiz/poll management and historic activity edit forms, leaving live rating/reaction reporting; the editor remains the supported widget-first authoring route. Removed exposed legacy JSON import/export buttons, retaining reading/migration capability and server data paths to avoid destructive changes. **Pending:** database migration audit before removing any persisted legacy columns or historical import compatibility; full browser/PowerPoint/Kubernetes CI after commit; explicit manual validation of canvas manipulation and schema inheritance.

**Readiness:** keep the externally certified score at **84.75%** (42 accepted and 17 partial gates). The new functionality is awaiting a fresh standard/extended GitHub acceptance run; do not claim it has passed on RC90.

**Final local regression evidence:** Node API 565/565, Node frontend 134/134; 15 focused Python contract/PPTX tests passed. Full Python and complete conversion/infrastructure runs not certified locally due to execution timeout. Browser semantics and visual slide-master UX must be accepted in maintainer-triggered GitHub CI after the next commit.


## 2026-11-01 — RC99: full-Python CI compatibility and native PowerPoint outline round-trip

**Upstream confirmed by maintainer:** RC95 was committed. RC96–RC99 form a cumulative uncommitted set after that commit; do not push, tag, release, or commit automatically. Version `0.1.0-dev` and EUPL-1.2 are unchanged.

**Diagnosis:** GitHub standard run supplied as `logs_111821227952.zip` passes RC98 TypeScript compilation, Node units, PostgreSQL integration, and reaches the final `Kubernetes wizard and worker integration tests` phase. Its 1,527 Python tests return 7 contract failures and 1 native PowerPoint error. The historic source tests asserted literal JSX snippets removed by later valid features (e.g. joinCode inserted among WidgetCanvas props, guarded sidebar navigation, dedicated PresenterLiveScreen useLive, enabling footer rich-text editing, selected text style helper). Every one was updated to test the current semantic contract, without skipping tests or reverting new functionality. Full JSON/media callbacks, live subscriptions, dirty-schema confirmation and selected-text behavior remain asserted.

**Actual export defect:** a PPTX shape can encode an explicit RGB stroke without positive line width (theme-inherited width). On import, `strokeColor` was retained but `strokeWidth` was not, so the new borderless-by-default export silently removed the outline. Native PPTX import now promotes the inherited theme stroke to 1 pt, without changing Quorivio's default border 0 or borderless native export. Added explicit visible-outline and borderless-outline round-trip tests.

**Local evidence:** all 55 focused Python tests pass, including eight previously failing CI tests and the new borderless regression. Full local Python suite exceeded execution limit; full npm build could not run reproducibly due to incomplete offline npm dependency tree; both remain unverified on this revision. Build successfully completed in the supplied RC98 GitHub CI logs before failing downstream. Current RC99 requires GitHub standard and extended acceptance. Certified RC score unchanged **84.75% (42 accepted, 17 partial)**.

## 2026-11-04 — RC173 real audience slide and rating parity

Cumulative from RC172, version `0.1.0-dev` and EUPL-1.2 unchanged. Removed duplicate slide background on the public wrapper; split 16:9 / smartphone / accessible reading into independent modes. White linear accessible reading removes decorative graphics; mobile 16:9 keeps desktop geometry and does not inherit 44px form minimums. Rating editor title has one visual owner; private results and a closely matched unlabelled result background fill are omitted on the public stage, including the legacy no-widget statistics fallback.

**Checks:** frontend Node 302/302 PASS. TypeScript/Vite build could not run without offline `vite/client` dependencies. Authenticated browser/manual phone/assistive-tech/CI remains pending. Readiness **85.25% unchanged**, 43 accepted, 17 partial; no commit, push, tag or publish. Documentation: `docs/RC_CYCLE173_PUBLIC_SLIDE_FIDELITY.it.md` and `.en.md`.
