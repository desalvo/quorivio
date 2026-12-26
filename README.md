**[Quorivio 0.1.0](docs/SOFTWARE_010_IT_EN.md)** · Software and production are assessed separately. Check the report for the exact commit.

**[Quorivio 0.1.0-rc.2](docs/RC2_REVIEW_IT_EN.md)** · Accessible controls and tagged manuals. The owner approved all 17 reviews. External evidence for stable remains separate. [Stable checks and crash recovery](docs/STABLE_LAB_IT_EN.md).

> **RC333 — Redesigned promotional brochure (13 November 2026):** [Italian PDF, six A4 portrait pages](docs/brochures/quorivio-brochure-it.pdf) · [English PDF, six A4 portrait pages](docs/brochures/quorivio-brochure-en.pdf). Both replicate the six-panel visual concept and are also available from the web application. [Editorial handoff](docs/RC333_BROCHURE_MOCK_A4.en.md).

**RC315 operator evidence:** Initialize a commit-bound technical test record with `python3 tools/rc_operator_acceptance.py --init-evidence /tmp/quorivio-rc-evidence/record.json --commit <40-character-commit-SHA>`, then validate with `--verify-evidence` using the same SHA. Artifacts must have safe relative paths and SHA256 checksums. Technical tests do not replace independent GDPR, AGID, security or accessibility approval.

**RC313 Gauge:** Statistical widgets and result widgets now offer a Grafana-style semicircular Gauge from *Formato widget*: per-bound automatic/manual min and max, default rating range 0–9, optional min/max gradient, value label, default black needle-free arc, and min/max/weighted-mean aggregation. The gauge is a shared SVG across editor, rehearsal and live presenter, using source-scoped anonymous aggregate counts. See docs/DEVELOPMENT_STATUS.md.

**RC293 documentation:** six space-efficient visual manuals (IT/EN), genuine archived editor icon atlas and two illustrated A4 product brochures. See [English release note](docs/RC_CYCLE293_VISUAL_MANUALS_BROCHURES.en.md) and [PDF brochures](docs/brochures/). The application runtime is unchanged.

**RC292:** Fixed broad integration test PDF gallery mix-up, archived 25 authentic RC291 images and regenerated the bilingual manuals. [RC292 notes](docs/RC_CYCLE292_PDF_GALLERY_PAIRING.en.md).

**RC291:** Scoped both distinct Smartphone controls in the real presenter/participant rehearsal and added side-by-side mobile screenshot evidence. [RC291 notes](docs/RC_CYCLE291_REHEARSAL_SMARTPHONE_CI.en.md).

**RC290:** Corrected genuine Chromium screenshot acceptance so it resizes Format widget before asserting size persistence across tabs. [RC290 notes](docs/RC_CYCLE290_FORMAT_WINDOW_CAPTURE_CI.en.md).

**RC289:** Fixed the full-CI PDF gate provisioning order (PyMuPDF before early manual contracts); [RC289 notes](docs/RC_CYCLE289_PDF_INSPECTOR_CI.en.md).

**RC288:** Historical RC221 CI gate reconciled with the R-button truth overlay; see [RC288 notes](docs/RC_CYCLE288_GRADING_R_CI.en.md).

**RC287 update:** Enlarged result-verdict frames and removed the overlapping editor strip; preserved Widget Formatting size across tabs; author-selected bar-gradient endpoints and refreshed midnight-blue/teal menus.  Six manuals include the new workflow.

> **RC277 — Rewritten manuals:** six expanded IT/EN guides covering full workflows, 21 widgets, backups/LDAP/audit, charts and clearly identified illustrative visuals. [Details](docs/RC_CYCLE277_EXPANDED_MANUALS.en.md).

> **RC269 — Authentication and session management:** automatic expired-login redirect, safe 12-hour cleanup, ownership transfer, opt-in LDAP/LDAPS and sidebar/phone-answer fixes. [RC269 notes](docs/RC_CYCLE269_LDAP_OWNERSHIP_HOUSEKEEPING.en.md).

