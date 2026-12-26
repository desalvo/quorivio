# Quorivio 0.1.0 · RC345

## Italiano

Il candidato tecnico usa la versione applicativa 0.1.0-dev e lo SHA completo. Il ciclo RC345 verifica 48 passaggi di 14 job per le 17 aree ancora parziali e per la build. La CI completa su main crea le immagini Docker amd64 e i manuali, senza pubblicare su un registro. La compilazione ARM64 viene eseguita e testata su runner nativo.

La prova Chromium confronta la geometria della miniatura con la pagina salvata, usa il tocco emulato e controlla la navigazione da tastiera e il focus. La prova PostgreSQL alterna le repliche tra richiesta di recupero, cambio password, revoca e MFA. Simula l'indisponibilità SMTP su B, riprova su A tramite SMTPS locale e consuma il codice una sola volta su B. Controlla il rifiuto dei provider social disattivati. Non attesta la consegna presso provider esterni né il consenso OAuth reale.

Usare il comando seguente da un checkout del commit verificato con GitHub CLI autenticato in lettura. Il percorso di uscita deve essere nuovo e privato. CHECKS.md collega i controlli ai log e indica i 50 allegati richiesti. Per importare prove già anonimizzate, aggiungere l'opzione facoltativa indicata sotto. Per ogni voce usare il nome riportato nell'elenco e una sola estensione ammessa. Le identità e le decisioni sono riservate agli interessati. Conservare le prove fuori da Git. Il controllo finale deve fallire finché manca una convalida. La matrice e il preflight rigoroso restano vincolanti.

## English

The technical candidate uses application version 0.1.0-dev and the full source SHA. RC345 checks 48 steps across 14 jobs for the build and the 17 partial areas. Full CI on main builds private amd64 Docker archives and manuals and tests arm64 on a native runner. No registry publication is requested.

Chromium compares thumbnail geometry with the saved page and checks emulated touch, keyboard access and focus. PostgreSQL tests alternate replicas during password recovery, revocation and MFA. With SMTP unavailable on B, the same challenge is retried through A's local SMTPS sink and redeemed once on B. Disabled social providers must refuse sign-in. External delivery, real consent, physical devices, independent infrastructure and professional reviews require separate evidence.

Run from the verified checkout with read-only GitHub CLI access. Use a new private destination. CHECKS.md links the logs and lists 50 required files. Optionally batch-import redacted attachments named after each listed entry plus a supported extension. Keep evidence outside Git. Operators and independent reviewers enter their own identities and decisions. The last check must fail while reviews are missing. The ledger and strict preflight still apply.

```sh
sha=$(git rev-parse HEAD)
python3 tools/rc_candidate.py --commit "$sha" --run "$RUN_ID" --out "../review-$sha"
# Optional / facoltativo, e.g. ../redacted/$sha/A1_touch-device.mp4
python3 tools/rc_candidate.py --commit "$sha" --run "$RUN_ID" --out "../review-import-$sha" --inbox "../redacted/$sha"
python3 tools/rc_external_evidence.py --check "../review-import-$sha" --expected-commit "$sha"
```

Offline replay / Riproduzione offline · Replace `--run "$RUN_ID"` with `--snapshot PATH` for trusted exports containing `commit`, `run`, `jobs`, `artifacts`. Offline input cannot authenticate its own origin. / Usare solo esportazioni attendibili. La modalità offline non autentica l'origine.
