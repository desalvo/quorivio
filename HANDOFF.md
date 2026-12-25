# Quorivio — portable handoff

**UAHP v1.0 • 2026-12-25**

Repository [desalvo/quorivio](https://github.com/desalvo/quorivio) · `fix/rc341-visual-export-runtime-e2e` · [PR #59](https://github.com/desalvo/quorivio/pull/59)
Source baseline [27308315b05f](https://github.com/desalvo/quorivio/commit/27308315b05f2b73ba8522f242de31a2fdada71b). This checkpoint is the containing commit.

RC342 fixes the initial page of mapped exports and synchronizes npm v2 workspace metadata. Authenticated PostgreSQL 18.7 tests passed for both roles and formats, including page order, anonymous denial and cleanup. Clean install, build, 689 API tests, 5 routing tests and 38 Python checks passed.

PR run 51808052773 detected a stale legacy workspace constraint. CI needs to rerun on this revision.

Independent RC readiness **85.25%** (weighted, 43 accepted, 17 partial). Strict release requires reviewed external evidence tied to the candidate commit. No tag, release, publication or deployment authorized.

## Next steps / Prossimi passi

Check the image gate and test authenticated PDF/PPTX on a disposable database before merging.

## Authoritative detailed project records
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