> **RC267 — Node CI hotfix:** fixes shell exit 126 in the RC266 early preflight and verifies its actual test runner invocation. All RC266 docking/resize and RC265 full-bleed import features preserved. [`RC267 notes`](docs/RC_CYCLE267_CI_NODE_RUNNER_CONTINUATION.en.md).

> **RC266 — Participant CI hotfix:** align legacy RC173/RC227 background assertion with RC265 full-bleed stage; no runtime changes. [`RC266 notes`](docs/RC_CYCLE266_PARTICIPANT_BACKGROUND_CI_FIX.en.md). **Editor update:** floating panels now dock to viewport edges and support pointer/keyboard resizing. Docking also respects 70–120% global UI zoom.

> **RC265 — PDF/PPTX full canvas:** import as pictures with `cover` default, `contain` or forced `fill`; hide inherited title/footer/page number by default; real page thumbnails. [`RC265 notes`](docs/RC_CYCLE265_PDF_FULL_BLEED_IMPORT.en.md).

> **RC264 — Pillow CI fix:** synthetic PDF staging regressions no longer require Pillow or Poppler before npm; production full PNG validation remains mandatory. See [`docs/RC_CYCLE264_PILLOW_CI_FIX.en.md`](docs/RC_CYCLE264_PILLOW_CI_FIX.en.md).

> **RC263 — CI and PostgreSQL wizard reconciliation:** Mock PDF regressions now work without host Poppler; the standalone wizard allows only exact Kubernetes API defaults on the DB probe and still fails on real security or volume drift. Recover completed rollout with `--sync-disk-monitor` without another DB restart. See [`docs/RC_CYCLE263_CI_KUBERNETES_DEFAULTS.en.md`](docs/RC_CYCLE263_CI_KUBERNETES_DEFAULTS.en.md).

> **RC262 — Storage capacity monitoring:** Server configuration shows actual disk utilization for assets, conversion scratch, and the PostgreSQL data PVC. At 90% it emails approved platform administrators through configured SMTP, re-arming after recovery below 85%. The standalone Kubernetes wizard supports a reviewed PostgreSQL probe rollout with explicit restart authorization. See [`docs/RC_CYCLE262_DISK_CAPACITY_MONITORING.en.md`](docs/RC_CYCLE262_DISK_CAPACITY_MONITORING.en.md).

> **RC261 — Kubernetes converter:** fixed PDF/PPTX atomic publication across separate `/tmp` and `/conversions` mounts (`EXDEV`), fail-closed `zlib1g` security upgrade and safe image-only Kustomize reconciliation. Publish the new converter image manually after green full CI. See [`docs/RC_CYCLE261_CONVERTER_CROSS_MOUNT_AND_ZLIB_CI.en.md`](docs/RC_CYCLE261_CONVERTER_CROSS_MOUNT_AND_ZLIB_CI.en.md).

> **RC260 — Kubernetes:** the standalone wizard keeps original `generated` Kustomize manifests aligned with converter rollout; for an existing converter use `--sync-generated --generated-dir ./generated`. See [`docs/RC_CYCLE260_KUBERNETES_GENERATED_RECONCILIATION.en.md`](docs/RC_CYCLE260_KUBERNETES_GENERATED_RECONCILIATION.en.md).

> **RC259 — Self-updating standalone Kubernetes wizard.** `python3 k8s_wizard.py --version` reports the installed version. Every operational command checks official GitHub `desalvo/quorivio`, atomically updates the single file and re-executes with original arguments. Explicit `--no-self-update` permits air-gapped operation; no repository checkout is required. [RC259 release notes](docs/RC_CYCLE259_WIZARD_GITHUB_AUTOUPDATE_AND_PPTX_CI.en.md).

# Quorivio 0.1.0-rc.2

> **RC220:** RC219 is the last full-green CI baseline (run `42197607753`). RC220 adds the **Server configuration → Isolated PDF/PowerPoint converter** administrator panel and separate linked-results source title/answers. See `docs/RC_CYCLE220_PDF_WORKER_AND_LINKED_RESULTS.en.md`. Full RC220 CI remains pending.

