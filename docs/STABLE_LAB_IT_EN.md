# Quorivio 0.1.0-rc.2 · 2026-12-26

## Italiano

Il laboratorio si esegue su un checkout Git compilato, con le dipendenze Python della CI, Chromium e Docker oppure PG_BIN impostato sulla directory dei binari di PostgreSQL 18. Richiede le porte locali 18080–18082 e 54521 libere. Crea dati sintetici e arresta solo i processi di prova. Il rapporto JSON contiene il commit e le misure aggregate.

```sh
npm run build
python3 tools/ci_stable_recovery.py --browser --output /tmp/quorivio-recovery.json
```

- Il test distribuisce 500 partecipanti su due processi con un database condiviso. Dopo 250 voti interrompe A. Il client di prova riconnette esplicitamente 250 partecipanti a B e verifica che gli altri 250 siano rimasti collegati. Dopo il riavvio controlla su entrambe le repliche il totale di 500 voti unici dopo 750 ritrasmissioni.
- Una prova distinta verifica la riconnessione automatica dell’app in Chromium. Il proxy locale interrompe il servizio mentre cambia la domanda. Il partecipante deve vedere quella nuova nella stessa pagina e conservare la sessione. In Actions la prova di carico rigorosa avvia anche il laboratorio, con la prova browser quando Chromium è configurato.
- I controlli sui PDF confrontano la gerarchia e le pagine dei titoli con il sommario e verificano l’ordine delle pagine per titoli, figure e tabelle. I controlli sulle evidenze respingono allegati duplicati, record ambigui e riferimenti a una versione o a un commit diverso.
- Sulle otto viste di Chromium, 12 dei 175 campioni di testo con contrasto incerto per axe erano sotto soglia prima della correzione, zero dopo. La misura confronta il colore CSS con lo sfondo renderizzato senza testo e usa il rapporto mediano sui pixel del testo visibile. La soglia è 4,5 per testo normale e 3 per testo grande. Un test ripetibile controlla gli estremi delle sfumature dei pulsanti.

La [decisione del responsabile](RC2_REVIEW_IT_EN.md) resta registrata. Le prove su un singolo host non attestano la continuità fra siti, il comportamento di dispositivi e provider reali, la conformità di accessibilità o la qualifica esterna per la stabile.

## English

Use a compiled Git checkout with the CI Python dependencies, Chromium and Docker or PG_BIN pointing to PostgreSQL 18 binaries. Free local ports 18080–18082 and 54521 are required. The commands above use synthetic data and stop only lab processes. The JSON report records the commit and aggregate measurements.

- Two processes share a database and serve 500 participants. After 250 votes process A stops abruptly. The harness explicitly reconnects 250 clients to B, checks the other 250 stayed connected and verifies both replicas after restart. The expected total is 500 unique votes after 750 retries.
- A separate Chromium test checks automatic application recovery through a local proxy during an outage and question change. The same page must display the new question and preserve membership. Strict load testing in Actions also runs the lab, including the browser check when Chromium is configured.
- PDF checks compare heading levels and pages with the outline and verify page order for headings, figures and tables. Evidence checks reject duplicate attachments, ambiguous records and version or commit mismatches.
- In eight Chromium views, 12 of 175 text samples left undecided by axe fell below the contrast threshold before the change and zero afterwards. The screen check uses the median ratio between CSS text color and rendered background with the text hidden at visible glyph pixels. Thresholds are 4.5 for normal text and 3 for large text. A regression test covers button gradient endpoints.

[Owner approval](RC2_REVIEW_IT_EN.md) remains recorded. Single-host tests cannot attest to cross-site continuity, real devices and providers, accessibility conformance or external stable qualification.
