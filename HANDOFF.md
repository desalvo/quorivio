# Quorivio — portable handoff

**UAHP v1.0 • 2026-12-25**

Repository [desalvo/quorivio](https://github.com/desalvo/quorivio) · `fix/rc341-visual-export-runtime-e2e` · [PR #59](https://github.com/desalvo/quorivio/pull/59)
Source baseline [819065e84a0d](https://github.com/desalvo/quorivio/commit/819065e84a0d3c7dd03a13e127d1f99a8683be8b). This checkpoint is the containing commit.

RC343 isolates capture from Chromium HTTPS upgrades and adds a Compose network alias. Four authenticated downloads passed locally. RC342 local load: 500/500 WebSockets, zero errors, p95 join 65.8 ms and first snapshot 149.1 ms.

PR run 51808785948 passed validation and all four isolated image exports but failed the new authenticated Docker PDF test. Recheck both Docker fixtures on this revision.

Independent RC readiness **85.25%** (weighted, 43 accepted, 17 partial). Strict release requires reviewed external evidence tied to the candidate commit. No tag, release, publication or deployment authorized.

## Next steps / Prossimi passi

Merge PR #59 only after successful CI, run [full-ci] on main and verify the external review packet separately.

## Authoritative detailed project records
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