> **RC readiness (2 November 2026):** RC135 passed the complete GitHub CI campaign (run 41437489546). The formal RC is **not approved**: 43/60 gates accepted, 17 partial; certified 85.25%. Follow [`docs/RC136_EXTERNAL_ACCEPTANCE_EN.md`](docs/RC136_EXTERNAL_ACCEPTANCE_EN.md) for the private, independently reviewed evidence packet. Do not commit operator evidence or infer legal/physical-device certification from CI.

## Historical development checkpoints

**RC checkpoint (2026-10-26):** Committed green baseline GitHub Actions 40335963980. From this uncommitted batch Docker Hub publishing requires explicit manual `workflow_dispatch` `publish_image=true`; push and tag workflows will no longer publish `latest`. Email MFA disposable TLS SMTP/PostgreSQL acceptance was added, pending fresh CI. Evidence-based RC readiness **48.0%** (D6 partial, not GDPR/AGID sign-off). See [batch evidence](docs/RC_MANUAL_PUBLICATION_MFA_BATCH.en.md) and [Docker Hub manual release](docs/GITHUB_DOCKERHUB.en.md).

**Latest profile cycle (2026-10-26, uncommitted):** Anonymous audience presenter-photo widgets now use session-scoped public photo URLs; nickname and display name save atomically with one button and automatic profile loading. Previous full CI run `40304413948` is committed and quality/container gates passed. Local 317 Node + 660 Python tests and API/web builds PASS; new end-to-end PostgreSQL/browser acceptance pending. See `docs/DEVELOPMENT_STATUS.md`.

**Chromium PostgreSQL title-edit CI hotfix (2026-10-26):** The opt-in real-editor browser acceptance now edits read-only canvas titles using the accessible widget context menu (`Menu contestuale text` → `Modifica titolo`) instead of double-clicking a pointer-disabled input. An isolated Chromium hit-target smoke runs before the database browser test; full CI confirmation remains pending. See `docs/DEVELOPMENT_STATUS.md`.

**CI full Chromium hotfix (2026-10-25):** functional cookie notice now uses a React portal to the document body to prevent dashboard overlays intercepting the acknowledgement click. Standard CI run 40213703957 passed; full browser CI awaits rerun.

**CI Chromium regression hotfix (2026-10-25):** Browser editor acceptance now acknowledges the accessible functional-cookie dialog in desktop/mobile and real PostgreSQL contexts before clicking editor controls. No forced clicks or cookie injection; see `docs/DEVELOPMENT_STATUS.md`.


### Latest development cycle — Concurrent authoring

After green CI 40192172978 (quality, container build and publication), this batch introduces PostgreSQL protection against concurrent page saves, explicit conflict recovery without silent draft loss, corrected background dirty tracking, and new real PostgreSQL/Chromium acceptance. This new batch is **not yet CI-verified**; see `docs/RC_EDITOR_NINTH_30_CYCLES.en.md`.

**Development checkpoint (2026-10-25):** Eight uncommitted conversion batches, 240 cumulative acceptance/intervention cases since Audience 20 Cycles CI-green commit; new editable PowerPoint shape fill/outline fidelity. Local: 583 Python + 232 Node PASS, API/web build PASS. GitHub CI not yet rerun; RC 45.5%. See `docs/RC_CONVERSION_EIGHTH_30_CYCLES.en.md`.

> **Latest development cycle (2026-10-22):** Transactional session page ordering and definition-only page duplication are implemented in source. See `docs/PAGE_SEQUENCE.en.md` / `docs/PAGE_SEQUENCE.it.md`. Local unit tests passed; browser/PostgreSQL integration and production validation remain pending. Functional estimate **80%**, readiness **35%**.

# Quorivio — 0.1.0-rc.2

**Author:** Alessandro De Salvo <braket71@gmail.com>  
**Source:** https://github.com/desalvo/quorivio  
**License:** EUPL-1.2 (see LICENSE; official full-text inclusion pending)  
**Docker:** `desalvo/quorivio`

