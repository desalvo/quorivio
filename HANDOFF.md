# Quorivio — portable handoff

**UAHP v1.0 • 2026-12-25**

Repository [desalvo/quorivio](https://github.com/desalvo/quorivio) · `fix/rc341-visual-export-runtime-e2e` · [PR #59](https://github.com/desalvo/quorivio/pull/59)
Source baseline [d3363265e908](https://github.com/desalvo/quorivio/commit/d3363265e90835a273460db17397b59f8088a651). This checkpoint is the containing commit.

RC344 refreshes Alpine base packages in both stages and Debian packages after APT and zlib checks. 21 container and deployment regressions passed locally.

PR run 51810241777 on d336326 passed validation and both Docker export fixtures (four isolated plus four authenticated documents, anonymous denial and cleanup). Trivy blocked the app for 13 HIGH findings in BusyBox and OpenSSL packages. Converter scan pending. Local RC343 suite passed 2,565 Python tests.

Independent RC readiness **85.25%** (weighted, 43 accepted, 17 partial). Strict release requires reviewed external evidence tied to the candidate commit. No tag, release, publication or deployment authorized.

## Next steps / Prossimi passi

Verify both image scans and PR CI. Merge into main with [full-ci] only on success. After merge use main and the merge commit as the next baseline. Keep staging and the 17 independent approvals separate.

## Authoritative detailed project records
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
