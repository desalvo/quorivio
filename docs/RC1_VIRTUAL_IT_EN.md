# Quorivio 0.1.0-rc.1

## Virtual release candidate

On 26 December 2026 the maintainer accepted virtual testing for the RC and deferred physical devices and live providers to stable. The virtual decision covers technical checks only. Independent review, production sign-off, publication, deployment and claims of legal compliance are outside its scope.

All 60 weighted criteria must have passing checks on the same main push. The RC includes the original 43 bounded criteria and virtual checks for the 17 broader areas. The 72 required steps cover all 14 jobs including the campaign summary. Any skipped or failed required step, wrong revision, missing artifact, unexpected active publication or missing source file blocks acceptance. Run after Actions completes in a clean checkout of the exact candidate. The original source inventory and its RC293 editorial identifier remain in use.

## Candidata in ambiente virtuale

Il 26 dicembre 2026 il responsabile del progetto ha accettato per la RC le prove virtuali, rinviando dispositivi fisici e provider reali alla stabile. La decisione riguarda i controlli tecnici. Le valutazioni indipendenti, l’idoneità alla produzione e le attestazioni legali restano distinte. La RC non autorizza pubblicazioni o installazioni esterne.

I 60 criteri devono superare le prove sullo stesso push su main. Ai 43 criteri già circoscritti si aggiungono le verifiche virtuali per le 17 aree più ampie. I 72 passaggi coprono tutti i 14 job, incluso il riepilogo. Un passaggio obbligatorio saltato o fallito, un commit diverso, un artefatto mancante, una pubblicazione inattesa o un file obbligatorio mancante bloccano la verifica. Usare un checkout pulito dopo il completamento della CI. RC293 rimane l’identificativo dell’inventario e dell’edizione dei manuali.

| IDs | Virtual evidence / Prove virtuali | Stable review / Verifica per la stabile |
|---|---|---|
| A1–A4 | Chromium touch, preview geometry, conflicts, keyboard focus, Firefox, WebKit, PowerPoint conversions | Physical touch, Office corpus, screen readers and human accessibility assessment |
| B1–B4 | Two API processes, WebSocket recovery, timed participation, 500 clients, KIND ingress recovery | Independent hosts, network and storage faults, real users and devices |
| C1–C4 | TLS mail sink, MFA fallback, simulated OAuth transport, identity revocation, ClamAV and shared files | Public consent, mail providers, managed scanner, storage and key custody |
| D1–D3 | Compilation, PostgreSQL restore, retention, native amd64/arm64, Podman, two TLS controllers | Production recovery objectives, offsite storage, independent hardware and TLS |
| D4–D6 | Dependency and image scans, credential checks, keyboard and document tests, bilingual manuals, erasure | Independent security, AGID, editorial, GDPR and operational review |

## Commands / Comandi

```sh
sha=$(git rev-parse HEAD)
python3 tools/rc_release_preflight.py --profile virtual-rc --strict --commit "$sha" --run "$RUN_ID" --output ../virtual-rc.json
python3 tools/rc_candidate.py --commit "$sha" --run "$RUN_ID" --out "../review-$sha"
python3 tools/rc_release_preflight.py --profile stable --strict --commit "$sha" --evidence-dir "../review-$sha" --output ../stable.json
```

The first two commands use GitHub CLI with read access. For trusted Actions API exports containing commit, run, jobs and artifacts, replace the first command's run option with `--trusted-actions-export PATH`. Offline replay cannot authenticate the exporter. Never use an untrusted snapshot. The final command intentionally fails until the independent matrix and reviewed packet both pass. Track all 50 evidence requirements in the private review folder. The original strict mode defaults to stable and never uses an RC result for approval.

I primi due comandi usano GitHub CLI in lettura. Per esportazioni attendibili dalle API di Actions con commit, run, jobs e artifacts si può sostituire l’opzione run del primo comando con `--trusted-actions-export PATH`. La verifica offline non autentica la provenienza del file. Il comando finale richiede sia la matrice indipendente sia il fascicolo approvato. Le 50 prove per la stabile restano nella procedura di revisione privata. Il controllo rigoroso predefinito usa il profilo stabile.