[Italian README](README.it.md) · [CI / Docker Hub setup](docs/GITHUB_DOCKERHUB.en.md) · [User manual](docs/manuals/user-guide.en.pdf) · [Administrator manual](docs/manuals/admin-guide.en.pdf) · [Kubernetes wizard](docs/KUBERNETES.en.md)

## Project overview · 0.1.0-dev

Self-hosted interactive polls and quizzes, built with React/TypeScript, Express, PostgreSQL and WebSockets. **Early development prototype, not production-ready.** Source code license has **not** yet been decided; no license grant is implied.

## First run (Docker Compose)

1. `cp .env.compose.example .env`
2. Replace **every** placeholder with long random values. `AUTH_SECRET` must be at least 32 characters; `ADMIN_PASSWORD` at least 12.
3. `docker compose up --build -d`
4. Open `http://localhost:8080` and log in with `ADMIN_EMAIL` and `ADMIN_PASSWORD`.
5. Create a session, add a poll or quiz, click **Avvia**, download QR as PNG/SVG, and open the URL with a different browser or mobile device. Present the independent PowerPoint/PDF however you like; the QR points to Quorivio.
6. Open **Schermo pubblico** in an authenticated presenter's second browser tab.

**Note:** `PUBLIC_BASE_URL=http://localhost:8080` QR codes work only on the host itself. Set the URL to the real HTTPS hostname when participants use their own phones. A TLS reverse proxy is required for external deployment. The Compose ports deliberately bind to loopback only; expose through your reverse proxy. Do not expose the app directly to the Internet as-is.

Podman (Compose provider required): `podman compose up --build -d`. Podman rootless, the Kubernetes chart and all deployment variants are **not yet validated**.

## Local development

Node 22+, PostgreSQL 17+: `npm install`, set `DATABASE_URL`, `AUTH_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `PUBLIC_BASE_URL=http://localhost:5173` and run `npm run dev:api` and `npm run dev:web` in separate terminals. If using Vite port 5173, set the API's base URL accordingly to allow browser Origin validation. Local DB schema is initialized automatically on API startup.

Run `npm test` for pure-domain tests and `npm run build` to compile. Environment-sensitive tests require working database and application containers; these are outstanding.

## Current capabilities

- Password login for one bootstrap administrator; HTTP-only SameSite cookies; data scoped by session owner for presenter routes.
- Session creation, permanent join URL for configured expiry (currently one day), join code, downloadable PNG/SVG QR.
- Polls and quizzes with single-answer options; quizzes have optional 30-second server clock; one answer per participant per activity, persisted in PostgreSQL.
- Presenter's live results, separate full-screen results, CSV export, WebSocket re-synchronization.
- Anonymous participant identity stored in a secure cookie; participants never receive correct quiz choices from live event snapshots.
- UI includes Italian/English language toggle for some labels; full locale coverage remains open.

## Security and known limitations

This is a working-code **candidate**; container startup and end-to-end behavior have not yet been independently verified. It is not an AgID-conformity statement. The in-memory IP throttling is unsuitable for multi-replica deployments and login guessing protection needs stronger controls; administrative IAM/RBAC and federation are not yet implemented. QR/session links are shareable by design. Organizer roles and organizations exist only as an initial schema; true multi-tenant onboarding is pending. Persistent participants' browser identities can be erased by clearing cookies. Polls accept only single choices. Timer and scoring logic are basic (correct/incorrect only); leaderboard not yet available. Current WebSocket snapshots are pushed by a single Node instance; horizontal scaling requires PostgreSQL LISTEN/NOTIFY or Redis/pubsub. CSV is per session, not anonymous guarantees against server admin access. Session expiration is fixed to one day, configurable duration and revocation are pending. No full presenter/public screen anonymous sharing yet. At this stage production deployment, governance, and external SSO should not be assumed.

**Database recovery:** in an isolated maintenance environment use `pg_dump -Fc -U quorivio quorivio > quorivio.dump`; restore with `pg_restore` in a fresh database; test restore routinely. Formal automated backup/restore tests pending.

