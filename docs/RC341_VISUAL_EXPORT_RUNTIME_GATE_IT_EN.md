# RC341 — Verifica reale del rendering PDF e PPTX nel converter

## Italiano

L'errore di dashboard \`Rendering della presentazione non riuscito (HTTP 502)\` indica una risposta non riuscita al download autenticato. Può derivare dal worker (HTTP 422 trasformato dall'app in 502), dal proxy oppure da problemi del deployment. La RC340 ha reso l'errore gestibile ma non ha testato il percorso reale di cattura del browser **all'interno dell'immagine converter**.

La RC341 aggiunge nel job \`image-build\` una prova **obbligatoria e fail-closed** che:
1. estrae il bundle React compilato dalla **stessa immagine app** destinata alla pubblicazione;
2. avvia **la stessa immagine converter**, senza privilegi, con root filesystem in sola lettura, memoria e CPU limitate e directory isolata;
3. usa un server HTTP esclusivamente in loopback con uno snapshot sintetico di 3 pagine, tra cui una pagina partecipante nascosta al presentatore e mappata a una pagina visibile;
4. verifica il token di accesso alla definizione e il blocco delle altre richieste API;
5. richiede al worker le quattro combinazioni PPTX/PDF per presentatore/partecipante;
6. controlla i documenti generati dentro il container rispettando il permesso 0600, inclusi il numero di slide, le immagini OOXML, l'intestazione PDF e il trailer PDF;
7. pulisce i dati temporanei. Nessun account, sessione utente, accesso Internet o segreto di produzione.

Questo test **non sostituisce** un export autenticato completo contro PostgreSQL reale, né gli eventi/log del deployment \`quorivio.apps.desalvo.eu\`. Lo smoke RC339 su staging resta opt-in. L'esito delle build/CI verrà verificato prima di qualsiasi pubblicazione.

Per classificare il guasto reale, verificare dopo un tentativo i soli log tecnici (senza cookie/token/dati personali):

    kubectl -n <namespace> logs <nome-pod> -c converter --since=5m
    kubectl -n <namespace> logs <nome-pod> -c quorivio --since=5m
    kubectl -n <namespace> describe pod <nome-pod>

La percentuale di prontezza RC indipendente rimane 85,25%.

## English

RC341 introduces mandatory real converter-image Chromium/LibreOffice smoke using the actual compiled web bundle for presenter/participant PDF and PPTX exports. A synthetic local-only test fixture exercises both formats and both views, checks final document integrity, and preserves private per-job paths and token checks. The test is not a substitute for PostgreSQL-authenticated staging acceptance or production logs. The reported 502 remains unconfirmed as resolved on the live installation. Independent RC readiness stays 85.25%.

### Esito del primo collaudo RC341

La CI [43762696511](https://github.com/desalvo/quorivio/actions/runs/43762696511) ha correttamente bloccato il rilascio: Chromium nel converter reale si è chiuso in fase `launch` con eccezione `TargetClosedError`, generando HTTP 422. La causa compatibile è l'ambiente HOME/XDG non scrivibile in presenza di `readOnlyRootFilesystem`; la RC341 alloca quindi un HOME/profilo Chromium privato per job su `/tmp`, escludendo le credenziali del worker dalle variabili passate al browser. Anche il default HOME dell'immagine converter è ora `/tmp`, scrivibile mediante tmpfs. **È una correzione da ricollaudare:** non rappresenta ancora una prova di risoluzione sul sito reale.

English: The first mandatory image test failed at Chromium browser startup (`TargetClosedError`). RC341 now uses a per-job writable HOME/XDG environment with a credential-free browser environment and a writable converter HOME under the existing /tmp mount. These changes require rerunning the same fail-closed image test.

## RC342 — PostgreSQL / Chromium / LibreOffice

**RC342 (25 dicembre 2026)** — Se la prima slide rimandava a una pagina diversa per il partecipante e la successiva non aveva una pagina associata, l’assenza di selezione faceva partire la cattura dalla seconda slide. Chromium attendeva la prima fino al timeout e l’API restituiva 502. Ora la cattura parte dalla prima pagina visibile. Il test autenticato su database vuoto controlla l’ordine dei due sfondi nei quattro download PDF/PPTX. Prova locale superata con PostgreSQL 18.7, Chromium e LibreOffice. Restano separati i controlli Docker e staging. Prontezza indipendente invariata all’85,25%.

**RC342 (25 December 2026)** — When the first visible slide mapped a different participant page and the next slide had no mapping, an absent selection matched the second slide. Chromium waited for page zero and the API returned 502. An empty selection now starts at the first visible page. The authenticated regression uses a fresh database and verifies the two backgrounds in order for each of the four PDF/PPTX downloads. Local PostgreSQL 18.7, Chromium and LibreOffice passed. Docker CI and staging are separate checks. Independent readiness remains 85.25%.

The CI script runs the authenticated test after the isolated worker fixture. It creates a private Docker network, a fresh PostgreSQL 18 instance, a short-lived volume and random credentials. The ordinary staging smoke remains read-only. Never run the bootstrap test on an existing deployment.

## RC343 · Trasporto interno / Internal transport

**IT** — Il test Docker autenticato ha restituito HTTP 502 al primo PDF dopo il successo delle quattro catture in loopback. A parità di endpoint locale, Chromium ha tentato TLS per il nome breve `app` e ha caricato correttamente `quorivio-api`. Anche gli asset relativi di una pagina HTTP su host interno possono essere promossi a HTTPS dalla CSP del sito pubblico. Compose usa ora l’alias DNS `quorivio-api`. La pagina di cattura vive su un’origine HTTPS virtuale intercettata da Playwright. Il worker effettua le richieste all’origine interna configurata e rifiuta i redirect. Il token è limitato alla definizione del singolo job. La CSP pubblica e il loopback di Helm restano invariati. Ricreare app e converter insieme al prossimo aggiornamento autorizzato di Compose. Le prove locali non certificano la configurazione dell’ingress pubblico.

**EN** — The authenticated Docker test returned HTTP 502 on its first PDF after all four loopback captures passed. Chromium attempted TLS for the short host `app` but loaded the identical HTTP endpoint under `quorivio-api`. Public CSP can also upgrade relative assets on an internal HTTP host. Compose now supplies the alias, while Playwright serves a virtual HTTPS capture origin from the configured internal endpoint, refusing redirects and limiting the capability to the job definition. Public CSP and the Helm loopback remain unchanged. Recreate both services together on the next authorized Compose rollout. Verify the public ingress independently.
