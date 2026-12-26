# Quorivio 0.1.0 · Software and production / Software e produzione

## English

On 26 December 2026 the maintainer requested separate software and production criteria. Version 0.1.0 identifies the build. Only a passing software report for its exact commit establishes software qualification. It grants no permission to publish, tag or deploy. The prior [RC2 review](validation/RC2_OWNER_REVIEW.json) remains specific to RC2.

The software profile retains all 60 weighted criteria, 14 successful jobs and 72 named steps from one completed main push. Each criterion requires all its mapped steps. Scoring is all or nothing for this profile. A failed verification exits with an error and issues no positive report. Extra requirements include 500 connected clients on two disposable API processes, 750 retries with 500 unique votes, automatic same-page browser recovery, a timed PostgreSQL restore, 25 checksummed browser captures and six tagged manuals for the same version. Both archives must match their GitHub digests. The profile uses simulated identity providers, local TLS mail, browser touch emulation, automated accessibility checks, LibreOffice conversion and virtual clusters. It assesses technical controls for data handling and security. It cannot certify legal compliance or real-world accessibility.

Use a clean checkout, Python with PyMuPDF and authenticated GitHub CLI. Replace RUN_ID with the completed full campaign ID. Inspect the exit code and use a fresh output path on each run.

```sh
python3 tools/rc_release_preflight.py --profile software-stable --strict \
  --commit "$(git rev-parse HEAD)" --run RUN_ID --output /tmp/software-RUN_ID.json
```

For trusted offline replay replace `--run RUN_ID` with `--trusted-actions-export snapshot.json --software-dir evidence`. The directory must contain the original manuals archive as `manuals.zip`, the restore archive as `dr.zip` and the JSON object printed after `PASS stable recovery` in the same validation job as `recovery.json`. Offline replay assumes operator-trusted files. It does not authenticate their provenance. The artifacts must still be valid.

The default `stable` and its explicit alias `production` keep the original [matrix](RC_GATE_MATRIX.json), independent reviews and 50 external evidence requirements intact. Use a private evidence directory outside Git. Every production requirement still applies, including real providers, devices, independent infrastructure, operator review and third-party assessments.

```sh
python3 tools/rc_release_preflight.py --profile production --strict \
  --commit "$(git rev-parse HEAD)" --evidence-dir /private/production-evidence
```

## Italiano

Il 26 dicembre 2026 il responsabile ha richiesto la separazione fra qualifica software e qualifica di produzione. La versione 0.1.0 identifica la build. La qualifica software richiede un rapporto positivo sullo stesso commit. L’approvazione della RC2 resta circoscritta a quella versione. Tag, pubblicazione e deploy richiedono una decisione separata.

Il profilo software conserva i 60 criteri ponderati, i 14 job e i 72 passaggi obbligatori di un’unica CI completa su main. Ogni criterio richiede tutti i passaggi associati. Il profilo assegna il 100% solo a verifica completata. Controlla inoltre il recupero su due processi con 500 connessioni, 750 ritrasmissioni e 500 voti unici, la riconnessione automatica del browser nella stessa pagina, il ripristino PostgreSQL entro soglia, 25 schermate e sei manuali con tag della versione esatta. Verifica gli hash dei due archivi GitHub. Le prove impiegano provider di identità simulati, posta locale con TLS, tocco emulato, analisi automatica dell’accessibilità, LibreOffice e cluster virtuali. I controlli tecnici su sicurezza e trattamento dei dati non certificano la conformità legale o l’accessibilità effettiva.

Il primo comando richiede un checkout pulito, Python con PyMuPDF e GitHub CLI autenticato. Per la ripetizione offline utilizzare esclusivamente esportazioni attendibili, con i nomi indicati sopra. Il secondo comando verifica la produzione su una cartella privata. I profili production e stable conservano la matrice originale, le revisioni indipendenti e le 50 evidenze esterne per dispositivi, provider reali, infrastrutture indipendenti e verifiche specialistiche.
