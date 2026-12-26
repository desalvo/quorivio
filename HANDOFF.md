# Quorivio — portable handoff

**UAHP v1.0 · 2026-12-26** · [main](https://github.com/desalvo/quorivio/tree/main) · [baseline e21cb74659b4](https://github.com/desalvo/quorivio/commit/e21cb74659b41a21bea95fae4548a1d30b0a73ea)

Quorivio 0.1.0 publication. The 49 historical Gitleaks exceptions each specify commit, file, rule and line. The 47 inventory hashes matched SHA-256 recomputed from the corresponding Git blobs. Two removed fixtures used synthetic CI data and a public RFC 6238 test vector. Application and workflows are unchanged.

Baseline e21cb74659b4 passed full CI 51942708274 and software-stable (60/60). Manual run 52008154522 stopped before publication in a 733-commit scan. Verify the containing commit via full CI, software-stable and manual Docker Hub publication (0.1.0 and latest) before publishing GitHub Release v0.1.0. No deployment authorized.

## Next steps / Prossimi passi

Use [software-stable](docs/SOFTWARE_010_IT_EN.md) for software and production for real-world acceptance. The production matrix remains at **85.25%** (43 accepted, 17 partial). Keep private evidence outside Git.

Verificare sul commit corretto la CI completa, la qualifica software e la pubblicazione Docker prima della release v0.1.0. Le 49 impronte storiche riguardano 47 hash ricalcolati e due dati di test rimossi. Le 50 evidenze per la produzione rimangono separate. Nessun deploy autorizzato.

## Authoritative detailed project records
- [docs/SOFTWARE_010_IT_EN.md](docs/SOFTWARE_010_IT_EN.md)
- [docs/STABLE_LAB_IT_EN.md](docs/STABLE_LAB_IT_EN.md)
- [docs/RC2_REVIEW_IT_EN.md](docs/RC2_REVIEW_IT_EN.md)
- [docs/RC1_VIRTUAL_IT_EN.md](docs/RC1_VIRTUAL_IT_EN.md)
- [docs/RC345_CANDIDATE_IT_EN.md](docs/RC345_CANDIDATE_IT_EN.md)
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
