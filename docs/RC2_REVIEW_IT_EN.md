# Quorivio 0.1.0-rc.2

## Italiano

Il 26 dicembre 2026 il responsabile del progetto ha approvato le verifiche indipendenti per le 17 aree del ciclo RC2. Il [verbale](validation/RC2_OWNER_REVIEW.json) registra la decisione per questa versione. Le misure esterne e la loro provenienza restano verificabili separatamente. La decisione non autorizza pubblicazione o deploy.

- Importazione ed esportazione locale usano il testo visibile come nome. La miniatura annuncia numero e titolo una volta. Le scorciatoie sono disponibili nella descrizione.
- I menu di Forme e Linee hanno pulsanti separati. La prova Chromium con PostgreSQL controlla i nomi, le dimensioni dopo lo zoom, la separazione dei comandi e il tocco su ciascun bordo.
- I sei manuali includono tag PDF. RC293 identifica l’edizione editoriale del 10 novembre, mentre la versione dell’app compare separatamente. Il generatore verifica l’albero logico dopo la rifinitura, le intestazioni delle tabelle, i testi alternativi e i collegamenti. Le copie in Git usano le schermate storiche identificate. La CI acquisisce nuove schermate del commit e rigenera i PDF. Questi controlli non certificano la conformità PDF/UA.

## English

On 26 December 2026 the project owner approved independent reviews for all 17 areas of the RC2 cycle. The [versioned record](validation/RC2_OWNER_REVIEW.json) carries this decision separately from measured evidence. Publication and deployment remain out of scope.

- Import and export now use their visible text as their accessible names. The thumbnail reads its number and title once and provides shortcut help as a description.
- Separate shape and line menu targets are tested at effective zoom, including edge taps, accessible names and separation from the insert buttons.
- All six guides are tagged. RC293 denotes the November 10 editorial edition. The application version appears separately. The generator checks the finished tag tree, table headers, alternative text and links. Git copies use identified archive screenshots. CI captures the actual commit and renders fresh guides. PDF/UA certification remains outside these checks.

## Reproduction / Riproduzione

Use the [virtual acceptance procedure and matrix](RC1_VIRTUAL_IT_EN.md) at the exact RC2 main SHA. Use an empty directory outside Git for the candidate dossier. Preserve the owner decision in the preflight outputs. Populate the separate operator packet only from measured evidence for that commit.

Eseguire la [procedura di qualifica virtuale](RC1_VIRTUAL_IT_EN.md) sullo SHA esatto di RC2 su main. Conservare il fascicolo in una directory vuota fuori da Git. I rapporti includono la decisione del responsabile. Compilare il fascicolo degli operatori con le misure effettive riferite al commit.

```sh
python3 -m unittest tools.tests.test_rc2_acceptance
python3 tools/rc_release_preflight.py --profile virtual-rc --strict --commit "$(git rev-parse HEAD)" --run "$RUN_ID"
python3 tools/rc_release_preflight.py --profile stable --strict --commit "$(git rev-parse HEAD)" --evidence-dir "$DOSSIER"
```

Stable still requires the 50 observations defined in [the evidence matrix](validation/RC136_OPERATOR_EVIDENCE_REQUIREMENTS_20261102.json). The stable check exits with 2 while evidence is incomplete. La stabile richiede le 50 evidenze della matrice. Finché il fascicolo è incompleto il controllo restituisce 2.
