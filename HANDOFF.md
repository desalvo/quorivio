# Quorivio — portable handoff

**UAHP v1.0 · 2026-12-26** · [main](https://github.com/desalvo/quorivio/tree/main) · [baseline 2c735a9fe7a2](https://github.com/desalvo/quorivio/commit/2c735a9fe7a20e07914ca2e335cd0efae31aec6e)

0.1.0 separates software qualification from production. Validate software against the exact main run, crash recovery, timed restore and version-matched manuals. The original production criteria and 50 external requirements remain in force.

Baseline 2c735a9fe7a2 passed full CI 51937848471 and RC2 checks. Run software-stable on the containing commit after its full campaign and verify the assembled package. No publication or deployment authorized.

## Next steps / Prossimi passi

Use [software-stable](docs/SOFTWARE_010_IT_EN.md) for software and production for real-world acceptance. The production matrix remains at **85.25%** (43 accepted, 17 partial). Keep private evidence outside Git.

Verificare il commit su main e la CI completa. Usare software-stable per la qualifica software e production per la verifica in ambiente reale. Le 50 evidenze indipendenti rimangono separate.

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
