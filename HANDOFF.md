# Quorivio — portable handoff

**UAHP v1.0 · 2026-12-26** · [main](https://github.com/desalvo/quorivio/tree/main) · [baseline 444923adc290](https://github.com/desalvo/quorivio/commit/444923adc290e73e2004de51677f026c7767e8cf)

0.1.0-rc.2 fixes the five RC1 control findings and tags all six bilingual manuals. Owner approved the 17 technical reviews. The 50 stable evidence requirements remain distinct.

Baseline 444923adc290 passed full CI 51926455822. RC2 passed the Chromium editor flow with PostgreSQL and eight local axe scans. Validate the containing commit against its own 14 jobs and 72 checks.

## Next steps / Prossimi passi

Run the [virtual RC preflight](docs/RC2_REVIEW_IT_EN.md) with the completed main run ID and the exact checkout. A passing result is valid only for that commit. Production-like virtual tests are accepted for this RC. Physical devices, live providers and external evidence stay separate. The stable matrix remains at **85.25%** (43 accepted, 17 partial). No publication, tag, release or deployment authorized.

Per riprendere, verificare lo SHA su main e la CI completa. Usare il profilo virtual-rc per la candidata e il profilo stable per la stabile. Conservare le 50 evidenze indipendenti fuori da Git.

## Authoritative detailed project records
- [docs/RC2_REVIEW_IT_EN.md](docs/RC2_REVIEW_IT_EN.md)
- [docs/RC1_VIRTUAL_IT_EN.md](docs/RC1_VIRTUAL_IT_EN.md)
- [docs/RC345_CANDIDATE_IT_EN.md](docs/RC345_CANDIDATE_IT_EN.md)
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.
