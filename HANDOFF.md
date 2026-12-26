# Quorivio — portable handoff

**UAHP v1.0 · 2026-12-26** · [main](https://github.com/desalvo/quorivio/tree/main) · [baseline 0e55f48e1e0a](https://github.com/desalvo/quorivio/commit/0e55f48e1e0af20b53c2e129deeaea9539eb4e61)

0.1.0-rc.1 separates virtual RC acceptance from independent stable approval. Verify all 60 gates against 72 exact Actions steps, 14 jobs and three archives on the containing commit.

Baseline 0e55f48 passed full CI 51884594416. RC1 compiled locally and passed 1,280 Node tests and 42 focused checks. No completion is inferred for the containing commit until its own full campaign and preflight pass.

## Next steps / Prossimi passi

Run the [virtual RC preflight](docs/RC1_VIRTUAL_IT_EN.md) with the completed main run ID and the exact checkout. A passing result is valid only for that commit. Production-like virtual tests are accepted for this RC. Physical devices, live providers and independent reviews stay separate. The stable matrix remains at **85.25%** (43 accepted, 17 partial). No publication, tag, release or deployment authorized.

Per riprendere, verificare lo SHA su main e la CI completa. Usare il profilo virtual-rc per la candidata e il profilo stable per la stabile. Conservare le 50 evidenze indipendenti fuori da Git.

## Authoritative detailed project records
- [docs/RC1_VIRTUAL_IT_EN.md](docs/RC1_VIRTUAL_IT_EN.md)
- [docs/RC345_CANDIDATE_IT_EN.md](docs/RC345_CANDIDATE_IT_EN.md)
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
