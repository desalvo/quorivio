# quorivio — portable handoff

**UAHP v1.0 • 2026-12-18**

Repository: [desalvo/quorivio](https://github.com/desalvo/quorivio)  
Authorized development branch: `fix/rc341-visual-export-runtime-e2e`  
Baseline source commit: [`3cce3052d07cfee0e21f0b56fbca2974504c2189`](https://github.com/desalvo/quorivio/commit/3cce3052d07cfee0e21f0b56fbca2974504c2189).

RC341 feature branch / PR #59; not merged or published by this migration.

Progress: 85.25% — Independent readiness per RC341 docs (43 accepted, 17 partial).

This is the root navigation and session checkpoint, not a replacement for existing detailed records. The commit containing this handoff is the checkpoint SHA. No code change, new test result, production operation, release, or readiness promotion is asserted by protocol migration.

## Authoritative detailed project records
- [docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md](docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md)
- [docs/DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md)
- [docs/DEVELOPMENT_STATUS.it.md](docs/DEVELOPMENT_STATUS.it.md)

## Next steps / Prossimi passi
- **Q-01:** Check PR #59 exact SHA CI and production-like converter smoke; distinguish staging export acceptance.
- **Q-02:** Keep release gates and publish flags unchanged; continue authenticated end-to-end export diagnostics.

## Continuing work / Riprendere
Follow [AGENTS.md](AGENTS.md), [protocol](.handoff/PROTOCOL.md), [structured state](.handoff/state.json), [tasks](.handoff/tasks.json), [history](.handoff/history.jsonl) and [resume prompts](AI_RESUME_PROMPTS.md). Always inspect current GitHub branch, commit differences and exact-commit CI before edits. In ChatGPT, refresh `Quorivio-HANDOFF-GitHub.md` from GitHub after verification; never treat it as the source of truth. If another model cannot access ChatGPT Library, defer this refresh and report it.

## UAHP inventory reconciliation
The initial protocol-only CI run [50295494848](https://github.com/desalvo/quorivio/actions/runs/50295494848) correctly rejected new tracked files missing from the active SHA-256 manifest. The manifest now includes every added file; verify new CI before claiming success. Future checkpoints must regenerate the active inventory after changing handoff or any tracked file. No gate bypass or release.