See `docs/DEVELOPMENT_STATUS.md`, `docs/SECURITY.md`, and `docs/ARCHITECTURE.md`.

## Kubernetes (experimental, not verified)

Use the draft chart at `helm/quorivio`. Provision a PostgreSQL database and a Kubernetes secret named `quorivio-secret` with keys `DATABASE_URL`, `AUTH_SECRET`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD`. Build/push an image under a registry you control and set `--set image.repository=...`; set HTTPS `publicBaseUrl` and configure ingress and TLS. Run `helm template quorivio ./helm/quorivio` to inspect manifests prior to install. The chart is **not tested**; replicas must remain **1** until cross-replica events and shared rate limiting are implemented.

### Kubernetes and GDPR (work in progress)

The standalone wizard now supports NGINX and two HAProxy legacy annotations, internal PostgreSQL 18 or external TLS PostgreSQL. See [Kubernetes](docs/KUBERNETES.en.md) and [GDPR register](docs/GDPR.en.md). These changes are not cluster-tested or certified GDPR compliant.

### Data lifecycle APIs (development)

Authenticated session owners can revoke a session (`POST /api/sessions/:id/revoke`), erase it and its dependent rows (`DELETE /api/sessions/:id`), or set retention (`PATCH /api/sessions/:id/retention`, JSON `{ "retention_days": 90 }`). A periodic cleanup deletes closed/expired sessions after the retention window. These features require PostgreSQL integration and privacy review before production use; see `docs/GDPR.en.md`.


## Development progress

Feature completion **34%** (`███░░░░░░░`), production readiness **36%** (`████░░░░░░`). These are estimates, not certification or deployment approval. See `docs/DEVELOPMENT_STATUS.md`.

Updated participant, presenter and administrator manuals (IT/EN) are available in `docs/manuals/` and from the web UI. Regenerate with `python3 tools/generate_manuals.py`.

### Identity and rich-media development (0.1.0-dev)

This cumulative introduces pending-approval registration, basic admin user CRUD and role approval, mandatory bootstrap password rotation, named anonymous participation with necessary cookies, a configurable external URL, page design references and a participant-results visibility toggle. These are development features, **not production-validated**. SSO, TOTP/email MFA, SMTP/SMTPS, secure file uploads, result page editor and XLSX export are not complete; see `docs/REQUIREMENTS_IDENTITY_MEDIA.en.md`. Demo `000000` admin bootstrap requires explicit `ALLOW_INSECURE_DEV_BOOTSTRAP=true` outside production.

### Collaborative sessions and upload settings
See [documentation](docs/COLLABORATION_BACKUPS_UPLOADS.en.md). Wizard `--set max_upload_mb=100` emits the ingress limit; changing admin setting does not automatically redeploy Kubernetes. File ingestion and complete admin backup/restore are not implemented yet.

Detailed bilingual role manuals are generated using `python3 tools/generate_manuals.py` (requires reportlab and Pillow). Each manual includes an operational walkthrough, troubleshooting and feature-status caveats.


Session raw binary upload development notes: [docs/ASSET_UPLOADS.en.md](docs/ASSET_UPLOADS.en.md).

### Session asset workflows (development)

Presenter-side upload, inventory, authenticated opening and removal plus aggregate JSON session reports are documented in [Asset workflows](docs/ASSET_WORKFLOWS.en.md). Platform admins can configure the upload maximum (default 100 MB), and must regenerate Kubernetes Ingress resources if the limit changes. This is not a complete session export or database backup.

### Offline instance maintenance

For PostgreSQL + private-asset backup/verify/restore use `tools/instance_backup.py`, following `docs/INSTANCE_BACKUP.en.md`. Protect offsite copies using the authenticated AES-256-GCM envelope and key rotation described in `docs/DR_ENCRYPTED_BACKUPS.en.md`; the legacy `tar.gz` is not automatically encrypted. A Kubernetes asset PVC can be configured through `asset_storage_size`, `asset_storage_class`, and `asset_access_mode` in the standalone wizard. This is **not** yet an administrator UI workflow or production-validated disaster recovery process.

Quiz and reactions: [English guide](docs/QUIZ_REACTIONS.en.md).

Widget composer: rating 0–10, reactions, text, divider, timer/QR placeholders; reorder drag & drop. See docs/WIDGETS.en.md.

## Audience tools (development)
The 0.1.0-dev application includes session-scoped word frequency contributions and moderated Q&A with unique audience upvotes. See `docs/AUDIENCE_TOOLS.en.md`. Real database and browser integration tests are pending.

### Rich page widgets (development)
Rating titles are required; ratings support optional participant comments (up to 1,000 characters). Question widgets, per-widget formatting and limited animations are available in the page editor. Full canvas/page-sequence editing and independent per-widget answers are not complete. See `docs/PAGE_WIDGET_EDITOR.en.md`.

### Independent question widgets
Presenters can place multiple independent question widgets on an activity page. Each collects a distinct response (single/multiple choice, text or existing file reference). See `docs/INDEPENDENT_QUESTION_WIDGETS.en.md` for API and validation details. PostgreSQL/browser integration is pending.

Independent question widget revision tracking and per-revision presenter aggregates: see [guide](docs/WIDGET_REVISIONS.en.md).

Participant file-widget upload: see `docs/PARTICIPANT_UPLOADS.en.md`; not yet production-validated.

Streaming uploads: presenter and participant binary uploads use bounded private temporary files; see `docs/STREAMING_UPLOADS.en.md`. Not yet production validated.

### Offline presentation conversion (development preview)

`python3 tools/import_presentation.py slides.pdf ./slides-rendered` converts PDF and PPTX sources into PNG pages and a verified manifest. See [English presentation import guide](docs/PRESENTATION_IMPORT.en.md). This is **not yet integrated** with session UI/API. Render external documents only inside a properly isolated worker in production.


### Integrated slide pages / Pagine slide integrate

Integrated slides: upload a batch of PNG/JPEG/WebP images in the presenter workspace to append slide pages; PDF/PPTX must first be converted offline using tools/import_presentation.py. Direct browser conversion is pending.

### MFA and SMTP (0.1.0-dev)

Local login now supports optional TOTP MFA with confirmation, and environment-configured SMTPS provides an administrator-only configuration check and test message. See `docs/AUTHENTICATION_SERVICES.en.md` for requirements and restrictions. Social and generic OIDC SSO integrations remain open.

### Password recovery (development)
The login screen supports SMTPS-delivered, one-time password reset links. Configure `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` and HTTPS `PUBLIC_BASE_URL`. See `docs/PASSWORD_RECOVERY.en.md`. MFA stays enabled after a reset. This workflow requires production integration and security testing.

MFA includes ten one-time recovery codes shown upon TOTP activation; see `docs/MFA_RECOVERY_CODES.en.md`. Live PostgreSQL/browser testing remains pending.

### Federated authentication (development)

Experimental OpenID Connect login and explicit account linking are available for configured Google, generic OIDC or custom OIDC issuers (see `docs/OIDC_SSO.en.md`). This does not enable GitHub/Facebook OAuth or SAML. Real provider acceptance and multi-replica handling are pending; do not enable federation in production without testing.

### Social OAuth integrations (development)
GitHub and Facebook OAuth2 account linking and sign-in are implemented as opt-in HTTPS flows. They require registered provider clients, are not validated with live providers, and are not multi-replica ready. See `docs/SOCIAL_OAUTH.en.md`.

### Antivirus uploads (new, optional integration)

All participant/presenter uploads and web presentation sources can be scanned via a private ClamAV `INSTREAM` service. Configure `QUORIVIO_AV_REQUIRED=true`, `CLAMAV_HOST`, optionally `CLAMAV_PORT=3310`; the default is not production-safe. The bundled Compose service or Helm pod sidecar is started with Quorivio; validate it with a real container runtime. Details: [Antivirus uploads](docs/ANTIVIRUS_UPLOADS.en.md).


Custom OIDC SSO provider registration: `OIDC_PROVIDERS_JSON` (see `docs/OIDC_PROVIDERS.en.md`).


## Managed antivirus and SSO setup

The application stack automatically starts private ClamAV with fail-closed uploads. Standard Google, GitHub and Facebook endpoint defaults are built in; provide the registered client credentials and redirect URIs. See [Deployment guide](docs/MANAGED_ANTIVIRUS_AND_SSO.en.md).


Isolated presentation converter: see [deployment instructions](docs/ISOLATED_CONVERTER.en.md). Configure `QUORIVIO_WORKER_TOKEN` before enabling stack conversions.

### Development checkpoint — seventh uncommitted conversion batch (2026-10-25)

The current cumulative development package contains **seven uncommitted conversion batches (210 intervention/acceptance items)** after the last maintainer-confirmed green Audience 20 Cycles commit. The latest batch preserves editable native PowerPoint picture crops through import, canvas metadata, browser projection/rehearsal and PPTX export. Full evidence and 30-case inventory: [`docs/RC_CONVERSION_SEVENTH_30_CYCLES.en.md`](docs/RC_CONVERSION_SEVENTH_30_CYCLES.en.md). **GitHub CI has not yet been run on these seven batches**; no RC gate is promoted.


### Chromium native top-layer hotfix (2026-10-25)
Full Chromium CI 40215782964 failed because the dashboard intercepted the cookie acknowledgement click despite the previous body portal. The notice now uses native HTML dialog.showModal() in the browser top layer; the opt-in browser tests assert :modal and perform a real click. Local Node 314/314, Python 630/630, API/web builds PASS; full-app browser rerun required.


## Commit-controlled CI (RC102)

On a push to `main`, the message controls which checks run:

- Ordinary commit: standard quality and container build only.
- `[full-ci]`: all optional release-candidate acceptance checks and final campaign summary; no Docker publication.
- `[publish-docker]`: automatically requests the full campaign; **only after every required gate is successful**, publishes multi-arch `desalvo/quorivio:sha-<12>` and `desalvo/quorivio:latest` via the protected `production` environment. Do not use it unless you explicitly intend to update `latest`.

Manual `workflow_dispatch` with `rc_acceptance_suite=true` never publishes, even if a publish checkbox was previously selected. Manual `publish_image` remains separate. PRs, non-main pushes and incomplete checks cannot trigger publication. Configure `DOCKERHUB_USERNAME` (variable) and `DOCKERHUB_TOKEN` (secret) and any desired required reviewers on the `production` environment.
**RC221:** choose **visual-fidelity image slides** or **partially editable elements** before PDF/PPTX import. Native PDF text and extractable raster images use the isolated worker. Presenter result widgets now offer private true-answer highlighting and per-text typography. See `docs/RC_CYCLE221_RESULTS_GRADING_AND_PDF_IMPORT.en.md`.


## RC270 full-instance backup and directory governance

Platform administrators can download PostgreSQL + persistent assets as a full `.tar.gz` archive or schedule periodic backups to POSIX/NFS, S3-compatible storage, or HTTPS WebDAV. Enable backend mounts through Helm/Kubernetes wizard and edit the destination under server settings. LDAP self-registration requires a successful directory bind and remains pending until approval; the admin user panel supports directory lookup and assignment of a Quorivio role. Operational audit retention is configurable under server settings. Results pie percentages/option numbers and color-aware slices, plus optional bar hit gradients, are set in *Format widget*. See `docs/RC_CYCLE270_FULL_BACKUP_LDAP_AUDIT_RESULTS.it.md` for constraints and restore instructions.

## Local session copies (RC285)

In the sidebar of an open session, choose **Export locally (.quo)** to download a portable copy containing slides, widgets, master schemes, scheduled dates/appointments and all presenter-owned media, including unused library files. Choose **Import locally (.quo)** in the sidebar (also without an open session) to select a file; the server checks archive integrity and antivirus, then creates a **new** session without overwriting the original. Participant identities, submissions, statistics and secrets are excluded; use independent administrator backups for instance-wide disaster recovery. Limits: 100 MiB bundle, 80 MiB media, 300 attachments.
