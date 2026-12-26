# Quorivio — portable handoff

**UAHP v1.0 · 2026-12-26** · [main](https://github.com/desalvo/quorivio/tree/main) · [baseline 74ccd451d8a3](https://github.com/desalvo/quorivio/commit/74ccd451d8a3b343627089ed283e8f25cc060515)

0.1.0-rc.2 adds isolated 500-client crash recovery and browser reconnection checks, improves contrast and ARIA semantics, and checks PDF order and stable evidence integrity. Owner approval covers 17 reviews. External evidence remains pending.

Baseline 74ccd451d8a3 passed full CI 51932085916. Verify each new main commit with its own 14 jobs, 72 checks, recovery report, clean install, upgrade and both preflights.

## Next steps / Prossimi passi

Run the [virtual RC preflight](docs/RC2_REVIEW_IT_EN.md) with the completed main run ID and the exact checkout. A passing result is valid only for that commit. Production-like virtual tests are accepted for this RC. Physical devices, live providers and external evidence stay separate. The stable matrix remains at **85.25%** (43 accepted, 17 partial). No publication, tag, release or deployment authorized.

Per riprendere, verificare lo SHA su main e la CI completa. Usare il profilo virtual-rc per la candidata e il profilo stable per la stabile. Conservare le 50 evidenze indipendenti fuori da Git.

## Authoritative detailed project records
- [docs/STABLE_LAB_IT_EN.md](docs/STABLE_LAB_IT_EN.md)
- [docs/RC2_REVIEW_IT_EN.md](docs/RC2_REVIEW_IT_EN.md)
- [docs/RC1_VIRTUAL_IT_EN.md](docs/RC1_VIRTUAL_IT_EN.md)
- [docs/RC345_CANDIDATE_IT_EN.md](docs/RC345_CANDIDATE_IT_EN.md)
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
