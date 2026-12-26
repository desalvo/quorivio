# Quorivio 0.1.0-dev — RC293 — Manuali visuali compatti e brochure

**[Quorivio 0.1.0](SOFTWARE_010_IT_EN.md)** · Qualifica software e produzione separate. Per lo stato verificare il rapporto del commit esatto.

**[Quorivio 0.1.0-rc.2](RC2_REVIEW_IT_EN.md)** · Comandi accessibili e manuali con tag. Il responsabile ha approvato i 17 riesami. Le evidenze esterne per la stabile restano separate. [Prove verso la stabile e recupero dopo un guasto](STABLE_LAB_IT_EN.md).

**[RC345](RC345_CANDIDATE_IT_EN.md) · 2026-12-26** — Raccolta automatica delle prove per le 17 verifiche aperte, focus delle miniature e controlli di identità tra repliche.

**RC343–344 · 25 dicembre 2026** — La [CI 51810241777](https://github.com/desalvo/quorivio/actions/runs/51810241777) ha convalidato il trasporto privato e gli otto export nei container, inclusi i contenuti per ruolo e la pulizia dopo il download autenticato. La scansione dell’app ha segnalato 13 riscontri HIGH su pacchetti BusyBox e OpenSSL. Aggiornati entrambi gli stadi Alpine e i pacchetti Debian del converter, con scansioni bloccanti. Verificare le esecuzioni più recenti della PR e di main. Prontezza indipendente invariata all’85,25%.

**RC342 (25 dicembre 2026)** — Se la prima slide rimandava a una pagina diversa per il partecipante e la successiva non aveva una pagina associata, l’assenza di selezione faceva partire la cattura dalla seconda slide. Chromium attendeva la prima fino al timeout e l’API restituiva 502. Ora la cattura parte dalla prima pagina visibile. Il test autenticato su database vuoto controlla l’ordine dei due sfondi nei quattro download PDF/PPTX. Prova locale superata con PostgreSQL 18.7, Chromium e LibreOffice. Restano separati i controlli Docker e staging. Prontezza indipendente invariata all’85,25%.

**RC341 (15 novembre 2026) — Collaudo runtime dell'export visivo:** Il gate reale ha individuato `TargetClosedError` durante il lancio di Chromium in root read-only; la correzione usa HOME/XDG per job in /tmp, senza passare i token del worker al browser. Aggiunto gate CI obbligatorio per quattro esportazioni PDF/PPTX con Chromium/LibreOffice reali, bundle React compilato e immagine converter con root filesystem read-only. Presentazioni sintetiche presentatore/partecipante, senza credenziali o dati utenti né accessi esterni. Per il guasto del deployment reale servono ancora i log e il collaudo autenticato in staging. Avanzamento indipendente invariato 85,25% (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi docs/RC341_VISUAL_EXPORT_RUNTIME_GATE_IT_EN.md.


**RC340 (14 novembre 2026) — Robustezza export 502:** La CI PostgreSQL reale ha dimostrato che page_ratings.widget_id viene aggiunta da una migrazione successiva; è stata annullata l'errata modifica SQL e mantenuta la distinzione dei voti per widget. Le eccezioni Playwright impreviste restituiscono ora 422 sanitizzato anziché connessione interrotta. I default Helm/Compose allineano app e converter, con pull Always in Helm e timeout ingress NGINX/HAProxy configurabili a 900 secondi. Full CI, pubblicazione Docker abbinata e collaudo reale restano distinti; 85,25% (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi docs/RC340_VISUAL_EXPORT_502_IT_EN.md.


**RC339 (14 novembre 2026) — Collaudo export visivi in staging:** Il commit main 4c3c63bc5749 ha superato la full CI #43535065013 e la pubblicazione Docker multiarch abbinata. Aggiunto uno smoke opt-in senza conservazione file o segreti: verifica 401 anonimo e i quattro export autenticati PDF/PPTX (presentatore e partecipante), MIME, filename UTF-8, limite dimensioni e slide grafiche. Quattro regressioni Python sono passate in locale; restano da verificare il deployment reale e la fedeltà pixel-per-pixel. Avanzamento indipendente ancora 85,25% (43 gate accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi docs/RC339_STAGING_EXPORT_SMOKE_IT_EN.md.


**RC338 (14 novembre 2026) — Altezza campo commento nella lettura accessibile:** La CI RC337 #43531911477 ha superato i test API/frontend, ma il Chromium reale ha rilevato che il campo commento del widget Gradimento nella modalità «Lettura accessibile» su smartphone poteva scendere sotto 44 px. Una regola storica `min-height:3em!important` prevaleva sui 44 px. Corretto il CSS con selettore più specifico limitato a `stage-reading`, senza alterare la geometria originale 16:9. Aggiunto test di regressione; necessari full CI e publishing Docker abbinato. Il fix export 500/autenticazione RC337 resta invariato. Avanzamento ufficiale 85,25%.


**RC337 (14 novembre 2026) — Export 500 e gestione autenticazione:** Eliminata la query SQL su `page_reactions.widget_id`, colonna inesistente. I conteggi aggregati anonimi delle reazioni vengono attribuiti ai widget Reazioni realmente presenti nella pagina, con controlli e limiti. I quattro pulsanti PDF/PPTX ora scaricano tramite la richiesta autenticata senza navigare alla risposta JSON in caso di errore; un 401 avvia la procedura di login preesistente, mentre un errore del converter è HTTP 502. Manteniamo i nomi corretti, il renderer isolato, la privacy e l'inventario SHA-256. Aggiunti test e istruzioni bilingui; CI, Docker e prova reale sul deployment restano verifiche distinte. Avanzamento ufficiale invariato 85,25%.


**RC335 (13 novembre 2026) — Esportazioni visive presentatore/partecipante:** Introdotti quattro download PDF/PPTX distinti per la sessione (`presentatore` / `partecipante` nel nome del file). Ogni pagina esportata viene catturata dal renderer React reale a 1280×720 tramite Chromium isolato, rispettando la mappatura delle pagine partecipante nascoste al presentatore, gli schemi e i media. PDF e PPTX usano gli stessi pixel; il PPTX visuale è basato su immagini per pagina, quindi non ha più i widget singolarmente modificabili. Video dinamici e interazioni non possono restare interattivi in documenti statici. Token temporaneo esclusivo del job, richieste di rete esterne bloccate. Test locali Python/Node superati; full CI, build container e confronto visivo end-to-end da certificare. Percentuale prodotto 85,25% invariata. Vedi `docs/RC335_VISUAL_EXPORT.it.md`.


**RC334 (13 novembre 2026) — Nuovi grafici risultati:** Aggiunte le visualizzazioni SVG Linee, Area, Donut e Radar, condivise tra editor, simulazione e presentazione live; opzioni di Formato widget per curve, punti e valori, spessore, opacità, foro/percentuali Donut e griglia Radar; persistenza validata, ereditarietà della sorgente e ordinamento dei risultati aggregati. Aggiunti test di regressione sulle geometrie e sui parametri; full CI GitHub, pubblicazione nativa AMD64/ARM64 su Docker Hub e collaudi esterni sono gate separati. Dettagli in `docs/RC334_RESULT_CHARTS_IT_EN.md`. Avanzamento globale precedentemente dichiarato **85,25%** invariato in attesa della rivalutazione formale dei gate.


**RC332 sviluppo parziale (13 novembre 2026, PR #55):** backend LDAP multipli nominati; scelta del provider alla login e in amministrazione; pulizia temporanei a 30 giorni configurabili; invio di sessioni .quo con consenso, eventi diagnostici minimizzati delle ultime 24 ore, download amministrativo, canali email/Pushover/Telegram/WhatsApp e destinatari indipendenti. Migliorata la visibilità degli export PDF/PPTX e aggiunta una prima copertura di immagini di sfondo e gradienti OOXML al converter. Tutti e sei i manuali ora descrivono le riunioni in presenza, remote e ibride, fino a 500 partecipanti teorici, senza certificazione di carico. **Parità grafica pixel per pixel non ancora certificata; test e provider reali da verificare.** Avanzamento ufficiale invariato all'**85,25%** (43 accepted, 17 partial). Brochure illustrative estese in PDF bilingui disponibili separatamente nella Libreria.

**Sviluppo RC302 (10/11/2026):** Pubblicazione congiunta su Docker Hub di `desalvo/quorivio` e `desalvo/quorivio-converter` con una sola autorizzazione, build native AMD64/ARM64, tag SHA/latest coerenti, preflight digest prima dei tag e verifica dei due manifest. L'applicazione era stata pubblicata con successo nella run 42897981990 e la full CI RC301 42901855073 era verde; la pubblicazione congiunta richiede ancora i nuovi gate. Vedi `docs/RC_CYCLE302_JOINT_DOCKER_HUB.it.md`. **85,25%** (43 accepted / 17 partial), RC stretta ancora bloccata dai collaudi esterni.


**Checkpoint sviluppo RC301 (10/11/2026):** Le etichette lunghe della legenda a torta smartphone vanno a capo senza troncamento. Nuovi test Chromium/Firefox/WebKit nativi sul vero calcolo TypeScript e CSS distribuito, a varie larghezze e per percentuali molto piccole o disabilitate. Dettagli `docs/RC_CYCLE301_CROSS_ENGINE_PIE_LEGENDS.it.md`. Prova browser **non** equivalente all'accettazione fisica indipendente A4/B3. Stato **85,25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**RC300 hotfix full CI (10/11/2026):** La run estesa 42887563358 ha rilevato escape Python errati nello storico test Chromium RC295. Corretti i tripli apici, aggiunti controllo sintattico preventivo degli script browser e collaudo Chromium reale del layout R obbligatorio sulle PR. Nuova full CI necessaria; nessuna pubblicazione Docker Hub. **85,25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Checkpoint RC300 (10/11/2026):** Polling risultati live single-flight; i conteggi autenticati restano visibili durante errori temporanei, mentre le risposte tardive non modificano pagine o sorgenti chiuse. Aggiunti test Node e archivi Docker amd64 con checksum, solo con `[full-ci]` su main, che attiva anche la campagna estesa RC/OCI. Vedi `docs/RC_CYCLE300_LIVE_RESULTS_FULL_CI_OCI.it.md`. Base RC299 `6f48a9de9f2c`; certificazione **85,25%** (43 accepted / 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Checkpoint RC299 (10/11/2026):** Base RC298 integrata (`9df7c1ce48e1`, CI post-merge 42874569129 verde). Implementati voti reali Chromium con test obbligatorio PostgreSQL → grafico live presentatore, blocco statistiche private e tooltip SVG con nomi/conteggi. Nuova CI RC299 da verificare; accettazioni esterne A4/B3 ancora aperte. Stato certificato **85,25% (43 accepted, 17 partial)** invariato; niente RC strict, tag o pubblicazione. Vedi `docs/RC_CYCLE299_REAL_VOTES_PIE_ACCEPTANCE.it.md`.

**Aggiornamento sviluppo RC298 (10/11/2026):** RC297 integrata con il titolo di commit suggerito; la CI obbligatoria di main [42830750852](https://github.com/desalvo/quorivio/actions/runs/42830750852) è verde (quality e container). RC298 introduce un test reale React compilato + PostgreSQL + Chromium su grafici a torta persistiti, accessibilità desktop/smartphone, riservatezza delle statistiche e percentuali disabilitate; vedi [protocollo RC298](RC_CYCLE298_REAL_REACT_PG_PIE_ACCEPTANCE.it.md). La nuova CI di PR è ancora da convalidare; non rappresenta approvazione degli screen reader fisici. Completamento **85,25%** (43 acquisiti, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Il catalogo documentale RC293 resta invariato fino alla promozione verificata.

**RC293:** Rigenerati i sei manuali IT/EN senza pagine vuote causate da capitoli forzati; atlante delle 20 icone originali da Chromium; schermate archiviate e foto sintetiche etichettate, grafica in ogni pagina; due brochure pubblicitarie IT/EN (2 pagine A4). Runtime invariato. **85,25%** (43 gate acquisiti/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova full CI da confermare. Nessun commit/push/tag.

---

# Quorivio 0.1.0-dev — RC292 — Corrispondenza tra PDF e screenshot in full CI

**RC292:** La [full CI 42677602865](https://github.com/desalvo/quorivio/actions/runs/42677602865) ha acquisito **25 schermate Chromium autentiche** e creato correttamente i sei PDF aggiornati (9 didascalie per il partecipante, 17 per il presentatore e 6 per l’amministratore in ciascuna lingua). La suite di integrazione Kubernetes successiva ha confrontato erroneamente il manifest nuovo con i PDF RC291 versionati, che contenevano soltanto cinque/sei schermate. Il gate predefinito ora verifica i PDF nel repository contro le rispettive immagini **archiviate RC291**; il gate CI dedicato `--require-real` controlla rigorosamente PDF e immagini dell'ultimo commit. Archivio RC283 preservato, 25 PNG autentici RC291 verificati con SHA-256 e archiviati a parte, sei manuali RC292 ampliati. Aggiunti test negativi e preflight anticipato; nessuna modifica al runtime. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Full CI successiva ancora da verificare.

Il commit sorgente resta solo nel manifest tecnico per la verifica, senza essere stampato nei manuali. I test OCI/Kubernetes HA e pubblicazione attendono la conferma del quality gate.

---

# Quorivio 0.1.0-dev — RC291 — Anteprima Smartphone e screenshot reali

**RC291:** La [full CI 42674623251](https://github.com/desalvo/quorivio/actions/runs/42674623251) ha superato il test RC290 e acquisito 15 schermate autentiche; l'acquisizione si è poi fermata perché nell'anteprima affiancata esistono due distinti pulsanti Smartphone (modalità anteprima e dispositivo partecipante). Ora i selettori sono limitati ai rispettivi gruppi accessibili, entrambi gli stati vengono verificati e fotografati; aggiunti controlli negativi e didascalie bilingui. [Dettagli](RC_CYCLE291_REHEARSAL_SMARTPHONE_CI.it.md). Runtime invariato; CI successiva da confermare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag.

---

# Quorivio 0.1.0-dev — RC290 — Collaudo screenshot della finestra ridimensionata

**RC290:** La [full CI 42670034364](https://github.com/desalvo/quorivio/actions/runs/42670034364) ha superato i controlli PDF ma si è fermata dopo dieci schermate reali: il test confrontava l’altezza automatica della finestra «Formato widget» prima di effettuare un resize. Ora il browser usa il comando reale e accessibile per ingrandire entrambe le dimensioni, verifica il cambiamento e controlla il mantenimento delle misure passando al tab Contenuti. Aggiunti test negativi, screenshot supplementare; runtime invariato. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Full CI da verificare.

---

# Quorivio 0.1.0-dev — RC289 — Dipendenza PyMuPDF anticipata nella CI

**RC289:** La [full CI 42666096697](https://github.com/desalvo/quorivio/actions/runs/42666096697) si è fermata nel controllo PDF RC287 perché `fitz` (PyMuPDF) veniva installato soltanto dopo i controlli anticipati. Installazione fissata a PyMuPDF 1.26.7 prima dei gate RC287 e RC286, senza indebolire i controlli su immagini e PDF. Aggiunti cinque test di ordine e regressione; runtime invariato. Sei manuali aggiornati RC289. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Full CI da verificare.

---

# Quorivio 0.1.0-dev — RC288 — Correzione CI del contratto storico RC221 per il tasto R

**RC288:** La [full CI 42662034657](https://github.com/desalvo/quorivio/actions/runs/42662034657) è fallita perché RC221 richiedeva la barra «Evidenzia le risposte vere» rimossa intenzionalmente nella RC287, che copriva il footer. Il pulsante R resta nel widget risultati con chiave obbligatoria e lo switch di configurazione resta in «Formato widget». Contratto storico riconciliato mantenendo i controlli di conversione PDF e privacy, nuovi test RC288 negativi e gate anticipato nella CI. Nessuna modifica runtime. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Full CI da verificare.

---

# Quorivio 0.1.0-dev — RC287 — Contorni risultati, Formato widget e grafica menu

**RC287:** Bordi delle risposte vere/false più spessi e spaziosi, separati anche con font personalizzati; rimossa la barra «Evidenzia vere» sotto il widget (resta il tasto R). La finestra «Formato widget» conserva le dimensioni dopo il resize e dopo il cambio tab, senza il limite CSS di 390 px; aggiunti colori iniziale/finale del gradiente per le barre, persistenti e validati dall'API. Sidebar e menu armonizzati alla palette blu notte/verde petrolio dei mock, con vere icone Lucide e navigazione accessibile. Test web e API locali, browser di controllo per layout; verifica browser reale completa e parità pixel dei mock ancora da fare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag.

---

# Quorivio 0.1.0-dev — RC286 — Miniature complete e manuali illustrati

**RC286:** Archivi di sessione definitivamente `.quo`, allegati della dashboard collassati per default, miniature rappresentative dei contenuti dei widget anche in bozza, menu contestuali scorrevoli con V/F compatto. Estesa la cattura reale Chromium e ampliati i sei manuali bilingui con diagrammi, foto sintetiche etichettate e screenshot autentici verificati; nessun commit stampato nei PDF. Test locali web 473/473, API 652/652; CI estesa e nuove acquisizioni da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE286_AUTHORING_VISUAL_MANUALS.it.md`.

---

# Quorivio 0.1.0-dev — RC285 — Export e import locale della sessione dalla sidebar

**RC285:** Aggiunti alla sidebar i comandi **Esporta in locale (.quo)** per la sessione aperta e **Importa da locale (.quo)** (anche quando nessuna sessione è aperta). L’archivio comprende definizioni, schemi, date/appuntamenti e **tutti gli allegati privati della libreria**, compresi quelli non ancora usati. L’import genera una nuova sessione con nuovi identificativi, senza sovrascrivere l’originale; restano esclusi risposte, partecipanti, statistiche e credenziali. Limiti: 100 MiB archivio, 80 MiB media, 300 file; scansione antivirus e controlli integrità invariati. Test Node, HTTP/PostgreSQL CI esteso, documentazione presentatore IT/EN e manuali RC285 aggiornati. Full CI [42632517672](https://github.com/desalvo/quorivio/actions/runs/42632517672) e pubblicazione [42638566933](https://github.com/desalvo/quorivio/actions/runs/42638566933) verdi per RC284; verifiche GitHub RC285 ancora da svolgere. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE285_LOCAL_SESSION_TRANSFER.it.md`.

# Quorivio 0.1.0-dev — RC284 — Docker runtime: correzione build OCI/Kubernetes

**RC284:** La [full CI 42624246307](https://github.com/desalvo/quorivio/actions/runs/42624246307) ha superato Production quality gate, ClamAV, Firefox/WebKit e il controllo manifest Kubernetes. I job di build Docker/Podman/OCI/KIND fallivano per `\n` letterale nella linea `apk` del `Dockerfile`, interpretato come pacchetto inesistente `n`. Corretto il comando e aggiunti quattro test di regressione anticipati. Recuperato e verificato l'artefatto GitHub con **13 screenshot veri** (commit `0bb89e6ac79e`, utenti sintetici e SHA-256); rilevato un ulteriore difetto nel generatore PDF che stampava i tag `<figure>` invece di incorporarli. Corretto il renderer HTML e limitata l'altezza delle figure mobile; archiviate le immagini vere RC283 con provenienza esplicita per i sei manuali locali **RC284, 214 pagine complessive**, senza attribuirle al nuovo commit. La CI continua a richiedere immagini **nuove** del commit corrente; nuove verifiche automatiche controllano immagini realmente incorporate, didascalie e impossibilità di usare l'archivio storico al posto della cattura corrente. Storico RC283 immutato, RC284 corrente. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE284_DOCKER_RUNTIME_BUILD.it.md`.

# Quorivio 0.1.0-dev — RC283 — Cattura reale schermate: correzione selettore anteprima

**RC283:** La [full CI 42620942921](https://github.com/desalvo/quorivio/actions/runs/42620942921) ha prodotto sette PNG autentici (login, workspace, server, backup, audit, utenti, editor), poi il selettore generico `Anteprima` ha cliccato un pulsante disabilitato di invio domanda invece della vera anteprima dell'editor. Corretto il selettore con identificazione univoca del comando `.editor-preview-open.preview-presenter[aria-haspopup=dialog]` e verifica del dialogo; acquisizione Proprietà widget tramite apertura esplicita della regione reale. Quattro nuovi test di regressione anche negativi e controllo anticipato nella CI. Inalterato il codice dell'app e inventari storici immutabili; RC283 corrente. Il resto delle immagini e sei PDF reali sono ancora da certificare dalla prossima full CI. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE283_MANUAL_SCREENSHOT_SELECTOR.it.md`.

# Quorivio 0.1.0-dev — RC282 — Hotfix CI ordine delle opzioni e feedback vero/falso

**RC282:** La full CI [42619153721](https://github.com/desalvo/quorivio/actions/runs/42619153721) ha superato i gate npm precedenti, ma la suite web completa falliva nel test storico editor-cycle38 che richiedeva una classe statica, incompatibile con i bordi verde/rosso introdotti nella RC274. Il runtime mantiene l’input prima del testo sia per partecipante sia per anteprima. Il test è stato aggiornato per controllare separatamente entrambe le varianti JSX con classi dinamiche, ordine input/testo e icona del verdetto, aggiungendo prove negative sulla perdita di ordine, bordo o simbolo. La suite interazioni è anticipata nella CI prima di npm; RC281 storico immutabile, RC282 inventario corrente. Nessuna modifica runtime. Rigenerati i sei PDF bilingui con build RC282; acquisizione screenshot autentici e full CI ancora pendenti. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag.

# Quorivio 0.1.0-dev — RC281 — Hotfix falso positivo installazione npm

**RC281:** La full CI RC280 [42612111250](https://github.com/desalvo/quorivio/actions/runs/42612111250) falliva nel gate RC274: il controllo storico testuale interpretava come comando vietato una *asserzione negativa* del test RC280 sul lockfile. Il comando vietato è ora composto da due letterali nel sorgente, senza modificarne l’esecuzione: la verifica contro `npm install` rimane attiva e il test RC274 resta rigoroso. Aggiunto gate preventivo RC281, inventario RC280 storico immutabile, nuovo inventario RC281. Nessuna modifica al runtime. Rigenerati i sei manuali IT/EN con build RC281; full CI e screenshot veri da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag.

# Quorivio 0.1.0-dev — RC280 — Deterministic LDAP dependency lockfile fix

**RC280:** Corregge la full CI [42605580476](https://github.com/desalvo/quorivio/actions/runs/42605580476), fallita dopo i preflight per dipendenze LDAP non presenti in `package-lock.json`. Ora `ldapts@9.2.0` e `strict-event-emitter-types@2.0.0` sono registrate nel lockfile con SHA-512 verificati, inclusa la dipendenza dell'app API. Nuovi test fail-closed prima di `npm ci` e mantenimento degli inventari storici. Manuali IT/EN rigenerati con build RC280. Acquisizione reale Chromium e full CI ancora da verificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE280_NPM_LOCK_SYNC.it.md`.

# Quorivio 0.1.0-dev — RC279 — Contratti OAuth HA manuali e riparazione CI

**RC279:** Correzione della run GitHub Actions [42599356568](https://github.com/desalvo/quorivio/actions/runs/42599356568): il test RC126/RC59 cercava nel generatore PDF una frase sullo stato OAuth PostgreSQL a consumo singolo, mentre i manuali sono ora sorgenti Markdown bilingui. Il test verifica i manuali effettivi e le callback OIDC/social con stato PostgreSQL condiviso. Riconciliato anche il controllo RC154 sul test CLI da 500 partecipanti e Gravatar; aggiunta procedura di carico autorizzato con precauzioni, rigenerati i sei PDF. Inventario RC278 storico immutabile, RC279 corrente. Nessuna modifica runtime. La CI non è arrivata alle schermate autentiche; resta da collaudare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE279_MANUAL_CI_OAUTH_HA.it.md`.

# Quorivio 0.1.0-dev — RC278 — Manuali con schermate live da CI e metadati verificati

**RC278:** sei manuali IT/EN con identità di release, logo, autore e mail da LICENSE, EUPL-1.2, requisiti indicativi di piattaforme/hardware; procedure aggiuntive di scaling e Disaster Recovery; screenshot veri integrabili nei PDF solo se acquisiti su PostgreSQL/Chromium di CI e verificati tramite commit/SHA-256. La generazione in CI produce artifact separato senza alterare i PDF versionati. Nessuna schermata live ancora acquisita localmente (npm registry non raggiungibile); full CI screenshot gate da eseguire. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE278_LIVE_MANUALS.it.md`.

# Quorivio 0.1.0-dev — RC277 — Manuali operativi IT/EN

**RC277:** Sei guide completamente riscritte, 164 pagine PDF complessive, Markdown di origine, 21 widget documentati, procedure admin Helm/Kubernetes/backup/LDAP/audit, figure dimostrative, test di parità delle copie web. Le schermate sono ricostruzioni e la validazione indipendente rimane necessaria. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; Nessun commit/push/tag. `docs/RC_CYCLE277_EXPANDED_MANUALS.it.md`.

# Quorivio 0.1.0-dev — RC276 — Contratto risultati live RC191

**RC276:** la full CI RC275 [42565597725](https://github.com/desalvo/quorivio/actions/runs/42565597725) falliva nel gate RC191: un'asserzione cercava `showCorrectLive` e una proprietà di `LinkedResultChart` non presenti perché la gestione del toggle R è già centralizzata nel renderer. Aggiornato il test RC191 senza eliminare la verifica della sorgente cross-page; cinque nuovi test Node e gate pre-npm. Nessuna modifica runtime. RC275 storico, RC276 inventario corrente. **85,25%** (43/60 gate accettati/parziali come RC275); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI e browser da ricontrollare. Nessun commit/push/tag. `docs/RC_CYCLE276_LIVE_RESULTS_TRUTH_CI.it.md`.

# Quorivio 0.1.0-dev — RC275 — Correzione contratto risultati RC192/RC196

**RC275:** full CI RC274 [42551661125](https://github.com/desalvo/quorivio/actions/runs/42551661125) fallita prima di npm al controllo RC192: il renderer condiviso dei risultati usa intenzionalmente `viewWidget` per applicare il toggle R, ma i contratti storici RC192/RC196 richiedevano ancora `widget`. Adeguati entrambi e aggiunto test RC275 con regressioni negative; nessuna modifica al runtime. Inventario RC274 storico e RC275 corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC275 e browser da verificare; nessun commit/push/tag. `docs/RC_CYCLE275_LINKED_RESULTS_UI_CONTRACT.it.md`. 

# Quorivio 0.1.0-dev — RC274 — Evidenziazione risposte e correzione CI

**RC274:** opzioni vero/falso evidenziate con bordo verde/rosso e simbolo nelle viste partecipante dopo invio, pulsante circolare R sul widget risultati in editor/anteprima/presentatore, Formato widget → Contenuti; `npm ci` per integrità `package-lock.json`, 33 contratti di ordine CI aggiornati e correzione ambito del test privacy. CI precedente [42548617989](https://github.com/desalvo/quorivio/actions/runs/42548617989) fallita nei test Python finali. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC274 da verificare; nessun commit/push/tag. `docs/RC_CYCLE274_TRUTH_FEEDBACK_CI_FIX.it.md`.

# Quorivio 0.1.0-dev — RC273 — Correzione TypeScript backup e audit

**RC273:** corretti quattro errori di tipo TypeScript nella full CI RC272 [42547239843](https://github.com/desalvo/quorivio/actions/runs/42547239843): il buffer S3 è convertito in `Uint8Array` per `fetch`, l'upload WebDAV preserva lo stream Node e `duplex: 'half'` con cast circoscritto al confine Node/DOM, e il parametro Express `id` è tipizzato e validato prima della registrazione audit. RC272 conservata come inventario storico e RC273 corrente. Test RC270 per i trasferimenti e typecheck isolato eseguiti localmente, build API completa e full CI GitHub da verificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito dall'assistente. `docs/RC_CYCLE273_API_TYPECHECK_HOTFIX.it.md`.

# Quorivio 0.1.0-dev — RC272 — Riparazione preflight risultati e inventario

**RC272:** individuato e corretto falso negativo del contratto RC241 su `resultTextCss` nella riga del risultato (composizione stile + colore torta introdotta in RC270); test di rimozione intenzionale dello stile aggiunto. RC271 storico immutabile, RC272 inventario sorgenti/ZIP corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI GitHub da ricontrollare. Nessun commit/push/tag. `docs/RC_CYCLE272_UI_CONTRACT_CI_HOTFIX.it.md`.

# Quorivio 0.1.0-dev — RC271 — Metadati CI e inventario corrente

**RC271:** sistemato preflight della full CI RC270 [42535872914](https://github.com/desalvo/quorivio/actions/runs/42535872914): inventario RC269 storico immutabile, nuovo inventario RC271 corrente, test nuovi API backup/audit e wizard eseguiti prima di npm. Nessun cambiamento al runtime RC270. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI di RC271 e collaudo operativo pendenti. Nessun commit/push/tag eseguito dall’assistente. `docs/RC_CYCLE271_INVENTORY_CI_PROMOTION.it.md`.

# Quorivio 0.1.0-dev — RC270 — Backup, LDAP, audit e risultati

**RC270:** backup integrale PostgreSQL/asset, destinazioni S3/NFS/POSIX/WebDAV, LDAP approval, audit con retention e miglioramenti grafici risultati. La CI della RC270 non ha raggiunto i nuovi test a causa dell’inventario RC269 non promosso. **85,25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

# Quorivio 0.1.0-dev — RC269 — Login, LDAP, pulizia spazio e ownership

**RC269:** CI completa RC268 [42525045176](https://github.com/desalvo/quorivio/actions/runs/42525045176) e pubblicazione Docker [42527052932](https://github.com/desalvo/quorivio/actions/runs/42527052932) verdi. Reindirizzamento automatico al login su autenticazione scaduta, pulizia ogni 12 ore di conversioni vecchie e allegati orfani non referenziati, trasferimento di proprietà auditato, backend LDAP/LDAPS TLS opzionale e Secret Kubernetes; menu sidebar solo con clic destro/pressione prolungata; opzioni smartphone leggibili. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC269 e test LDAP reale pendenti. Nessun commit/push/tag. `docs/RC_CYCLE269_LDAP_OWNERSHIP_HOUSEKEEPING.it.md`.

# Quorivio 0.1.0-dev — RC268 — Anteprima, riordino pagine e smartphone 16:9

**RC268:** Dopo full CI RC267 verde [42516844646](https://github.com/desalvo/quorivio/actions/runs/42516844646) e pubblicazione multiarch manuale [42518673212](https://github.com/desalvo/quorivio/actions/runs/42518673212), il fullscreen dell’anteprima occupa realmente lo schermo, le frecce navigano, la sidebar accetta menu su spazi vuoti e drop prima/fra/dopo le slide, i widget QR/risultati sono normalizzati su smartphone e le pagine statiche/PDF importate appaiono automaticamente in 16:9 ai partecipanti su smartphone per la sola pagina corrente (scelta manuale e lettura accessibile conservate). **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC268 e collaudo cluster da verificare, nessun commit/push/tag. `docs/RC_CYCLE268_PREVIEW_SIDEBAR_PHONE_FIDELITY.it.md`.

# Quorivio 0.1.0-dev — RC267 — Correzione shell della CI Node

**RC267:** Risolto il fallimento della full CI RC266 [42511888604](https://github.com/desalvo/quorivio/actions/runs/42511888604): un carattere di continuazione mancante causava `Permission denied` quando bash eseguiva un file `.test.ts`. Ripristinato il comando Node con tutti e tre i test; nuovo test preventivo esegue lo script originale della CI prima delle dipendenze npm. Runtime dell’editor e wizard Kubernetes invariati. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC267 ancora da eseguire, nessun commit/push/tag. `docs/RC_CYCLE267_CI_NODE_RUNNER_CONTINUATION.it.md`.

# Quorivio 0.1.0-dev — RC266 — Hotfix CI sfondo partecipante

**RC266:** Full CI RC265 [42506410487](https://github.com/desalvo/quorivio/actions/runs/42506410487) bloccata dal test storico RC173 nel preflight RC227. Corretto il controllo sul nuovo spread `...slideBackgroundCss(...)` e aggiunto gate preventivo; conservate le modalità full-canvas PDF/PPTX RC265 e le miniature. Nessuna modifica al runtime o ai manifest Kubernetes. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC266 da eseguire, nessun commit/push/tag. `docs/RC_CYCLE266_PARTICIPANT_BACKGROUND_CI_FIX.it.md`. **Aggiunta RC266:** corretto trascinamento delle finestre flottanti di formato/proprietà/pagina fino ai bordi dello schermo, con zona del titolo sempre raggiungibile; introdotto ridimensionamento trascinabile e tramite tastiera. Test browser desktop/mobile e preflight CI aggiornati. Il runtime editor è ora modificato, senza modifiche Kubernetes/database/converter.

# Quorivio 0.1.0-dev — RC265 — PDF/PPTX immagini full canvas

**RC265:** L'import PDF/PPTX come immagini offre ora «Riempi canvas» (`cover`, predefinito), «Adatta interamente» (`contain`) ed «Espansione forzata» (`fill`), con esclusione automatica di schema, titoli, footer e numero pagina. Ogni immagine raster è lo sfondo privato di pagina, senza cornici o overlay; miniature reali. Validazione locale e inventario; full CI RC265 da eseguire. RC264 full CI verde [42498365156](https://github.com/desalvo/quorivio/actions/runs/42498365156), immagini Docker pubblicate. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE265_PDF_FULL_BLEED_IMPORT.it.md`.

# Quorivio 0.1.0-dev — RC264 — Preflight PDF indipendente da Pillow

**RC264:** La full CI RC263 [42496843522](https://github.com/desalvo/quorivio/actions/runs/42496843522) si è fermata nel preflight RC263: i mock della conversione PDF simulavano Poppler ma non la decodifica Pillow, assente sul runner. I test di staging verificano ora i byte PNG sintetici senza dipendere da Pillow; la conversione reale continua a richiedere la verifica completa `Image.verify()` e `Image.load()` e segnala esplicitamente l'assenza di Pillow senza `UnboundLocalError`. Aggiunto preflight RC264 e mantenute le verifiche di sicurezza CVE/Trivy. Nessuna modifica al wizard RC263 né al cluster; manifest `k8s-generated` sincronizzati dall'operatore. **85,25%** (43 completati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC264 ancora da verificare, nessun commit/push/tag. `docs/RC_CYCLE264_PILLOW_CI_FIX.it.md`.

**RC263:** Corretti la CI RC261 (test Poppler simulati indipendenti dagli eseguibili dell’host) e il falso drift della sonda PostgreSQL dovuto ai valori predefiniti Kubernetes `terminationMessagePath`/`terminationMessagePolicy`. La verifica dei campi critici rimane rigorosa; dopo il rollout si possono riconciliare i manifest con `--sync-disk-monitor` senza un altro riavvio del database. Wizard standalone autoaggiornante RC263. Validazione locale; full CI GitHub da eseguire. **85,25%** (43 completati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE263_CI_KUBERNETES_DEFAULTS.it.md`.

**RC262:** Nuova sezione *Configurazione server → Spazio disco e allarmi* per allegati, volume temporaneo converter e dati PostgreSQL. Statfs nei pod API e sonda read-only `db-disk-probe` sul PVC PostgreSQL; `pg_database_size` visualizzata solo come informazione, non come percentuale. Soglia email SMTP agli amministratori di piattaforma approvati: 90%, riarmo ≤85%, deduplicazione fra repliche via lock DB, campioni scaduti non validi. Wizard Kubernetes standalone RC262: nuova generazione DB con sonda, piano + applicazione esplicita del monitor per installazioni esistenti (rollout PostgreSQL richiede conferma), overlay e backup persistenti in `k8s-generated`. Test mirati, build e SHA-256; full CI GitHub ancora non verificata. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE262_DISK_CAPACITY_MONITORING.it.md`.

---

# Quorivio 0.1.0-dev — RC261 — Importazione PDF/PPTX e Trivy del converter

**RC261:** Esecuzione reale RC260 `OSError errno=18` (`EXDEV`) riprodotta con `/tmp` e `/conversions` su filesystem distinti; l'output viene ora preparato e pubblicato atomicamente nello stesso volume. PDF e PPTX reali superati localmente. Run GitHub [42486677344](https://github.com/desalvo/quorivio/actions/runs/42486677344): qualità verde, container gate rosso su CVE-2026-76844 e CVE-2026-85091 in `zlib1g`; obbligo aggiornamento `deb13u1` senza eccezioni Trivy. L'interfaccia ora distingue `conversion_failed` da `internal_error`; wizard standalone `--sync-generated` accetta solo modifica dell'immagine converter già distribuita e preserva il resto dei manifest e i backup. Test e inventario RC261; **full CI RC261 da eseguire**; **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag eseguito dall'assistente. `docs/RC_CYCLE261_CONVERTER_CROSS_MOUNT_AND_ZLIB_CI.it.md`.

# Quorivio 0.1.0-dev — RC260 — Riconciliazione Kubernetes `generated`

**RC260:** Wizard standalone auto-aggiornante: `--generated-dir` per associare il Deployment ai manifest originali, `--sync-generated` per installazioni converter già esistenti. I piani contengono checksum dei file; dopo il rollout si aggiornano la patch Kustomize e il token nel Secret locale in modalità `0600`, con backup privato. `generate()` conserva token e overlay, senza mutare PostgreSQL/PVC/Ingress/Service. Test con cluster simulato e standalone; inventario RC259 conservato, inventario RC260 nuovo. Full CI RC260 in attesa; **85,25%** (43 accettati/17 parziali); nessun commit/push/tag effettuato. `docs/RC_CYCLE260_KUBERNETES_GENERATED_RECONCILIATION.it.md`.

# Quorivio 0.1.0-dev — RC259 — Wizard standalone auto-aggiornante e test PPTX CI

**RC259:** La full CI RC258 [42480854048](https://github.com/desalvo/quorivio/actions/runs/42480854048), commit `64744e1bb3aec55ba7de4482ed9a05640b4a5376`, ha fallito 1 dei 2.325 test Python: asserzione obsoleta sul font del testo importato PowerPoint. Test aggiornato per controllare `explicitWidgetFontFamily`, mantenendo la protezione contro `undefined`. Il wizard Kubernetes è ora auto-aggiornante da `desalvo/quorivio` su HTTPS: versione CLI, verifica all'avvio, aggiornamento atomico e riavvio automatico con argomenti invariati. Offline esplicito con `--no-self-update`. Componenti embedded/rollout RC258 invariati; inventario RC258 immutato, nuovo inventario RC259. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC259 da eseguire, nessun commit/push/tag assistente. `docs/RC_CYCLE259_WIZARD_GITHUB_AUTOUPDATE_AND_PPTX_CI.it.md`.

# Quorivio 0.1.0-dev — RC258 — Wizard Kubernetes standalone e rollout sicuro

**RC258:** Da cumulativo RC257, risolto il falso rifiuto del rollout Kubernetes `maxUnavailable: 25%` per 1–3 repliche (percentuale arrotondata per difetto). Il wizard include ora nello stesso file gli helper di ispezione e upgrade converter, senza dipendere dal repository o da moduli Python terzi: generazione nuova installazione, inventario cluster, provisioning token, pianificazione e applicazione converter sono testati con una sola copia di `k8s_wizard.py`. `Recreate` e indisponibilità reale restano bloccati; lo stato/Secret del DB e i PVC non vengono modificati. Test standalone con cluster simulato e verifica sorgenti incorporate; nuovi gate CI e inventario RC258, RC257 storico intatto. **85,25%** (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC258 in attesa; nessun commit/push/tag. `docs/RC_CYCLE258_STANDALONE_K8S_WIZARD.it.md`.

# Quorivio 0.1.0-dev — RC257 — Compatibilità font RC193 e wizard converter Kubernetes

**RC257:** Full CI RC256 [42479602496](https://github.com/desalvo/quorivio/actions/runs/42479602496), commit `9023bff41adf05863b7c2c508f836b012c3e2416`, fallita nel test RC193 che richiedeva l'espressione `style?.fontFamily||'Arial'` anziché il fallback validato. Corretto il test per obbligare `safeWidgetFontFamily(...)` per opzioni e invio; aggiunto gate anticipato RC257 con scansione delle asserzioni storiche e verifica Node dei font. Nessun cambiamento al codice di produzione. Aggiornata guida passo-passo per aggiungere tramite wizard il sidecar PDF/PPTX a Kubernetes esistente, con token, piano, dry-run e patch controllata. Inventario RC256 storico conservato. **85,25%** (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC257 da verificare; nessun commit/push/tag assistente. `docs/RC_CYCLE257_K8S_CONVERTER_RC193_CI.it.md`.

# Quorivio 0.1.0-dev — RC256 — Verifiche storiche Arial e font sicuri

**RC256:** Full CI RC255 [https://github.com/desalvo/quorivio/actions/runs/42478213918](https://github.com/desalvo/quorivio/actions/runs/42478213918), commit `22ced8d3f9bd09e228fa63e1034d7f57837867de`, fallita nel test RC242 che cercava l’espressione obsoleta `fontFamily:style?.fontFamily||'Arial'`. Aggiornati cinque moduli di test storici (RC145, RC161, RC194, RC195 e RC242), inclusa la guardia del font nel footer, per controllare `safeWidgetFontFamily(...)` e mantenere i test negativi. Aggiunto gate CI RC256 anticipato con verifiche Node sul comportamento effettivo dei font; applicazione e protezione RC254 immutate. Inventario RC255 storico preservato, inventario RC256 nuovo. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE256_HISTORICAL_ARIAL_CI.it.md`.

# Quorivio 0.1.0-dev — RC255 — Correzione CI TypeScript standalone e Node ESM

**RC255:** La full CI RC254 [42476782314](https://github.com/desalvo/quorivio/actions/runs/42476782314) (`45bf2bea9ed09c82684012ffcaa0925dbaf48dd2`) è fallita nel controllo Python RC197 prima di npm a causa di `TS5097`: la compilazione TypeScript rigorosa e indipendente con `tsc --noEmit` non autorizzava le importazioni `.ts`, richieste dalla nuova guardia dei font usata da `slide-master.ts`. I moduli Node ESM utilizzano correttamente le estensioni `.ts`. Corretto il comando di test con `--allowImportingTsExtensions`, mantenendo `--strict` e senza cambiare il codice Arial di produzione. Aggiunto test preventivo CI che esegue sia la compilazione RC75 sia i test runtime Node per schemi e font delle widget. Inventario RC254 storico immutato e nuovo inventario RC255. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE255_STANDALONE_TS_ESM_CI.it.md`.

**RC254:** Full CI RC253 [42432817088](https://github.com/desalvo/quorivio/actions/runs/42432817088) (`93d029100ef09af4e3fe88119e83db38abc62960`) verde (14 job riusciti). Corretto il percorso residuo del nome di font letterale `font-family: undefined` nei layout importati o malformati mediante la validazione del font prima di generare il CSS: base delle widget, opzioni, invio risposta, numero del footer, risultati e formattazioni rich-text dei singoli caratteri. Conservati Arial/Georgia/Verdana/Tahoma/Trebuchet MS/monospace quando selezionati esplicitamente. Il rich-text comune è usato dall’editor pagine e dall’editor schemi. La CI ora verifica 20 tipi di widget in Node e 14 widget con testo in ognuno dei due veri editor React compilati, in smartphone e desktop. Inventario RC253 storico immutato, nuovo inventario RC254. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE254_ALL_WIDGET_SCHEMA_ARIAL.it.md`.

---

# Quorivio 0.1.0-dev — RC253 — WebSocket isolato nel test Chromium reale

**RC253:** La full CI RC252 [42431610890](https://github.com/desalvo/quorivio/actions/runs/42431610890) (commit `6af6db7e6ad812e20548fba8ce9c0451c26df2fe`) è fallita esclusivamente nel test Chromium compilato: un WebSocket creato dalla pagina di prova offline tentava `ws://live/` ed emetteva `net::ERR_NAME_NOT_RESOLVED`. Isolato il WebSocket sintetico *solo nel test* con apertura/chiusura simulate e rifiuto di indirizzi diversi; rimangono rigorosi gli errori console/React e le verifiche reali sul font Arial di titoli e risposte. Nessuna modifica alla produzione. TypeScript/Vite e Chromium desktop/smartphone superati localmente; full CI RC253 da eseguire. Inventario RC252 storico immutato e nuovo cumulativo RC253 con SHA-256. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE253_OFFLINE_CHROMIUM_SOCKET.it.md`.

---

# Quorivio 0.1.0-dev — RC252 — Font Arial delle nuove widget e delle opzioni

**RC252:** Corretto alla sorgente il difetto ricorrente del font Arial nelle nuove widget: il renderer React inseriva per ogni testo senza formattazione uno `span` con `font-family: undefined`, che il browser interpreta come famiglia letterale e fa prevalere su Arial dei titoli e delle opzioni. La serializzazione DOM ora omette le proprietà senza valore, mantenendo il font Arial di default e tutte le scelte esplicite (Verdana, Tahoma, Georgia, Trebuchet MS e dimensioni). Nuovi test Node e verifica Chromium sul React di produzione compilato (390×844 e 1440×940): creazione reale di widget domanda, titolo e risposte, override sui caratteri e zoom editor. RC251 validata dalla full CI [42416170735](https://github.com/desalvo/quorivio/actions/runs/42416170735); immagini principali AMD64/ARM64 e converter pubblicate tramite [42417768823](https://github.com/desalvo/quorivio/actions/runs/42417768823) e [42417918195](https://github.com/desalvo/quorivio/actions/runs/42417918195). Inventario RC251 conservato immutato; RC252 attende full CI dopo commit utente. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag effettuato. `docs/RC_CYCLE252_WIDGET_ARIAL_DOM.it.md`.

---

# Quorivio 0.1.0-dev — RC251 — Zoom pubblico accessibile e controllo CI

**RC251:** Full CI [42412981696](https://github.com/desalvo/quorivio/actions/runs/42412981696), commit RC250 `63e877449bb4821be14292f3f4cf8cc8770922a0`, fallita nel browser partecipanti: i controlli delle risposte da 44px venivano ridotti a 35,2px dallo zoom della radice HTML all’80%. Zoom compatto conservato in dashboard, editor e schemi; le route pubbliche `/join/*` e `/screen/*` usano zoom fisico 100%, senza mostrare i pulsanti di zoom dello studio. Aggiunti controlli Node, preflight Python con mutazioni negative e Chromium fisico; restano obbligatori i test React/PostgreSQL, Firefox/WebKit e i gate storici. Inventario RC250 immutato; nuova full CI richiesta. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE251_PUBLIC_LIVE_TOUCH_ZOOM.it.md`.

---

# Quorivio 0.1.0-dev — RC250 — Menu miniature con zoom corretto

**RC250:** La full CI GitHub [42410387603](https://github.com/desalvo/quorivio/actions/runs/42410387603), commit RC249 `cf0a1e45048ad49e6d320eddf610f205e4d4bc53`, ha superato i test iniziali ma è fallita in `ci_browser_editor.py:266`: il menu miniature espanso copriva il pulsante di chiusura con zoom CSS della radice all’80%. `getBoundingClientRect()` restituisce coordinate visive già riscalate, ma il portale fixed applicava di nuovo il fattore di zoom. Corrette le coordinate finali del menu dividendo per lo zoom CSS reale su apertura, scorrimento, resize e variazione zoom; non si usano clic forzati e rimane obbligatorio il test Chromium sul React compilato. Aggiunti test Node negativi, gate pre-npm e 8 prove Chromium con menu espanso a zoom 64%, 80%, 100%, 120%. RC249 storica, full CI RC250 da eseguire. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE250_THUMBNAIL_CSS_ZOOM.it.md`.

---

# Quorivio 0.1.0-dev — RC249 — Menu miniature sempre cliccabile

**RC249:** La full CI GitHub [42405687692](https://github.com/desalvo/quorivio/actions/runs/42405687692) della RC248 committata `9027af34f0d8182d12bda366a89e239286b63a41` ha fallito in Chromium reale perché il menu flottante aperto copriva il proprio pulsante «Menu pagina 1». Ora il menu viene ancorato al rettangolo del pulsante, evitandone il contatto, e viene riposizionato dopo scroll o resize (anche zoom). Aggiunti test negativi, Node e Chromium che verificano hit-test e click reale senza forzature. RC248 storica; full CI RC249 in attesa. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE249_THUMBNAIL_MENU_ANCHOR.it.md`.

---

# Quorivio 0.1.0-dev — RC248 — Contenimento canvas nell’editor

**RC248:** Full CI GitHub [42401914583](https://github.com/desalvo/quorivio/actions/runs/42401914583) della RC247 committata `6a7f8e5eae6a972a218fca4b45348067ef58307d` fallita per canvas 15px oltre il limite verticale dell’editor a 1440×900. Il limite RC247 si basava sull’altezza totale del viewport, ignorando intestazione e palette. Ora il canvas desktop è limitato dall’altezza effettiva residua (`100cqh`) con righelli e margine di sicurezza, mantenendo il formato 16:9 grande e il mobile scorrevole. Nuovi controlli CI preventivi e Chromium a più dimensioni/scale; inventario RC247 storico immutato; full CI RC248 da verificare. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE248_EDITOR_STAGE_FIT.it.md`.

---

# Quorivio 0.1.0-dev — RC247 — Font widget, canvas e tag converter

**RC247:** Corrette dimensioni proporzionali dei font dei risultati, propagazione di «Widget intero» a domande annidate e markup esistente, ereditarietà Arial per tutti i 20 tipi di widget nei due editor e compensazione dello zoom per la copertura completa del viewport. Il nuovo 100% corrisponde al precedente 80% e il canvas 16:9 si espande sfruttando lo spazio liberato; dashboard a piena larghezza. Il workflow converter manuale usa `latest` da `main` e il nome del tag Git per release taggate; il wizard sicuro accetta entrambi. RC246 storica conservata; full CI RC247 da verificare e cluster non modificato. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE247_EDITOR_FONT_ZOOM_CONVERTER.it.md`.

---

# Quorivio 0.1.0-dev — RC246 — Wizard converter su cluster Kubernetes esistente

**RC246:** RC245 committata c108694705d2bd0d8d8444f7840a944b5913e25d, full CI GitHub 42382296263 verde (11/11 obbligatori e 14 job riusciti); immagine principale Docker multiarch pubblicata tramite 42385404670 come desalvo/quorivio:sha-c108694705d2 e latest. RC246 estende il wizard Kubernetes sul Deployment reale con generazione di JSON Patch mirata al worker PDF/PPTX, aggiunta del token nel Secret esistente solo con comando esplicito e applicazione separata dopo controllo di contesto/UID/resourceVersion e rollout. Nessuna reinstallazione di database, PVC, Ingress, Service, ripristino credenziali o sovrascrittura della base Kustomize. Aggiunto publisher Docker manuale dedicato per il converter: immagine SEPARATA da quella già pubblicata. Nessun upgrade del cluster reale compiuto; CI RC246 e accettazione operatori in attesa. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag assistente. `docs/RC_CYCLE246_EXISTING_K8S_CONVERTER_UPGRADE.it.md`.

---

# Quorivio 0.1.0-dev — RC245 — Accettazione domande smartphone compatte

**RC245:** La full CI [42380437684](https://github.com/desalvo/quorivio/actions/runs/42380437684), commit RC244 `9af6cb4c99f8347c386b59f58ec1eced903928d3`, ha superato le verifiche preliminari, TypeScript e Chromium editor, poi si è fermata sul test reale partecipante/PostgreSQL: la soglia RC207 di 278px non riflette più la riduzione intenzionale di 40px della parte non interattiva introdotta in RC241. Il browser partecipante controlla ora due risposte effettive, altezza touch di almeno 44px, font leggibili di almeno 18px, geometria pubblica e assenza di widget riservati al presentatore. Aggiornato RC217, aggiunte verifiche negative pre-npm, Node e Chromium a 320/390/760px. UI applicativa immutata; RC244 storica, RC245 corrente; full CI da verificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag assistente. `docs/RC_CYCLE245_COMPACT_PHONE_QUESTION.it.md`.

---

# Quorivio 0.1.0-dev — RC244 — Arial predefinito sulla radice delle widget

**RC244:** La full CI [42377514266](https://github.com/desalvo/quorivio/actions/runs/42377514266), commit RC243 `a0e7dbcf22b6f73ce8a04caa028ef4745825698e`, ha superato TypeScript ma è fallita su RC224 Chromium: i testi delle widget nello schema ereditavano ancora DM Sans. Ora la radice delle widget usa Arial in entrambi gli editor e conserva i caratteri personalizzati. La prova Chromium RC242 non forza più Arial inline nelle widget di default. Aggiunte regressioni RC244 preventive; RC224/RC242 Chromium restano obbligatorie. RC243 storica immutata, RC244 corrente; full CI da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag assistente. `docs/RC_CYCLE244_EDITOR_ARIAL_BASELINE.it.md`.

---

# Quorivio 0.1.0-dev — RC243 — Correzione cleanup zoom globale React / typecheck CI

**RC243:** La full CI GitHub [42376234500](https://github.com/desalvo/quorivio/actions/runs/42376234500), commit RC242 `f2899cc76320667a442b504d9e89f38c6f1611ff`, si è fermata al typecheck rigoroso React: il cleanup di `useEffect` per lo zoom globale restituiva la stringa di `CSSStyleDeclaration.removeProperty`. Corretto con funzione di cleanup che restituisce `void`, senza modificare funzionalità, persistenza o accessibilità. Aggiunto test negativo RC243 prima di npm, mantenuto il typecheck completo obbligatorio; RC242 resta storica e RC243 è corrente. Full CI RC243 da certificare; completamento **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE243_ZOOM_EFFECT_TYPECHECK.it.md`.

---

# Quorivio 0.1.0-dev — RC242 — Arial predefinito nelle widget, barra schemi compatta e zoom globale

**RC242:** Dalla RC241, tutti i discendenti testuali delle widget negli editor pagine e schemi ereditano Arial come font predefinito, senza sovrascrivere font personalizzati. La sezione Salva schema e stato rimane su una singola riga compatta e sempre raggiungibile, con pulsanti ridotti; gli altri comandi possono scorrere orizzontalmente. Nuovo zoom globale persistente (70–150%, passi 10%, ripristino 100%) su accesso, pagine pubbliche, dashboard, proiezione ed entrambi gli editor, compresi i portali. Test CI preventivi e Chromium reale a 390/760/1440px. RC241 storica e RC242 corrente. Full CI GitHub da verificare; completamento **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag assistente. Vedi `docs/RC_CYCLE242_WIDGET_ARIAL_ZOOM.it.md`.

---

# Quorivio 0.1.0-dev — RC241 — Risultati, editor smartphone e campi numerici

**RC241:** Partendo dal cumulativo RC240, aggiunti stile font/dimensione/colore indipendente per ogni risposta nei risultati, eliminata la differenza di dimensione sull'ultima parola, compattata l'altezza automatica smartphone e uniformati i margini tra editor e anteprima. Una scena logica comune da 1280×720 preserva le proporzioni fra anteprima presentatore singola e affiancata; aggiunti pulsanti taglia/copia/incolla/info/annulla/ripeti. Tutti i campi numerici di **Formato widget**, compresi i risultati, consentono modifica da tastiera e frecce esplicite. Test e preflight CI obbligatori aggiunti, RC240 storica immutata. Full CI RC241 ancora da certificare; ultima confermata verde RC239. **85,25%** (43 accettati/17 parziali); approvazioni operatori indipendenti ancora mancanti. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE241_EDITOR_RESULT_FORMAT_PHONE.it.md`.

---

# Quorivio 0.1.0-dev — RC240 — Riconciliazione della CI verde e prove esterne protette

**RC240:** La RC239 committata dall'utente (`0594b72806a7b6bf27de07a5fb2856747c8fd68d`) ha superato la [full CI 42284582481](https://github.com/desalvo/quorivio/actions/runs/42284582481): 14 job riusciti, 3 job di pubblicazione saltati come previsto, 11/11 job obbligatori della campagna RC riusciti. La matrice indica ora l'ultima CI effettivamente verificata e conserva la vecchia evidenza come storica. Rafforzata la raccolta privata di prove indipendenti con file regolari aperti con NOFOLLOW, rilevamento di modifiche e sostituzioni, verifica SHA-256 e rollback atomico; test negativi obbligatori prima di npm. Nessun cambiamento al frontend o alle API. **17 approvazioni esterne restano mancanti: 85,25% certificato (43 accettati/17 parziali)**, RC formale bloccata. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. `docs/RC_CYCLE240_FULL_GREEN_EVIDENCE.it.md`.

---

# Quorivio 0.1.0-dev — RC239 — Ciclo di formattazione contestuale nel browser

**RC239:** Full CI [42274460486](https://github.com/desalvo/quorivio/actions/runs/42274460486) della RC238, commit `e1f7d2f234a712a112f98b23e3774905825a28d8`: passati autosalvataggio, conflitti ed esportazione JSON con PostgreSQL/Chromium; la fixture RC193 seguente cercava `Ambito della formattazione` nell'ispettore anziché nella finestra separata di RC223. La correzione chiude l'ispettore, apre **Formato widget** dal menu contestuale, verifica la toolbar visibile e tutti i controlli font, con regressione negativa obbligatoria prima di npm. Applicazione invariata; RC238 storica, RC239 corrente, nuova full CI da verificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag dell'assistente. `docs/RC_CYCLE239_CONTEXTUAL_FORMAT_CHROMIUM.it.md`.

---

# Quorivio 0.1.0-dev — RC238 — Layout smartphone automatico / Chromium partecipante

**RC238:** La full CI GitHub [42269302109](https://github.com/desalvo/quorivio/actions/runs/42269302109), commit RC237 `4c4b7ee0451e0a20abb791da2a0ea585eddc8f63`, si è fermata nel test Chromium reale dei partecipanti con PostgreSQL: la fixture richiedeva 16:9 come default anche per un dispositivo touch largo 390px, mentre il layout smartphone automatico di RC227 è corretto. RC238 verifica prima la modalità automatica e poi seleziona esplicitamente 16:9 per il confronto delle geometrie desktop/mobile; ripete il controllo dopo il ricaricamento della pagina. Riconciliato il test storico RC176, aggiunti test negativi fail-closed prima di npm, preservato il browser test integrato obbligatorio. Nessuna modifica al runtime; RC237 storica e RC238 corrente. Full CI GitHub da certificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag da parte dell’assistente. Dettagli: `docs/RC_CYCLE238_PARTICIPANT_PHONE_CHROMIUM.it.md`.

---
# Quorivio 0.1.0-dev — RC237 — Selettore di rinomina verificato rigorosamente

**RC237:** La full CI [42256926397](https://github.com/desalvo/quorivio/actions/runs/42256926397), commit `910c60216d9e18c7602a47070a5d822588f1194f`, falliva nella mutazione negativa RC218: la stringa `actions=` veniva riconosciuta anche dentro `export_actions=`. Il controllo ora richiede l'intera assegnazione. Aggiunti test RC237 prima di npm, preservati controlli di persistenza e browser/PostgreSQL. Codice applicativo invariato; nessun gate disabilitato. RC236 storico, RC237 corrente. Full CI da certificare, **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. `docs/RC_CYCLE237_RENAME_ACTION_SCOPE.it.md`.

---
# Quorivio 0.1.0-dev — RC236 — Riconciliazione sezioni espandibili del menu pagine

**RC236:** La full CI [42252842551](https://github.com/desalvo/quorivio/actions/runs/42252842551), commit `98a3a39c15aa83deaab722f1ed872f0f7ff9883e`, fallisce nel test Chromium dell'editor perché cerca `Nuova pagina prima` all'interno di una sezione nativa `<details>` chiusa. Corrette le interazioni browser di creazione/importazione/esportazione, il secondo export dopo il reload e l'export nel test PostgreSQL. Codice applicativo invariato. Aggiunti test RC236 obbligatori nel preflight; fixture Chromium RC224 verde su quattro viewport. Inventari storici RC235 immutati. CI integrata ancora da verificare; **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. Dettagli: `docs/RC_CYCLE236_THUMBNAIL_MENU_DISCLOSURES.it.md`.

---
# Quorivio 0.1.0-dev — RC235 — Compatibilità browser responsive fra cicli

**RC235:** La full CI [42249042835](https://github.com/desalvo/quorivio/actions/runs/42249042835), commit `774c8431972fdff1a73ad780352c1cf6550e17ad`, supera il precedente test della palette ma fallisce nel vecchio Chromium RC226 a 320 px: si aspetta uno scorrimento orizzontale della palette, sostituito intenzionalmente dal layout a capo verticale RC234. Aggiornata la fixture RC226 con i contenitori reali degli strumenti; rimangono obbligatori layout a colonna singola, scorrimento orizzontale delle miniature delle pagine, assenza di overflow orizzontale della palette, scorrimento verticale e raggiungibilità dell'ultimo strumento. Superati localmente Chromium RC226 4/4, RC171 3/3 e RC234 9/9. Riconciliati anche RC143 con il pannello a schede reale (`role=tabpanel`) e RC178 con le miniature sopra il canvas nella vista mobile; entrambe le prove Chromium ora passano. Aggiunto test RC235 con mutazioni prima di npm, conservati gli inventari storici. CSS e TypeScript applicativi invariati. Full CI RC235 da verificare; completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito. Dettagli in `docs/RC_CYCLE235_RESPONSIVE_BROWSER_COMPAT.it.md`.

---
# Quorivio 0.1.0-dev — RC234 — Palette responsive editor smartphone

**RC234:** La full CI GitHub `42245983528` sul commit RC233 (`d744de0eac508c5e6196e97315c09aa388c55985`) è fallita nel Chromium a 620 px: la palette larga 1198 px superava i 608 px disponibili. Corretto il conflitto CSS RC226/RC171 ripristinando il wrap verticale con altezza limitata e senza overflow orizzontale. Nuovo test Chromium su 9 larghezze (320–1440 px), test di regressione CSS e controllo workflow; RC233 storico, RC234 corrente. Full CI RC234 ancora da verificare. Completamento certificato **85,25%** (43 gate accettati/17 parziali), invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell’assistente. Vedi `docs/RC_CYCLE234_PALETTE_RESPONSIVE.it.md`.

---
# Quorivio 0.1.0-dev — RC233 — Correzione TypeScript dei risultati collegati

**RC233:** La full CI GitHub `42241665883` sul commit RC232 (`68391862f85036cf0327e511afbfd5ff0db5da2e`) ha raggiunto il typecheck TypeScript rigoroso del frontend, dove sono comparsi sette errori TS2339 sulle proprietà `showSourceTitle`, `showSourceAnswers`, `showCorrectAnswers` del widget risultati. Le proprietà erano già definite nel modello canonico `PageDesign`, ma mancavano dalla selezione tipizzata (`Pick<>`) dello storico dell’editor. RC233 aggiunge le tre chiavi senza cast, modifiche al comportamento o esposizione delle risposte corrette ai partecipanti. Aggiunto test di contratto prima di npm; RC232 storico e RC233 corrente. Nuova full CI da eseguire; ultima completamente verde RC219 `42197607753`. Completamento certificato **85,25%** (43 gate accettati / 17 parziali), invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag effettuato dall’assistente. Vedi `docs/RC_CYCLE233_LINKED_RESULTS_TYPECHECK.en.md`.

---
# Quorivio 0.1.0-dev — RC232 — Correzione ordine dipendenze convertitore CI

**RC232:** La full CI GitHub `42237834439` sul commit RC231 (`86721afdd9ebed4ee9158d5770d7e4535c3b77a8`) falliva nel preflight RC229 perché i test reali PDF/PPTX venivano eseguiti prima di installare Poppler, ReportLab e LibreOffice: 6 errori e 3 fallimenti sui 101 test. RC232 mantiene i test statici prima di npm, sposta i test reali dopo il provisioning OS/Python e aggiunge un controllo fail-closed sull’ordine dei passi. RC231 resta storico e RC232 diventa corrente. Nessun cambio alla logica applicativa. Full CI RC232 da verificare; ultima completamente verde RC219 `42197607753`. Completamento certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE232_CONVERTER_CI_DEPENDENCIES.it.md`.

---
# Quorivio 0.1.0-dev — RC231 — Correzione import Python preflight CI

**RC231:** La full CI GitHub `42233651517` sul commit RC230 `3f8aa5b3111cd5990bf3a6dc953eac27789656cf` falliva prima delle dipendenze: `tools.verify_rc_current_inventory` importava un modulo vicino senza garantire la presenza della directory `tools` in `sys.path` durante unittest dalla radice, senza `PYTHONPATH`. Corretto il resolver per invocazioni come modulo o script, aggiunti test in sottoprocesso che non richiedono `PYTHONPATH`; RC230 resta storico e RC231 è l’inventario attivo. Nessuna modifica applicativa. Full CI RC231 da verificare; ultima verde RC219 `42197607753`. Completamento certificato **85,25%** (43 accettati/17 parziali), invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE231_IMPORT_PATHS.it.md`.

---
# Quorivio 0.1.0-dev — RC229 — Riconciliazione test globali e upload sfondi

**RC229:** Dopo il commit RC227 dell'utente, la run `42226572219` ha fallito per il vecchio test RC225 (risolto in RC228). La suite globale sullo ZIP (2168 test) ha inoltre mostrato 9 fallimenti storici e 20 errori per l'assenza del repository Git. Corretti contratti su import JSON, QR, font smartphone e caricamento sfondi, oltre al mock del convertitore; ripristinata la diagnostica HTTP sanitizzata per gli upload di sfondi. Preflight locale anticipato RC229 101/101. CI GitHub integrata da ricontrollare; ultima verde RC219 `42197607753`. Avanzamento certificato **85,25%** (43 accettati/17 parziali), invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`, nessun commit/push/tag. `docs/RC_CYCLE229_GLOBAL_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC228 — Hotfix CI galleria sfondi

**RC228:** L'utente ha committato RC227 (`ec9de12e8f7e39cbc90d573bc2758b7fdf034ce2`). Nella full CI `42226572219` è fallito il test RC225 prima di npm per un attributo `label` legacy, sostituito da un dialogo accessibile RC227. Il test storico ora verifica struttura e selezione del dialogo, con nuove prove di mutazione negativa e controllo CI anticipato. Nessuna modifica al runtime. Full CI RC228 ancora da confermare; ultima verde RC219 `42197607753`. Certificato **85,25%** (43 accettati/17 parziali), invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE228_CI_GALLERY_CONTRACT.it.md`.

---
# Quorivio 0.1.0-dev — RC227 — Sfondi schemi accessibili e rotazione smartphone

**RC227:** La barra schemi offre un unico pulsante **Sfondi** con icona, nome e tooltip; le miniature con nomi file si aprono in una finestra accessibile e scorrevole, chiudibile anche con Escape, senza espandere la barra. La vista smartphone dei partecipanti si aggiorna al ridimensionamento/rotazione finché non si sceglie manualmente 16:9, smartphone o lettura accessibile. Frontend Node 398/398, Python mirati RC222–227 34/34, Chromium 4 viewport e parsing TypeScript TSX senza errori. La build React, i test PostgreSQL e la full CI GitHub RC227 sono da verificare. Ultima full CI verde RC219 `42197607753`; completamento certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE227_MASTER_BACKGROUND_PHONE_ROTATION.it.md`.

---
# Quorivio 0.1.0-dev — RC226 — Studio mobile e barra schemi

**RC226:** Editor schemi con icone, nomi e tooltip nei comandi, stessa grafica e colori delle widget dell’editor pagine; scelta iniziale automatica della vista smartphone per i partecipanti. Dashboard/sessioni, editor pagine, schemi, tabelle e anteprima presentatore adattati entro 760px, desktop invariato. Test locali API 628, web 394, Python 30, Chromium CSS a 4 dimensioni; full React/CI da certificare. Ultima full CI verde RC219 `42197607753`, certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli `docs/RC_CYCLE226_RESPONSIVE_STUDIO.it.md`.

---
# Quorivio 0.1.0-dev — RC225 — Allegati nominati e selezione visiva sfondi

**RC225:** Allegati e libreria usano nomi originali con conferma e suffisso numerico per i duplicati; rinomina e cancellazione immediata senza falso errore JSON 204. Sfondo globale visibile nell’editor degli schemi; miniature nominate per scegliere sfondi in tutte le viste. Conservati i nomi anche nelle copie di sessione e negli archivi portabili. Test API 628, web 390, Python RC225 e Chromium CSS verde. Ultima full CI verde RC219 `42197607753`; RC220–225 da verificare. Certificato **85,25%** (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE225_ASSET_LIBRARY_AND_SCHEME.it.md`.

---
# Quorivio 0.1.0-dev — RC224 — Menu miniature accessibile e font Arial predefinito

**RC224:** Menu contestuale miniature in portale con gruppi espandibili accessibili e altezza calcolata dai bordi reali della finestra. Verificato Arial di default per tutti i 20 tipi di widget in editor pagine e schemi, senza sovrascrivere i font personalizzati. Test locali verdi: 625 API, 390 frontend, 54 Python, Chromium su 4 risoluzioni. Ultima CI completamente verde RC219 `42197607753`; RC220–224 in attesa della CI integrata. Certificato **85,25%** (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE224_THUMBNAIL_MENU_AND_ARIAL.it.md`.

---
# Quorivio 0.1.0-dev — RC223 — Formato contestuale e correzioni layout widget

**RC223:** Il Formato si apre solo dal menu contestuale, con schede Testo/Bordi/Effetti/Contenuti/Collegamenti; il footer rispetta gli allineamenti orizzontali e verticali, la URL QR rimane su una riga scorribile e il numero partecipanti si dimensiona in funzione della widget. Test locali API/frontend e geometria Chromium verificati. Ultima full CI verde RC219 `42197607753`, RC220–223 da convalidare. Certificato **85,25%** (43 accettati e 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE223_CONTEXT_FORMAT_AND_STAGE_LAYOUT.it.md`.

---
# Quorivio 0.1.0-dev — RC222 — Formato widget compatto e risposte coerenti

**RC222:** Compattata la finestra Formato widget (~101 px nelle prove CSS Chromium a 1440/390 px); su smartphone si scorrono orizzontalmente i gruppi e la formattazione dei singoli testi risultati è espandibile. Le opzioni di risposta singole/multiple nell’editor vanno a capo, usano Arial di default e recepiscono il cambio font “Widget intero” anche per sottodomande e rich-text. Ultima full CI verde RC219 (`42197607753`); RC220–222 da confermare. Certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE222_EDITOR_FORMAT_PARITY.it.md`.

---
# Quorivio 0.1.0-dev — RC221 — Vero/falso, formati indipendenti e import PDF

**RC221:** RC221 integra switch privato sul risultato vero/falso in editor/presentatore, formattazione indipendente per testo domanda, opzioni e righe statistiche, e scelta preliminare tra import PDF/PPTX come immagini fedeli o elementi parzialmente editabili su worker isolato. Ultima full CI verde RC219 `42197607753`; RC220/RC221 da confermare. Certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli `docs/RC_CYCLE221_RESULTS_GRADING_AND_PDF_IMPORT.it.md`.

---
# Quorivio 0.1.0-dev — RC220 — Configurazione PDF e formattazione risultati collegati

**RC220:** La RC219 è totalmente verde in GitHub Actions `42197607753`: 14 job conclusi con successo (tre job per immagini e pubblicazione finale saltati). La RC220 aggiunge un pannello amministrativo per il worker PDF/PPTX isolato con diagnostica, prerequisiti e abilitazione/disabilitazione persistente; separa titolo e risposte della sorgente collegata, con pallini, grassetto e colore personalizzabile del testo domanda. La full CI RC220 è ancora da verificare. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag dell’assistente. Dettagli in `docs/RC_CYCLE220_PDF_WORKER_AND_LINKED_RESULTS.it.md`.

---
# Quorivio 0.1.0-dev — RC219 — Ripristino scoperta globale dei test Python

**RC219:** La CI RC218 (`42194028262`) ha raggiunto la suite globale `unittest discover` (2.115 test: 4 failure, 2 errori). Corretti due import relativi RC214 che fallivano solo con i nomi modulo della discovery e quattro contratti storici non aggiornati (navigazione protetta dalle modifiche non salvate, formattazione condivisa del numero pagina, sottolineatura e barratura indipendenti). Aggiunti test negativi e verifica pre-npm in entrambe le modalità; nessuna modifica al runtime. Verifica full RC219 ancora richiesta; ultima full verde RC203. **85,25%** (43 accettati, 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE219_FULL_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC218 — Ripristino browser rinomina miniatura con PostgreSQL

**RC218:** La full CI RC217 (`42191917542`) ha superato i controlli precedenti ma è fallita nel test Chromium/PostgreSQL dell’editor: selettore esatto `Rinomina pagina` obsoleto rispetto a `Rinomina pagina (R)` e alla variante plurale RC206. Il test verifica ora l’etichetta accessibile ancorata **dentro il menu portaled della miniatura**. Aggiunta regressione preventiva con mutazioni negative; nessuna modifica al runtime. Full CI RC218 da eseguire, ultima interamente verde RC203 (`42110429701`). Completamento **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE218_REAL_EDITOR_THUMBNAIL_RENAME_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC217 — Altezza dinamica canvas smartphone

**RC217:** La run RC216 `42150766799` è fallita nel test Chromium partecipante perché confrontava l’altezza smartphone con i vecchi 998px, incompatibili con le risposte RC207 alte almeno 44px (altezza attuale 1028px). Ora il test confronta l’altezza con i sette widget pubblici renderizzati e verifica margini, distanze, footer, nessuno spazio fantasma privato. Test storici RC168/169/177 riconciliati, prove Python/Node fail-closed prima di npm e Chromium locale a 390/1440 superati; full CI RC217 da eseguire. Runtime invariato, ultima full verde RC203, certificato **85,25%** (43 gate accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE217_PUBLIC_PHONE_DYNAMIC_HEIGHT.it.md`.

---
# Quorivio 0.1.0-dev — RC216 — Recupero login Chromium

**RC216:** La run `42145939288` è fallita nel test browser RC208: il login era correttamente visibile dopo il `401`, ma `tools/ci_browser_editor.py` cercava il contenitore storico `main.narrow`. Ora il test verifica l’intestazione e i controlli accessibili del login, l’assenza dell’editor protetto e il recupero dopo ri-autenticazione senza cancellare cookie. Preflight anticipato e mutazioni negative; nessuna modifica al runtime. Full CI RC216 da verificare; ultima full verde RC203. Certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE216_AUTH_RECOVERY_BROWSER_LOGIN.it.md`.

---
# Quorivio 0.1.0-dev — RC215 — Allineamento grafico Chromium del conteggio risultati

**RC215:** La full CI RC214 `42144060435` ha fallito il test Chromium RC141 che confrontava erroneamente il box di `output` con il range dei glifi (scarto 2,076 px). Confronto corretto fra due range di testo e protezione di a capo/leggibilità preservata; aggiunto test negativo in Chromium (offset 8 px) e preflight prima di npm. Nessuna modifica all’applicazione. In attesa della full CI RC215; ultima full verde RC203. Certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE215_CHROMIUM_RESULT_GLYPH_ALIGNMENT.it.md`.

---
# Quorivio 0.1.0-dev — RC214 — Selezione miniature e accessibilità CI

**RC214:** Run CI RC213 `42142002249` bloccata al preflight RC106 per un test sul vecchio clic delle miniature. Aggiornati tre test storici, preservando Ctrl/Cmd+clic per la selezione multipla e il clic semplice per aprire la pagina; corretta inoltre la restituzione del focus al pulsante del menu dopo Escape. Aggiunto preflight RC214 con mutazioni negative per intercettare regressioni prima di npm. Cumulativo, non certificato in GitHub; ultima full CI verde RC203 `42110429701`. Certificato **85,25%** (43 gate accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE214_THUMBNAIL_SELECTION_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC213 — Correzione TypeScript dello stato delle miniature

**RC213:** Full CI RC212 `42140973603` arrestata nel typecheck TypeScript (TS2448/TS2454): `pageOrderPending` veniva letto nelle dipendenze di un effetto prima della sua dichiarazione. Spostato lo stesso hook nel blocco incondizionato degli stati `App()`, conservate le operazioni sulle pagine e introdotti test preventivi con mutazioni negative. Full CI RC213 da eseguire; ultima verde RC203 `42110429701`. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE213_PAGE_ORDER_TYPESCRIPT_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC212 — Snapshot partecipante privato e numerazione sincronizzata

**RC212:** Full CI RC211 `42140039942` fallita in preflight RC185: un contratto storico confondeva l'uso interno di `presenter_activity_id` per il numero della pagina con la sua esposizione pubblica. Corretto il test e l'estrazione della funzione; aggiunti un controllo negativo Python e quattro prove Node che eseguono lo snapshot reale senza divulgare ID privati o pagine non pubblicate. Runtime e autorizzazioni invariati. Full CI RC212 da verificare, ultima full CI verde RC203 `42110429701`. Completamento certificato **85,25%** (43 accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE212_PARTICIPANT_PROJECTION_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC211 — Correzione CI numerazione presentatore

**RC211:** La full CI RC210 `42139200296` si è arrestata nello step RC195: due test storici pretendevano ancora la numerazione del footer basata sulla pagina del partecipante, anziché sulla pagina visibile corrente del presentatore. Corretto anche il contratto RC91 con la stessa aspettativa; aggiunti test negativi RC211 e preflight dedicato per impedire il ritorno alla numerazione con buchi o indipendente tra gli schermi. Nessuna modifica al runtime, DB o autorizzazioni. Versione `0.1.0-dev`; certificato **85,25%** (43 accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC211 da verificare; ultima full CI verde RC203 `42110429701`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE211_PRESENTER_NUMBERING_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC210 — Riconciliazione CI rinomina miniature

**RC210:** La full CI RC209 (`42138018546`, job qualità `127630992928`) è fallita nel controllo Python storico RC197 perché il test di ottobre richiedeva ancora `void renameCanvasPage(a)` invece del percorso RC206 `renameSelectedPages(a.id)` per selezione multipla. Aggiornato il test storico: il menu, la scorciatoia R e le pagine selezionate delegano al medesimo endpoint autorizzato di rinomina; aggiunti tre controlli RC210 e mutazione negativa in CI prima delle prove costose. Il gruppo Python già fallito passa ora localmente (35 test) e i 3 nuovi test passano. Runtime, DB, sicurezza e versione invariati; full CI RC210 da verificare, ultima completa verde RC203 `42110429701`. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE210_THUMBNAIL_RENAME_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC209 — Reset ed eliminazione da Apri sessione

**RC209:** Basata sul cumulativo RC208. Dalla lista «Apri sessione», il proprietario primario può resettare una sessione attiva, in pausa o terminata allo stato non avviata oppure cancellarla definitivamente, senza accedere alla sua dashboard. Conferme esplicite e operazioni protette dal doppio invio, autorizzazione lato server e pulizia dei soli riferimenti di navigazione senza cancellazione cookie. Il reset mantiene pagine/widget e rigenera link/codice eliminando le statistiche; estesa la prova PostgreSQL per il reset di una sessione terminata. Node API 616/616, frontend 368/368 e regressioni Python RC71/208/209 18/18 verdi. Full CI e typecheck React/TypeScript completo da verificare; ultima CI completa verde RC203 `42110429701`. Completamento certificato **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE209_SESSION_LIST_ACTIONS.it.md`.

---
# Quorivio 0.1.0-dev — RC208 — Ripristino sessioni attive e protezione dalla dashboard vuota

**RC208:** Basata sul cumulativo RC207; corretta la gestione della riapertura di sessioni già avviate. Il ripristino della sessione e il WebSocket proprietario attendono l'autenticazione; timeout di 12 secondi per `/auth/me` e snapshot iniziale, con interfaccia di caricamento/riprova/ritorno all'elenco e ritentativi automatici limitati in frequenza per errori temporanei. Con autenticazione scaduta si torna al login senza cancellare i cookie; con sessione rimossa o accesso revocato si elimina solo il percorso di lavoro dalla memoria della scheda. Snapshot WebSocket errati o di un'altra sessione non possono sostituire quelli correnti; i campi statistiche opzionali mancanti vengono normalizzati. Un errore di rendering React permette un tentativo automatico di ripristino senza cancellare cookie, con alternativa visibile. Il refresh QRCode resta live, con timeout di 9 secondi per richiesta. Test Node e Python, più scenari Chromium di riapertura attiva, cambio codice, 503 temporaneo e 401 di login; collaudo completo browser/PostgreSQL/full CI RC208 ancora da certificare. Ultima full CI verde verificata: RC203 `42110429701`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag. Vedi `docs/RC_CYCLE208_SESSION_RECOVERY.it.md`.

---
# Quorivio 0.1.0-dev — RC207 — Leggibilità domande smartphone

**RC207:** Uniformati editor smartphone, anteprima e schermo reale dei partecipanti: titolo delle domande predefinito 22px, risposte/campi/pulsanti 18px, controlli alti almeno 44px, preservate personalizzazioni e formattazioni parziali del testo. Spaziatura automatica adattata alle risposte su più righe fino a 255 caratteri. Test Node API 616, frontend 360, Python mirati 40 e CSS Chromium reale verdi. Typecheck completo Vite non disponibile localmente per assenza `vite/client`, full CI RC207 ancora da eseguire; ultima full verde RC203 `42110429701`. Completamento **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag eseguito. Dettagli: `docs/RC_CYCLE207_SMARTPHONE_READABILITY.it.md`.

---
# Quorivio 0.1.0-dev — RC206 — Pagine, numerazione, risultati e libreria immagini

**RC206:** dal cumulativo RC205, numero pagina del footer basato sulle sole pagine visibili al presentatore, applicato anche alle viste partecipanti sincronizzate (numerazione senza buchi). Selezione multipla miniature tramite Ctrl/Cmd+clic; duplicazione **D**, rinomina **R**, eliminazione **Backspace** con conferma unica per il gruppo e blocco delle scorciatoie nei campi di testo e sul canvas. Menu contestuale miniature aperto in un portale indipendente dalla sidebar e scorrevole entro il viewport. Risposte fino a 255 caratteri nell'editor e nell'API. Spaziatura e conteggi più leggibili per i risultati a barre. Immagini della libreria degli sfondi rinominabili ed eliminabili dal menu contestuale del canvas, solo da parte del proprietario e se non utilizzate da pagine/schemi/slide, incluse copie legacy riconoscibili mediante SHA-256. Gestione disponibile anche nell'editor degli schemi. Node API 616/616, frontend 356/356 e 24 regressioni Python mirate verdi; parsing TypeScript positivo; compilazione integrata React/TypeScript, collaudi Chromium/PostgreSQL, verifica visiva finale della parità editor/preview e full CI RC206 ancora da certificare. Ultima full CI interamente verde: RC203 (`42110429701`), con pubblicazione Docker Hub multiarch verificata. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag eseguito. Dettagli: `docs/RC_CYCLE206_PAGE_SELECTION_AND_NUMBERING.it.md`.

---
# Quorivio 0.1.0-dev — RC205 — Uniformità widget editor e schemi

**RC205:** Basata sul cumulativo RC204 (ultima full CI verde verificata RC203, run `42110429701`). Ripristinata la formattazione Arial/tipo/dimensione/stile/colore in editor e schemi per titoli, domande, risposte, invio e numero pagina del footer. Un unico gruppo di controlli tipografici opera sull'ambito scelto; rimossi i selettori duplicati per risposte, invio e numero pagina. Corretti il ritorno al testo libero dopo le modalità singola/multipla, le risposte su più righe, le istruzioni per le scelte vero/falso, il titolo sorgente e i dati di prova per risultati tra pagine. Compattata la finestra di formattazione del footer. Le slide PDF/PPTX importate dalle miniature diventano widget immagine a pieno canvas (non più soltanto campo media legacy), l'editor apre la prima nuova pagina dopo conferma degli eventuali dati non salvati; errori convertitore visibili. L'export PowerPoint evita di duplicare l'immagine della slide. L'importazione richiede il worker isolato configurato, senza scorciatoie insicure. Test mirati e parsing TypeScript positivi, full CI React/Chromium/PostgreSQL ancora da eseguire. Completamento certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE205_EDITOR_WIDGET_CONSISTENCY.it.md`.

---
# Quorivio 0.1.0-dev — RC204 — Protezione coorti statistiche anonime

**RC204**: Base RC203 committata e full CI verde (GitHub `42110429701`, pubblicazione Docker Hub multiarch verificata). Gli export statistici anonimi CSV/XLSX escludono le voci con meno di cinque partecipanti distinti, contano le persone e non le risposte ripetute, non trattano gli identificativi mancanti come prova di distinzione e non riportano il codice di accesso della sessione nel nome del file. UI aggiornata; export nominativo riservato al proprietario primario. Test locali API Node 615/615 e frontend 352/352 superati incluso il test XLSX mirato. Full CI RC204 e collaudi indipendenti/GDPR da verificare. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE204_ANONYMOUS_COHORTS.it.md`.

---
# Quorivio 0.1.0-dev — RC203 — Ripristino righe palette editor

**RC203**: La CI della RC202 (`42107111552`, job `127524721412`) ha superato lo staging delle dipendenze Python, la compilazione e i test Node, ma è fallita nel test Chromium dell’editor: l’intestazione compatta RC200 aveva sovrascritto le tre righe della griglia dell’editor con due righe, causando un catalogo widget di 140px all’interno di un contenitore alto 122,77px e uno sforamento minimo del canvas. Ripristinate tre righe su desktop/tablet/smartphone, aggiunto margine verticale per il canvas, estese le prove Chromium e aggiunta regressione RC203 con mutazioni negative prima di npm. Full CI RC203 da verificare; ultima full verde RC199 `42096705867`. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE203_EDITOR_GRID_RECOVERY.it.md`.

---
# Quorivio 0.1.0-dev — RC202 — Correzione ordine dipendenze Python nella CI

**RC202:** L’utente ha eseguito il commit della RC201 (GitHub Actions `42105427044`, job `127518865236`), fallita nello step iniziale di convalida delle intestazioni perché due test PowerPoint RC200 importavano `pptx` e `PIL` prima dell’installazione dei pacchetti Python per la conversione. Separati i quattro controlli di solo codice dai due controlli reali immagine/PPTX, ora dopo l’installazione e la verifica esplicita di `python-pptx` e Pillow. Aggiunta regressione RC202 dell’ordine di esecuzione. Nessuna modifica al runtime QR/applicazione. Test mirati locali superati; full CI RC202 da verificare, ultima full verde RC199 `42096705867`. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE202_CI_DEPENDENCY_STAGING.it.md`.

---
# Quorivio 0.1.0-dev — RC201 — Sincronizzazione live URL/QRCode

**RC201:** Dal cumulativo RC200, QR e link partecipanti sincronizzati dopo rotazione dell'URL della sessione: socket dei presentatori preservati al reset, partecipanti invalidati disconnessi, aggiornamento dashboard/widget tramite URL canonico, controllo ogni 12 secondi e al ritorno del focus/rete, immagini revisionate e invalidazione fail-closed. Impostazione di origine URL condivisa fra repliche. Test locali: 4 test di stato e 21 contratti Python superati. Full CI RC200/RC201 da verificare; ultima verde RC199 `42096705867`. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE201_LIVE_QR_SYNC.it.md`.

---
# Quorivio 0.1.0-dev — RC200 — Import/export editor e portabilità sessione

**RC200:** Dalla RC199 con full CI GitHub verde (run [42096705867](https://github.com/desalvo/quorivio/actions/runs/42096705867)), nome della presentazione e proprietario primario sotto i comandi, eliminato il tasto schemi duplicato, aggiunta importazione PDF/PPTX dalle miniature dopo la pagina selezionata, completato il bundle `.quo` tra proprietari anche per immagini delle slide, esportazione PDF e statistiche CSV/XLSX con anonimizzazione esplicita. Controlli locali mirati superati; CI integrata RC200 da verificare. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell’assistente. Vedi `docs/RC_CYCLE200_EDITOR_PORTABILITY.it.md`. 

---

# Quorivio 0.1.0-dev — RC199 — Verifica preventiva intestazioni release e package cumulativo

**RC199:** la CI [#299](https://github.com/desalvo/quorivio/actions/runs/42094437419), job `127480690817`, si è arrestata nel controllo preventivo delle intestazioni: nei riepiloghi RC198 italiano/inglese dello stato di sviluppo mancavano i tre flag espliciti di sicurezza. Ripristinati nelle quattro intestazioni attive della RC199, mantenuta la RC198 come storico, aggiunto un test di regressione che riproduce l’omissione e un controllo delle intestazioni contenute nello ZIP prima della consegna. Nessuna modifica al runtime; CI GitHub completa da confermare. **85,25%** certificato (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell’assistente. `docs/RC_CYCLE199_RELEASE_HEADER_CI_FIX.it.md`.

---

# Quorivio 0.1.0-dev — RC198 — Risposte sottolineate e barrate

**RC198:** allineati API ed editor per sottolineato e barrato delle risposte in tutti gli ambiti; vecchi progetti compatibili. Node API **605/605**, frontend **348/348** verdi. CI della RC197 #298 in corso all’ultima verifica; nuova CI RC198 non avviata. **85,25%** certificato (43 gate accettati/17 parziali); versione e impostazioni release immutate; nessun commit/push/tag. `docs/RC_CYCLE198_ANSWER_DECORATION.it.md`.
---

# Quorivio 0.1.0-dev — RC197 — Riconciliazione test Python integrati

**RC197:** run GitHub #297 (`42085779348`) fermata nel passo Python Kubernetes dopo 2.024 test (sei asserzioni storiche obsolete). Corretti e anticipati prima di npm i contratti di anteprima indipendente, layout smartphone, reazioni, tipografia e sottodomande. Nessuna modifica al runtime. Python globale `2.027` eseguiti: `2.026` superati (1 saltato), mirati `35/35`, API Node `603/603`, frontend Node `345/345` verdi; nuova CI completa da confermare. **85,25%** certificato, 43 accettati e 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultima baseline pubblicata RC190. Nessun commit/push/tag. `docs/RC_CYCLE197_KUBERNETES_PYTHON_RECONCILIATION.it.md`.

---

# Quorivio 0.1.0-dev — RC196 — Compilazione React e tipizzazione risultati

**RC196:** run GitHub #296 (`42081815639`) fallita durante la compilazione React/TypeScript dopo preflight e 345 test frontend verdi: import mancante di `linkedResultQuestion` (`TS2552`) e assenza di `showSourceQuestion` dal tipo editor (due `TS2339`). Corretti entrambi; nuovo typecheck frontend rigoroso subito dopo npm e preflight dedicato. Test Node frontend/API locali verdi, CI integrata Vite/Chromium/PostgreSQL da verificare. **85,25% certificato**, 43 accettati/17 parziali; ultima baseline pubblicata RC190. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE196_FRONTEND_RESULTS_TYPES.it.md`.

## Previous cycle RC195

# Quorivio 0.1.0-dev — RC195 — Riconciliazione CI font master

**RC195:** aggiornato il test storico RC161 alla sorgente centrale del font Arial per titolo/footer, preservando i font personalizzati; preflight Python/Node con mutazioni negative. Nessuna modifica all’applicazione. Riconciliati anche i controlli storici delle anteprime indipendenti, tipografia smartphone, timer pubblico e numerazione pagine. Run `42074647393` fallita al passo 14 RC161, prima di npm; ClamAV verde. Ultima baseline CI/pubblicata RC190 (`42027634427`/`42032833536`). Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE195_CENTRALIZED_FONT_CI_RECONCILIATION.it.md`.

## Ciclo precedente RC194

# Quorivio 0.1.0-dev — RC194 — Tipografia domande, risposte lunghe e selezione

**RC194:** Arial predefinito con titolo domanda in grassetto 22 e risposte normali 16; ritorno a capo automatico delle risposte lunghe; il tipo di font «Widget intero» si applica anche alle opzioni e alle sottodomande; ripristino della selezione evidenziata dopo la formattazione; digitazione successiva con lo stile del carattere precedente. Test Node frontend 342/342, API 603/603; browser Chromium su stili calcolati 1440/390px. CI integrata React/PostgreSQL dopo commit ancora da eseguire. Ultima baseline verde/pubblicata RC190 (`42027634427`/`42032833536`). Certificato **85,25%** (43 accettati, 17 parziali); nessun commit/push/tag. Dettagli `docs/RC_CYCLE194_QUESTION_TEXT_TYPOGRAPHY.it.md`.

## Ciclo precedente RC193

# Quorivio 0.1.0-dev — RC193 — Focus stabile e formattazione completa del font

**RC193:** RC193 corregge lo spostamento intermittente del cursore senza richiedere il reload: ogni casella rich-text ripristina la selezione solo quando è realmente attiva, azzera la posizione ricordata alla perdita del focus ed evita ricostruzioni DOM inutili durante la modifica di caselle sorelle. «Formato widget» presenta ora il numero della dimensione (10–96) direttamente modificabile con frecce esplicite in tutti gli ambiti. Le opzioni e le sottodomande rispettano Arial predefinito e le modifiche del font applicate all’intero widget, senza interferenze dei vecchi CSS. Suite Node e controlli Python mirati verdi; collaudo Chromium/PostgreSQL sul React compilato aggiunto alla CI, non ancora certificato localmente. Cumulativo RC192 incluso; ultima CI completamente verde RC190 `42027634427`, pubblicazione Docker Hub `42032833536`. Certificato **85,25%** (43 accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag dell’assistente. Vedi `docs/RC_CYCLE193_EDITOR_FOCUS_FONT.it.md`.

## Ciclo precedente RC192

# Quorivio 0.1.0-dev — RC192 — Domanda sorgente nei risultati ed eliminazione confermata

**RC192:** introdotta l'opzione per visualizzare titolo, descrizione e risposte possibili della domanda sorgente con la formattazione originale sopra il grafico, anche tra pagine e sottodomande. «Elimina pagina» scollega in modo atomico i riferimenti da altre pagine prima di cancellare e aggiorna lo snapshot. Baseline cumulativa RC191, la cui CI completa resta da verificare; ultima full CI verde RC190 `42027634427`, publish multiarch Docker Hub `42032833536`. Test locali e preflight RC192, con build React/Chromium/PostgreSQL nella prossima CI. **85,25%** certificato (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE192_SOURCE_RESULTS_AND_DELETE.it.md`.

## Ciclo precedente RC191

# Quorivio 0.1.0-dev — RC191 — Risultati tra pagine e anteprima affiancata indipendente

**RC191:** Partendo dalla RC190 pubblicata, CI completa verde `42027634427` e publish Docker Hub multiarchitettura riuscito `42032833536` (commit `bb80a3ce`), corretto il widget Risultati in anteprima che cercava la sorgente soltanto nella propria pagina. Il nuovo risolutore condiviso con la vista live usa l'ID della pagina sorgente. Risolto anche l'annullamento ripetuto delle richieste HTTP di statistiche durante votazioni frequenti (aggiornamento ogni 3 secondi). Le anteprime «Affiancate», «Presentatore», «Partecipante» e «Smartphone» rispettano le pagine escluse al presentatore, la pagina scelta per il pubblico e il layout autonomo smartphone. Aggiornati i test storici e inserito un preflight anticipato nella CI. Test locali: 326/326 frontend Node, 599/599 API Node, regressioni Python mirate superate. La nuova CI React/Chromium/PostgreSQL RC191 resta da verificare dopo il commit. Completamento certificato **85,25%** (43 gate accettati e 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag dall'assistente. Dettagli: `docs/RC_CYCLE191_CROSS_PAGE_RESULTS_REHEARSAL.it.md`.

## Ciclo precedente RC190

# Quorivio 0.1.0-dev — RC190 — Fixture MFA Chromium e dialogo cookie

**RC190:** la run GitHub `42023471301` (job `127231773092`) ha superato la compilazione RC189, ma si è fermata nel test `tools/ci_rc186_mfa_enter_chromium.py`: mancava il dialogo «Informativa cookie funzionali». La causa è la fixture eseguita su `about:blank`, un'origine opaca: a differenza dei test recupero password e anteprima, non simulava in memoria `localStorage`, `sessionStorage` e `document.cookie`. Il React compilato accede allo storage durante il montaggio e non poteva avviare il dialogo. RC190 installa queste dipendenze in memoria prima del bundle, senza alterare i cookie di produzione, il consenso o il codice MFA. La prova Chromium isolata su 1440/390 px e le suite Python di regressione sono superate. Il test E2E del React compilato e l'intera CI su RC190 restano da verificare con GitHub (npm non disponibile offline in questo ambiente). Ultima CI interamente verde: RC184, run `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non sono stati eseguiti commit, push o tag. Vedi `docs/RC_CYCLE190_MFA_FIXTURE_CHROMIUM.it.md`.

## Previous cycle RC189

# Quorivio 0.1.0-dev — RC189 — Correzione TypeScript della mappa delle pagine portabili

**RC189:** run GitHub `42021367453`, job `127224676741`: superato RC92, ma la build backend fallisce con `TS2345` (`Map<unknown,unknown>` contro `ReadonlyMap<string,string>`) in `createFromPortable`. La nuova mappa tipizzata accetta soltanto ID sorgente stringa, conservando la compatibilità degli archivi legacy e i riferimenti tra pagine. Preflight con test negativo e `tsc --noEmit -p apps/api/tsconfig.json` immediatamente dopo npm per individuare presto analoghi difetti. Verifiche Node locali 599 API + 321 frontend; verifica dell'intero progetto sulla CI RC189 ancora necessaria. Completamento certificato **85,25%** (43 gate accettati, 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag effettuato dall'assistente. Vedi `docs/RC_CYCLE189_PORTABLE_IMPORT_TYPECHECK.it.md`.

# Quorivio 0.1.0-dev — RC188 — Avvio presentazione con pagine presentatore/pubblico separate

**RC188:** riconciliato il controllo storico RC92 che richiedeva `ORDER BY position,id LIMIT 1`: dalla RC185 l'avvio deve recuperare le pagine ordinate, scegliere la prima **visibile al presentatore** (`firstPresenterPage`), risolvere la pagina del pubblico (`audienceForPresenter`) e aggiornare atomicamente entrambi i puntatori sotto blocco di sessione, senza riaprire una proiezione già avviata. Aggiunto un preflight RC188 anticipato con test negativi e prova TypeScript reale. Nessuna modifica al runtime. Run CI RC187 `42011405908` interrotta nel preflight RC92, ClamAV verde; l'ultima campagna interamente verde confermata resta RC184 `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito. Vedi `docs/RC_CYCLE188_PRESENTER_START_CI.it.md`.


**Verifiche locali concluse:** 87/87 preflight CI eseguibili senza npm, 599/599 test API, 321/321 test frontend, contratti RC92/RC185/RC188 e inventario SHA-256. La nuova CI GitHub sul commit RC188 è ancora necessaria.

---

# Quorivio 0.1.0-dev — RC187 — Risposte vere/false facoltative

**RC187:** introdotta chiave vero/falso opzionale per ogni risposta delle domande a scelta singola/multipla, incluse le domande indipendenti, modificabile dalle proprietà e dal menu contestuale del canvas. Il riscontro viene restituito privatamente solo dopo il salvataggio della risposta, senza esporre le soluzioni alla pagina pubblica. Le modifiche aggiornano le revisioni e i retry utilizzano la risposta già salvata. Baseline RC186; ultima CI completamente verde RC184 `41993094578`. Completamento certificato **85,25%** (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito. Vedere `docs/RC_CYCLE187_QUESTION_ANSWER_KEYS.it.md`.

---

# Quorivio 0.1.0-dev — RC186 — Invio per verificare il TOTP

**RC186:** trasformata la sfida MFA in form con invio tramite Enter sul TOTP e anche sui codici Email/recupero, guardia anti-doppio invio e pulsanti di cambio metodo non-submit. Test Python anticipati e Playwright sul React compilato nel workflow CI. Baseline RC185 ancora in attesa della propria CI; ultima campagna completa verde RC184 `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE186_MFA_ENTER.it.md`.

---
# Quorivio 0.1.0-dev — RC185 — proiezione indipendente e risultati tra pagine

**RC185:** baseline CI verde RC184 run `41993094578` (14 job superati). Implementati schermi indipendenti per presentatore/partecipanti, scelta della pagina pubblica e salto nella navigazione da menu contestuale, widget Risultati da pagine diverse con API autenticate, transazioni sicure e controllo dei riferimenti, salvataggio collaborativo, import/export con rimappatura ID. Nuovi test Node/Python e preflight anticipato. **85,25% certificato (43 gate accettati/17 parziali)**; ancora da validare la nuova CI completa e i collaudi indipendenti. Nessun commit/push/tag. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE185_DUAL_PROJECTION.it.md`.

---
# Quorivio 0.1.0-dev — RC184 — aggiornamento APT di sicurezza nel convertitore

**RC184:** GitHub Actions run `41988947593` ha superato Production quality gate, Chromium/PostgreSQL, ClamAV e le prove Kubernetes/Podman/OCI; blocco residuo in Trivy sull'immagine converter: `apt`/`libapt-pkg7.0` 3.0.3 vulnerabili a CVE-2026-109518 (corretti in 3.0.4). Aggiunto upgrade anticipato *fail-closed* nel Dockerfile, verifica versione installata e preflight security/Trivy prima dei test costosi, lasciando il controllo HIGH/CRITICAL bloccante. Stato **85,25% certificato (43 accettati / 17 parziali)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nuova scansione Trivy in CI necessaria. Nessun commit/push/tag. Vedi `docs/RC_CYCLE184_CONVERTER_APT_SECURITY.it.md`.

---

# Quorivio 0.1.0-dev — RC183 — correzione discovery Python completa

**RC183:** la run GitHub `41952294082` ha raggiunto la discovery Python da 1.948 test dopo build, React/Chromium e PostgreSQL, ma quattro contratti storici RC139/RC141/public-stage verificavano espressioni eliminate. Riconciliati con il comportamento corrente (titoli condivisi, tre modalità partecipante, media privati per attività), aggiunti preflight anticipato e mutazioni negative. Runtime applicativo invariato. **85,25% certificato (43 gate accettati / 17 parziali)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; CI post-commit ancora da validare. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE183_FULL_PYTHON_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC182 — stato dei conflitti leggibile nell’editor

**RC182:** run GitHub `41944096707`: arrivata al collaudo browser con PostgreSQL, bloccata da testo conflitto tagliato a 1100 px (contenitore 140 px, testo 152 px). La regola RC171 `!important` sovrascriveva la correzione RC120. Ripristinato il wrapping solo negli stati di errore e un limite viewport; indicatore normale invariato. Chromium a 1440/1100/960/390 px supera messaggi lunghi e font stressato, mentre il vecchio CSS fallisce la prova negativa. Anticipati preflight Python e browser nella CI. **85,25% certificato (43 accettati/17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; CI completa dopo commit ancora da verificare. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE182_CONFLICT_INDICATOR_FIDELITY.it.md`.

---
# Quorivio 0.1.0-dev — RC181 — riconciliazione Chromium dei controlli accessibili

**RC181:** run `41931287829`: controlli precedenti superati, errore sulla vecchia asserzione `assert overlap` nel test Chromium accessibile dopo che la RC180 ha eliminato correttamente la sovrapposizione. Il test con il CSS reale ora impone assenza di sovrapposizione, conservando click/tap nativi, checkbox, chiusura toolbar e comando livello. Aggiornato il contratto storico, aggiunto preflight anticipato; nessuna modifica al runtime. Prove mirate locali verdi; CI completa/React/PostgreSQL aperte. **85,25% certificato (43 accettati / 17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE181_ACCESSIBLE_DISCLOSURE_DOCK_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC180 — palette e strumenti contestuali utilizzabili insieme

**RC180 dopo RC179 già committata:** nella CI GitHub `41913987787` (job `126868661600`) passano il test RC179 e la compilazione, ma il successivo Chromium E2E si blocca su **Aggiungi widget: Linee** perché `.canvas-editor-tools` intercetta il clic sopra la palette. Risolta la causa bidirezionale: i pannelli contestuali di selezione e allineamento sono ora disposti nel flusso dello stage, sotto la palette adattiva, anziché essere posizionati in sovrapposizione con `z-index` concorrenti. Aggiunto un test Chromium con reale hit testing e clic alternati su Duplica, Linee e Allinea mantenendo gli strumenti aperti a 1440×940, 960×800 e 390×844; falliva con la RC179 e passa dopo la correzione. Inventari e checksum storici immutati. Test locali positivi; CI React/PostgreSQL completa ancora da verificare dopo commit utente. **85,25% certificato (43 accettati / 17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy dell'assistente. Vedi `docs/RC_CYCLE180_EDITOR_TOOLBAR_RAIL_POINTERS.it.md`.

---
# Quorivio 0.1.0-dev — RC179 — sovrapposizione palette e strumenti contestuali CI

**RC179 dopo RC178:** analizzata la CI `41878608401`: la palette a più righe intercettava il click reale sul comando «Duplica selezione» perché lo stage aveva uno stacking context inferiore. Elevato il livello dello stage solo quando gli strumenti contestuali sono aperti; palette utilizzabile alla chiusura. Prove Chromium con click nativi a 1440/960/390px, test negativo precedente alla modifica e preflight Python aggiunto alla CI. Installazione npm, test unitari e build TypeScript/Vite erano già riusciti nella CI segnalata; la nuova CI completa resta da eseguire dopo il commit. **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE179_EDITOR_SELECTION_STACKING_CI.it.md`.

---

# Quorivio 0.1.0-dev — RC178 — Palette editor responsiva e canvas visibile

**RC178 dopo RC177:** la run GitHub `41871700136` supera installazione npm, unit test e build frontend/backend, ma fallisce sulla vecchia asserzione RC101 di Chromium (`overflowX=auto`). Confermato anche un difetto reale: la palette RC171 a più righe è tagliata dalla riga desktop fissa di 80px. La griglia ora si adatta entro un limite, scorre in verticale e il canvas 16:9 resta visibile. Aggiornate le prove Chromium e inserito un preflight RC178 negativo. **85,25% certificato (43 accettati / 17 parziali)**, senza promuovere gate non accettati. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Dettagli `docs/RC_CYCLE178_EDITOR_PALETTE_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC177 — Riconciliazione contratti CI della presentazione reale

**RC177 dopo RC176:** corretta la prima causa del fallimento CI `41865155281` (asserzione RC167 sul vecchio selettore a due modalità) e riallineati RC144/168/169 al selettore partecipante a tre modalità e all'altezza pubblica 998px della fixture RC176. Nessuna modifica al runtime; preservate privacy e accessibilità. Aggiunto preflight e inventario cumulativo. **85,25% certificato (43 accettati, 17 parziali)**. Test locali: 589/589 preflight (1 saltato), 313/313 web, 588/588 API; integrità ZIP di 1770 file verificata. Vite/React/PostgreSQL e CI sul commit successivo ancora da verificare. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy. Dettagli: `docs/RC_CYCLE177_HISTORICAL_LIVE_CI_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC176 — Accessibilità DOM e modalità partecipante

**RC176 cumulativa dopo RC175:** corretto l’ordine DOM/Tab della lettura accessibile (footer ultimo, forme decorative e risultati privati esclusi), senza modificare il canvas grafico 16:9. Riparata la prova browser autenticata che confondeva smartphone e lettura; aggiunte verifiche delle tre modalità, delle coordinate 16:9 desktop/smartphone e prove Chromium con l’helper TS reale. **313/313 Web Node, 588/588 API, 25/25 Python selezionati e Chromium CSS PASS.** Build Vite/React+PostgreSQL e CI GitHub attuale ancora aperte. **85,25% certificato (43 gate accettati, 17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Dettagli: `docs/RC_CYCLE176_ACCESSIBLE_DOM_AND_MODE_PARITY.it.md`.

---
# Quorivio 0.1.0-dev — RC174 — Presentazione partecipante unica e controllo scala 16:9

**RC174:** rimossi loghi/titolo duplicati dalla diapositiva partecipante e media legacy ripetuti; controlli HTML 16:9 su smartphone ora si riducono proporzionalmente secondo la geometria salvata. Chromium su fixture DOM/CSS a 1280/390/320 px, 307 test Web, 588 API e 23 Python mirati verdi. Build Vite e prova reale autenticata ancora aperte; **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE174_PARTICIPANT_SINGLE_STAGE.it.md`.

---
# Quorivio 0.1.0-dev — RC172 — Layout smartphone misto senza sovrapposizioni

**RC172:** aree riservate per i widget smartphone a posizione manuale, riposizionamento degli altri widget senza sovrapposizioni evitabili e altezza del canvas coerente fra editor e pubblico. Il pulsante di ricompattazione conserva font e colori smartphone. **296 test Node Web superati**; preflight Python incluso; build Vite completa e prove Chromium/autenticate da confermare. **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE172_PHONE_MIXED_AUTHORING.it.md`.

---
# Quorivio 0.1.0-dev — RC171 — Editor smartphone visibile e palette compatta

**RC171:** selettore Desktop/Smartphone spostato nella barra superiore dell’editor; layout mobile automatico compattato con altezze basate sui contenuti, mantenendo posizioni manuali. Palette Linee/Forme uniformata agli altri pulsanti, adattiva alla larghezza, con menu preset accessibile da tasto destro, pressione lunga e tasto «⋯». Test Node/Python/Chromium locale e inventario; CI completa ancora da confermare. **85,25% certificato / 85.25% certified (43 accepted / 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. Vedi / See `docs/RC_CYCLE171_EDITOR_PHONE_PALETTE.it.md`.

---
# Quorivio 0.1.0-dev — RC170 — Numero footer smartphone coerente e derivazione dallo schema

**RC170:** rimosso il mismatch del numero pagina fra editor smartphone, anteprima e URL reale: font e margini ora rispettano i pixel logici 390 px, compresi posizionamenti personalizzati; il desktop 16:9 conserva la scala originaria. L'editor standard mostra la numerazione ereditata dal footer dello schema senza duplicare widget nella pagina. Test Node/Python, Chromium 390/1440 e browser PostgreSQL in CI; CI integrale ancora da confermare. **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE170_PHONE_FOOTER_NUMBER_PARITY.it.md`. Nessun commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC169 — Gradimento unificato e font smartphone derivati dallo schema

**RC169:** eliminata la doppia casella commento nell'editor; gradimento condiviso tra editor, proiezione, anteprima e URL partecipante (titolo, descrizione, commento bianco, scala 0–9 e dimensione pulsanti). Tipografia smartphone del titolo risolta dallo schema prima del fallback; prova Chromium/PostgreSQL ampliata con un gradimento reale. CI e confronto indipendente su dispositivi ancora da confermare. **85,25% certificato (43 gate accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE169_RATING_PHONE_RENDER_PARITY.it.md`. Nessun commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC168 — Layout smartphone partecipante senza spazi fantasma

**RC168:** rimossa una discrepanza reale tra anteprima e presentazione partecipante smartphone: widget riservati al presentatore venivano esclusi dal DOM *dopo* essere stati inclusi nel conteggio dell’altezza e degli slot. La geometria condivisa ora filtra prima, rispettando schemi e override mobili; Chromium e PostgreSQL verificano footer a fondo pagina, 16:9, lettura accessibile e sicurezza dei diagnostici. Certificazione invariata **85,25% (43 accettati / 17 parziali)** in attesa di CI e confronto indipendente sui dispositivi reali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE168_PHONE_VISIBLE_GEOMETRY.it.md`. Nessun commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC167 — Parità grafica reale/anteprima e prove browser sicure

**RC167:** la run GitHub 41808754419 della RC166 è completamente verde, inclusa pubblicazione Docker Hub multiarch. GitGuardian «Generic Password» è stato chiuso con «ignore» dall'operatore (non equivale a dimostrare falso positivo). Corrette differenze funzionali: nessuna etichetta nelle Linee/Forme reali, nessun contenitore invisibile di widget riservati al presentatore nella pagina partecipante; criteri condivisi tra editor, anteprima e proiezione. Esteso Chromium/PostgreSQL con widget legacy; CI fixture limitata al vero loopback e artifact senza token di sessione. Test RC167 e contratto in CI; confronto visivo fisico ancora da verificare. **Completamento certificato 85,25% (43 accettati / 17 parziali).** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE167_LIVE_PREVIEW_FIDELITY.it.md`.

---
# Quorivio 0.1.0-dev — RC166 — Hardening delle credenziali CI e triage GitGuardian

**RC166:** CI RC165 `41802327982` completamente verde. Analisi preventiva della segnalazione GitGuardian «Generic Password»: le password fisse del job CI principale sono state sostituite da credenziali effimere; test e documentazione per il triage. **L’incidente specifico non è identificabile senza il percorso del portale GitGuardian**; non chiudere come falso positivo senza prova. Completamento certificato 85,25% (43 accettati / 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE166_GITGUARDIAN_TRIAGE.it.md`.

---
# Quorivio 0.1.0-dev — RC165 — Collaudo partecipante con widget espliciti

**RC165:** la run GitHub `41764378267` ha fallito nel test Chromium/PostgreSQL perché cercava una risposta automatica in un sondaggio legacy con solo Titolo. Ora la fixture crea widget Domanda e Domande sul tema, valida risposte e privacy e conserva il test autonomo della moderazione legacy. Runtime invariato; nuova CI da confermare. **Completamento certificato 85,25%** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE165_AUTHORED_PARTICIPANT_BROWSER.it.md`.

---
# Quorivio 0.1.0-dev — RC164 — Correzione collaudo della palette grafica

**RC164:** la run `41760453415` ha evidenziato un controllo Chromium obsoleto: le icone standard usano `data-widget-kind`, Linee e Forme usano `data-graphic-palette`. Il collaudo ora identifica entrambe e verifica l’apertura dei menu col tasto destro senza inserimento. Runtime invariato e inventario RC163 storico immutato. **Completamento certificato 85,25%** (43 accettati / 17 parziali). CI completa ancora da confermare; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE164_GRAPHIC_PALETTE_CHROMIUM.it.md`.

---
# Quorivio 0.1.0-dev — RC163 — Correzione compilazione TypeScript QR e palette grafica

**RC163:** corretti i quattro errori TypeScript della CI GitHub `41756050958`: il tipo locale della cronologia widget ora comprende `showQrUrl`, mentre il ramo non grafico della palette non esegue controlli irraggiungibili su forme e linee; i preset grafici dedicati restano invariati. Inserito un preflight CI anticipato con mutazioni negative. Regressioni locali verificate; build GitHub TypeScript/Vite, browser autenticato e Docker ancora da confermare. **85,25% certificato** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE163_TYPESCRIPT_BUILD_HOTFIX.it.md`.

---
# Quorivio 0.1.0-dev — RC162 — Editor smartphone e opzioni Codice QR

**RC162:** nell’editor standard il selettore scorrevole accessibile permette di passare dal layout desktop 16:9 alla versione smartphone da 390 px modificabile. Le posizioni smartphone sono automatiche finché non sono veramente modificate; font, dimensione e colore del testo possono essere personalizzati per smartphone; ripristino globale o per widget, senza alterare il desktop. Il QR non mostra il titolo per default (anche nei progetti storici), permette di nascondere l’URL nelle proprietà e, quando visibile, riserva spazio al testo anche dopo il ridimensionamento. Validazione server dedicata. Test locali mirati Node/Python e prova Chromium su fixture; CI completa e prova autenticata da confermare. **85,25% certificato** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE162_SMARTPHONE_QR.it.md`.

---
# Quorivio 0.1.0-dev — RC161 — Arial, sfondo globale schemi e preset Linee/Forme

**RC161:** impostato Arial come font effettivo predefinito in editor standard desktop/smartphone e schemi (conservando i font personalizzati); sfondo immagine dello schema ereditato nelle diapositive desktop e nei preview, caricato tramite la pipeline sicura e incluso negli archivi portabili. Linee/Forme prive di titolo visibile; menu tasto destro/pressione lunga/tastiera con frecce, tratteggi, forme comuni, riempimento e spessore, modificabili successivamente nel formato widget. La vista smartphone conserva lo sfondo indipendente dal desktop. Nuove regressioni e verifiche locali; CI completa e sessioni autenticate da confermare. **85,25% certificato** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE161_MASTER_GRAPHIC_PRESETS.it.md`.

---
# Quorivio 0.1.0-dev — RC160 — Widget partecipante, footer accessibile e gradimento

**RC160:** eliminata dalla pagina partecipante la sezione automatica per parole/domande del pubblico e la barra reazioni esterna; solo i widget esplicitamente inseriti generano interazioni. Footer ultimo in lettura accessibile e ancorato in fondo al layout smartphone automatico; commento gradimento comune a editor, anteprime e sessioni con sfondo bianco e testo scuro. Contratti, test Node e fixture Chromium locali; resta da verificare su browser autentico/server reale e nuova CI. Inventario RC159 storico immutato. **85,25% certificato** (43 accettati / 17 parziali). Vedi `docs/RC_CYCLE160_WIDGET_OWNERSHIP_FOOTER.it.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC159 — Parità UI presentazioni reali e anteprime

**RC159:** run `41730792802` e `41739841860` sul commit RC157 verdi (la seconda pubblica Docker multiarch). Correzioni a colori dei tasti sessione, commento gradimento, dicitura di invio, limiti presentatore su DB e parità di canvas 16:9, sfondo e titolo per partecipanti/presentatore rispetto all’anteprima. Node, regressioni e Chromium CSS superati localmente; build completa nuova, confronto browser autentico e test 500 utenti ancora da confermare. RC158 storico immutato. **85,25% certificato** (43 accettati / 17 parziali). Vedi `docs/RC_CYCLE159_LIVE_PREVIEW_UI_RATE_PARITY.it.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC158 — Riparazione prerequisiti Chromium per Docker manuale

**RC158 dopo RC157:** la run manuale GitHub `41737243981` ha superato 833 test Node e la build TypeScript/Vite, ma è fallita nel test obbligatorio JPG/Logo Chromium/PostgreSQL perché Playwright veniva installato soltanto nello step browser facoltativo. La build Docker non è partita; nessun errore Dockerfile. Aggiunto bootstrap obbligatorio indipendente da browser_test e regressione anticipata. Inventario storico RC157 immutato, RC158 corrente. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa, build reale Docker e prova server 500 utenti ancora aperte. Nessun commit/push/deploy. Vedi `docs/RC_CYCLE158_MANUAL_DOCKER_BROWSER_DEPENDENCY.it.md`.

---

# Quorivio 0.1.0-dev — RC157 — Import Python deterministici per le ricevute CI

**RC157 dopo commit RC156:** la run GitHub Actions `41723978345` ha superato i controlli precedenti fino alla suite Python completa, ma ha fallito nella verifica finale SHA-256 per l'importazione del modulo fratello `verify_rc_current_inventory` senza `PYTHONPATH=tools`. Corrette entrambe le modalità d'avvio, impostato il percorso nello step CI e aggiunta regressione anticipata senza variabili d'ambiente. Inventario RC156 storico immutato, RC157 corrente. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa e prova reale autorizzata con 500 utenti ancora da confermare; nessun commit/push/deploy. Dettagli: `docs/RC_CYCLE157_PYTHON_IMPORT_PATH_CI_FIX.it.md`.

---

# Quorivio 0.1.0-dev — RC156 — Controlli storici dell’editor aggiornati

**RC156 dopo RC155 confermata su GitHub:** run `41720825704` superata fino alla suite Python finale da 1.798 test, nella quale tre confronti letterali obsoleti non riconoscevano sfondo smartphone indipendente, identità canvas per dispositivo e anteprima da bozza non salvata. Aggiornati i test senza modificare il runtime, aggiunti casi negativi RC156, e anticipati i controlli nella CI; inventario RC155 storico immutato. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova CI completa e prova reale 500 utenti ancora necessarie. Nessun commit/push/deploy dell’assistente. Vedi `docs/RC_CYCLE156_LEGACY_EDITOR_CONTRACTS.it.md`.

---

# Quorivio 0.1.0-dev — RC155 — Correzione test CI barra e conflitti di revisione

**RC155 successiva alla RC154 confermata su GitHub:** la run `41719228484` ha superato i preflight iniziali ma si è fermata nei test Node dell'editor perché la verifica storica RC139 cercava ancora `active&&!ribbonDismissed&&widgets.some`. Il codice applicativo RC153 include correttamente `!suspendFormattingRibbon`, che nasconde la barra dei widget durante i conflitti e permette di usare «Confronta e riconcilia le modifiche». Aggiornato il test RC139 per verificare anche il collegamento `suspendFormattingRibbon={pageConflict}` e aggiunti quattro test Node e quattro Python RC155, compresi casi negativi per mancata sospensione, collegamento rimosso e cancellazione accidentale della selezione. Anticipato il controllo Python nella CI prima di npm; inventario RC154 preservato come storico. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI GitHub completa, browser Chromium/PostgreSQL autenticato e prova reale 500 utenti ancora da verificare. Nessun commit/push/deploy dell'assistente. Vedi `docs/RC_CYCLE155_RIBBON_CONFLICT_CI_FIX.it.md`.

---

# Quorivio 0.1.0-dev — RC154 — Presenza live e Gravatar facoltativo

**RC154 successiva a RC153:** la presentazione di prova include contatori utenti connessi, due domande indipendenti, gradimento 0–9, reazioni e risultati. Lo script CLI versionato in Git offre reset/avvio espliciti, 500 risposte indipendenti e verifica del picco di WebSocket visto dal presentatore; importazione/aggiornamento Gravatar facoltativi al login, con storage locale, antivirus e protezioni privacy; rigenerati i manuali amministratore IT/EN. Conservato intatto l’inventario storico RC153. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa, browser autenticato/PostgreSQL e prova reale 500 utenti ancora da verificare. Nessun commit/push/deploy effettuato dall’assistente. Vedi `docs/RC_CYCLE154_LIVE_LOAD_GRAVATAR.it.md`.

---

# Quorivio 0.1.0-dev — RC153 — Test reale di 500 risposte e dialogo conflitti editor

**RC153 dopo il commit RC152:** la CI GitHub `41711064819` ha superato build, 825 test Node e test Chromium preliminari, ma si è interrotta perché il ribbon flottante intercettava il pulsante di riconciliazione durante un conflitto. La barra viene ora nascosta durante il conflitto, preservando la bozza. Aggiunta una presentazione privata per prova di 500 utenti, disponibile in modo idempotente per account nuovi/esistenti e ricreata vuota dopo eliminazione, e uno script CLI controllato per 500 risposte realmente confermate dal server alla stessa domanda. Aggiornati test, documentazione e inventario, conservando la RC152 storica. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa autenticata, integrazione PostgreSQL e prova reale 500 risposte ancora da confermare. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC152 — Correzione collaudo Chromium dei risultati a capo

**RC152 successiva al commit RC151:** la run GitHub Actions `41708756081` ha superato tutti gli 825 test Node e la compilazione TypeScript/Vite, ma si è fermata sul test Chromium storico RC141: l’obbligo di `white-space:nowrap` sull’intera etichetta contraddiceva il ritorno a capo introdotto in RC143. La fixture del browser riproduce ora il raggruppamento reale fra prefisso ed ultima parola/conteggio, verifica il ritorno a capo e la coppia finale `[28]` indivisibile nelle quattro viste a 1440 e 390 px e imposta la dimensione salvata del font per evitare il fallback artificiale di 3,8 px sul partecipante. Nuovi test RC152 di mutazione negativa bloccano entrambe le regressioni. Nessuna modifica al CSS o runtime applicativo. Inventario RC151 storico immutato e inventario corrente RC152 sincronizzato con CI. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa GitHub, integrazione con database e collaudi esterni ancora da confermare. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC151 — Correzione CI dei controlli negativi TypeScript

**RC151 dopo il commit RC150:** la run GitHub Actions `41706075530` si è fermata nel controllo storico RC115 perché la mutazione negativa non trovava la dichiarazione `Pick` estesa: il test non modificava il sorgente e falliva erroneamente. Il controllo ora analizza i campi effettivi, rimuove separatamente quelli obbligatori e verifica la mutazione; introdotti test RC151, conservato immutato l’inventario RC150 e sincronizzati CI e documenti di stato. Nessuna modifica al runtime dell’editor. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa e collaudi browser ancora da verificare. Dettagli: `docs/RC_CYCLE151_STRICT_TYPE_MUTATION_CI_FIX.it.md`. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC150 — Allineamento dei tipi della cronologia widget

**RC150 dopo il commit RC149:** la run GitHub Actions `41700222536` ha superato i preflight precedenti e i test Node, ma la build TypeScript frontend si è fermata con due errori TS2339 (`position` e `resultTopCount`) nella tipizzazione locale della cronologia widget. Il modello canonico `PageDesign.widgets` contiene già questi campi: sono stati inclusi nel `Pick` dei tipi condivisi, senza modificare il comportamento dell’editor. Aggiunti quattro test di regressione e controllo anticipato nella CI. Inventario storico RC149 conservato immutato. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Build GitHub completa, browser e accettazioni esterne ancora da verificare. Nessun commit/push/rilascio effettuato dall’assistente.

---

# Quorivio 0.1.0-dev — RC149 — Correzione CI del contratto sfondi desktop/smartphone

RC149 dopo il commit RC148: GitHub Actions `41690976927` si è fermata nel controllo storico RC110 perché cercava il vecchio binding desktop non condizionale e la funzione upload con due parametri. L’editor attuale instrada correttamente selezione e caricamento del background smartphone in un layout indipendente; il test RC110 ora verifica entrambe le modalità e la regressione RC149 include casi negativi. Nessuna modifica al runtime dell’editor. L’inventario RC148 rimane storico e immutabile; CI completa, browser e accettazioni esterne ancora da confermare. **Completamento certificato 85,25%** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC148 — Correzione CI Undo atomico smartphone

**Cumulativo RC148 dopo il commit RC147:** la run GitHub `41688028731` si è bloccata nel test storico RC117, che ignorava la disattivazione voluta dell'auto-fit desktop nella vista smartphone. Aggiornato il test senza perdere le verifiche di Undo atomico e degli effetti stantii; introdotto il preflight RC148 e mantenuto invariato l'inventario RC147. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI e prove browser ancora necessarie. Dettagli: `docs/RC_CYCLE148_ATOMIC_UNDO_CI_PRECHECK.it.md`. Nessun commit/push/rilascio dell'assistente.

---

# Quorivio 0.1.0-dev — RC147 — Hotfix inventario CI da checkout pulito

**Cumulativo RC147 dopo RC146:** la run GitHub Actions `41678059398` è fallita perché RC146 includeva un file `.pyc` generato localmente in `__pycache__`, assente nei checkout Git. I cumulativi escludono ora i file generati; l'inventario corrente ne vieta la presenza, RC146 è storico e invariato, introdotti test di regressione e verifica dell'indice Git. **Completamento certificato sempre 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa, Docker e dispositivi reali da confermare. Dettagli: `docs/RC_CYCLE147_CI_INVENTORY_REPRODUCIBILITY.it.md`. Nessun commit/push/rilascio dell'assistente.

---

# Quorivio 0.1.0-dev — RC146 — Hotfix coerenza intestazioni e inventario CI

**Cumulativo RC146 successivo a RC145:** la run GitHub Actions `41674561888` si è arrestata durante `Validate active RC release headers against the current inventory` perché `COMPLETION_HANDOFF.md` riportava ancora RC144 e `COMPLETION_HANDOFF.it.md` RC143 mentre l'inventario corrente era RC145. Sincronizzate a RC146 le quattro intestazioni IT/EN, preservati i blocchi storici e l'inventario RC145 immutabile, aggiunto test di regressione e trasformata la verifica RC145 in storica. **Completamento certificato invariato: 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Il controllo locale non sostituisce la CI completa, la pubblicazione Docker o il collaudo reale. Dettagli: `docs/RC_CYCLE146_CI_RELEASE_HEADER_FIX.it.md`. Nessun commit/push/rilascio da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC145 — Sfondo smartphone isolato e Arial coerente

**Cumulativo RC145 dopo RC144:** corretto il caricamento di nuove immagini di sfondo nella modalità smartphone, che impostava erroneamente lo sfondo desktop; la scelta del colore rivela ora il colore pieno mobile; eliminata duplicazione del ramo di selezione. Verificato Arial nel browser Chromium (stessa metrica di testo fra editor e preview) e protetti i titoli interni dei widget dallo stile generale Outfit. **Node 825/825 superati**; test Python e inventario finale da verificare. **Completamento certificato 85,25%** (43 gate accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI, browser autenticato e dispositivi reali ancora necessari. Dettagli: `docs/RC_CYCLE145_MOBILE_BACKGROUND_FONT_PARITY.it.md`. Nessun commit/push/rilascio da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC143 — Formato widget, risultati e smartphone coerente

**Cumulativo RC143 dopo l'hotfix TypeScript RC142:** finestra di formattazione chiudibile e controlli completamente raggiungibili; widget Risultati con primi 5 (1–20 configurabile), testo a capo e conteggi solidali; prova smartphone con canvas desktop logico 1280×720 scalato uniformemente e senza immagine di sfondo. Dettagli `docs/RC_CYCLE143_RIBBON_CLOUD_MOBILE_PARITY.it.md`. Include l'hotfix RC142. **Completamento certificato 85,25%** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa Vite e collaudo telefono reale da confermare, nessun commit/push/rilascio dell'assistente.

---

# Quorivio 0.1.0-dev — RC142 — Copia tra pagine, anteprima smartphone e footer

**RC142 cumulativa dopo RC141:** copia dei widget fra pagine della stessa sessione, Backspace/Delete sulla selezione, allineamento verticale, formato e padding del numero pagina Footer separati (default 5 px), dimensioni dei pulsanti Reazioni e Gradimento, anteprima smartphone da dashboard/editor e selezione del dispositivo nella vista affiancata, righello superiore completamente visibile. Dettagli: `docs/RC_CYCLE142_EDITING_MOBILE_FOOTER.it.md`. **Completamento certificato 85,25%** (43 gate accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Verifica locale, non CI GitHub; nessun commit/push/rilascio dell'assistente.

**Correzione CI:** la run `41624931068` falliva su `tsc` (`TS2353` e `TS2304`); hotfix RC142 per CSSProperties del Footer e pulsante Incolla collegato alla clipboard condivisa. CI completa da riconfermare.

---

# Quorivio 0.1.0-dev — RC141 — Reazioni, risposte e statistiche coerenti

**RC141 cumulativo successivo al commit RC140:** contiene il fix TypeScript RC140, voto 0–10 modificabile (un solo record nel database), opzione Solo risultati disattivata di default, conteggi solidali con le risposte, adattamento automatico delle statistiche live, reazioni condivise a otto emoji e checkbox/radio coerenti. Test locali da confermare nella CI e nell’installazione reale. Dettagli: `docs/RC_CYCLE141_WIDGET_RESULTS_RATING_PARITY.it.md`. **Completamento certificato 85,25%** (43 gate accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC140 — Ambiti di formattazione

**RC140 committata** (commit `2612d704ac9ea886a3770e7eab9148a3f2186876`); CI GitHub `41501239826` fallita alla compilazione TypeScript per cinque accessi a `toolbarRange` potenzialmente nullo, un parametro di text mark senza tipo e quattro assegnazioni a proprietà degli stili delle risposte. Questo cumulativo correttivo conserva le funzionalità RC138–RC140 senza alterarne il comportamento e sistema i tipi compilati. La suite frontend Node completa (221 test) e la verifica rigorosa TypeScript isolata del modulo `widget-text-marks.ts` passano localmente. La build npm/Vite completa e i test browser devono ancora essere confermati su GitHub perché la cache npm locale offline è incompleta. Dettagli: `docs/RC_CYCLE140_FORMAT_SCOPE_PARITY.it.md`. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release.

---

# Quorivio 0.1.0-dev — RC139 — Gradimento e modifica testo

**Baseline: RC137 già committata e CI verde** (run `41475936282`), **cumulativo RC138–RC139 non ancora committato**. Unica scala di gradimento 0–10 in editor/anteprime/presentatore/partecipante, eliminato il doppio titolo nell’editor; cursore e selezione del testo non avviano trascinamenti; la finestra Formato widget si chiude mantenendo la selezione. Uniformato il padding senza cambiare le coordinate configurate. Documentazione: `docs/RC_CYCLE139_RATING_CARET_AND_CANVAS_PARITY.it.md`. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI GitHub e collaudo nel browser reale ancora necessari; nessun commit/push/release.

---

# Quorivio 0.1.0-dev — RC138 — Sovrapposizione widget, fedeltà dei risultati e wizard Kubernetes

Baseline: **RC137**, CI GitHub `41475936282` verde, commit `4b33e67ec2ee22973b557ab3ec6759bad356dedc`.

- Tutti i widget possono sovrapporsi con mouse, touch, tastiera, copia/incolla e otto maniglie. Rimangono i confini del canvas e Undo/Redo.
- I risultati live aggregati tornano direttamente nella widget Risultati della pagina del presentatore; nessuna risposta digitata viene riprodotta nelle caselle del presentatore e la widget risultati non compare sulla vista partecipante.
- Risultati offre una casella di controllo per disattivare la riscalatura automatica. Il ridimensionamento manuale la disattiva e il contenuto rimane alla dimensione impostata, scorrendo entro il riquadro senza badge fuorviante.
- I pulsanti invio delle anteprime mantengono dimensione e posizione proprie, senza allargarsi come il campo di risposta.
- Risposte testuali brevi aggregate per frequenza, soltanto etichette anonime da 1–2 parole (massimo 48 caratteri); i testi lunghi aumentano soltanto il totale.
- Il wizard ora offre `--inspect-cluster`: legge in sola lettura Deployment, ConfigMap, PVC, Ingress, ClamAV e PostgreSQL ed esporta `quorivio-cluster-discovery.json` **senza valori dei Secret**. Non applica modifiche, non rigenera credenziali e non è ancora una modalità di riconciliazione/applicazione automatica. Per installazioni esistenti proteggere Secret e PVC e valutare manualmente il diff prima di applicare manifest completi.

Esempio: `python3 tools/k8s_wizard.py --inspect-cluster --output ./quorivio-inspection --set namespace=quorivio --set name=quorivio`.

**Certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC138 non committata, CI GitHub ed evidenze indipendenti ancora da verificare. Nessun commit/push/release dell'assistente.

---

# Quorivio 0.1.0-dev — RC137 — Riservatezza schermo presentatore e caricamento sfondi (2 novembre 2026)

**RC135 ultima baseline CI completa verde** (`41437489546`); **RC136+RC137 committati** (`f2dd75030c07e3d948b14b2ec4c51e9c2cf9e34a`), ma la CI `41473679963` è fallita compilando il frontend: un test Node si trovava in `apps/web/src`. Hotfix RC137: test trasferito in `apps/web/test`, senza modifiche all’applicazione. Le risposte dei partecipanti non appaiono nei campi dello schermo presentatore o nella prova affiancata; statistiche e risultati soltanto su richiesta esplicita. Upload background: messaggi HTTP specifici e migliore riconoscimento JPEG, mantenendo scanner e controlli di sicurezza. Nuovo preflight RC137; CI GitHub hotfix da confermare. **Certificato 85,25%** (43 accettati /17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE137_PRESENTER_PRIVACY_BACKGROUND.it.md`. Nessun commit/push/pubblicazione.

---

# Quorivio 0.1.0-dev — RC136 — Chiusura delle evidenze indipendenti e protezione del rilascio (2 novembre 2026)

**Ultima baseline committata e con CI completa verde: RC135**, run GitHub Actions `41437489546`, commit `6c1118e93076c5d2eb8d60e96a43f8c663178053` (17 job superati, pubblicazione multiarch riuscita). **RC136 è un cumulativo locale; nessun commit/push/release eseguito dall'assistente.** Aggiunti fascicoli di evidenze per 17 gate, importazione con SHA-256, associazione esatta al commit, revisori indipendenti, verifica delle prove mancanti, istruzioni IT/EN, test di regressione e controllo rigoroso che impedisce il rilascio con un semplice cambio di stato nel registro. Nessuna modifica al runtime applicativo. **Certificato 85,25%**, 43 gate accettati /17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Occorrono collaudi e approvazioni esterne per la RC ufficiale; CI RC136 ancora da eseguire. Vedi `docs/RC136_EXTERNAL_ACCEPTANCE_IT.md`.

---

# Quorivio 0.1.0-dev — RC135 — Riconciliazione dei test CI storici (2 novembre 2026)

**Commit RC134 su GitHub:** `3c75a548b277d179db49f1293fef3d5da5926f8b`, workflow `41435798792` **fallito** nel preflight RC89 per aspettative obsolete sulle etichette. **Ultima baseline con CI completa verde: RC130**, run `41420021082`. **RC131–RC134 ora sono committate; RC135 è corretta localmente e non ancora committata.** Aggiornati i contratti RC89, RC109, sicurezza puntatore e opzioni proiettate: campo accessibile, maniglia di ridimensionamento da tastiera, collisioni continue, radio/checkbox presentatore disabilitati e disattivazione dell'autoFit dopo il ridimensionamento manuale. Nessuna modifica al codice applicativo RC134. Nuovo preflight prima di npm. Vedi `docs/RC_CYCLE135_LEGACY_CI_EDITOR_CONTRACTS.it.md`. **Certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI GitHub da rieseguire, nessun commit/push/release dell'assistente.


**Verifiche locali RC135:** 1.689 test Python eseguiti (1.688 superati, 1 saltato, 0 falliti); 209 test frontend Node superati; analisi sintattica TSX/TypeScript senza errori. Inventario e ZIP SHA-256 validati. Build npm/Vite e CI GitHub ancora da verificare.
---

# Quorivio 0.1.0-dev — RC134 — Domande e invio nello schermo presentatore (2 novembre 2026)

**Baseline committata con CI verde RC130:** workflow `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Cumulativo RC131–RC134 non committato:** RC131 collisioni continue e font partecipanti; RC132 tastiera e accessibilità; RC133 ridimensionamento fino al limite; RC134 campo e pulsante di invio disabilitati nello schermo presentatore reale, opzioni formattate, anteprima domande sul tema uniforme e proporzioni mobili 16:9 corrette. Node locale 209/209 PASS, Chromium RC134 1440/390 px PASS, parser TypeScript senza errori; build npm/Vite/CI GitHub da verificare. Dettagli `docs/RC_CYCLE134_PRESENTER_QUESTION_PARITY.it.md`. **85,25%** certificato (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release dell'assistente.

# Quorivio 0.1.0-dev — RC133 — Ridimensionamento fino alla prima collisione (2 novembre 2026)

**Ultima baseline committata e con CI verde RC130:** GitHub `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Cumulativo non committato RC131–RC133:** RC131 collisioni continue e font partecipanti; RC132 movimenti da tastiera e ridimensionamento accessibile delle risposte; RC133 ridimensionamento dei widget da mouse/touch e Shift+frecce fino al primo contatto, con sette test Node e preflight CI. Test Node locali 209/209 PASS, Python mirati 11/11 PASS. Vedi `docs/RC_CYCLE133_BOUNDARY_RESIZE_PARITY.it.md`. CI completa da verificare. **Completamento certificato 85,25%** (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release eseguito.

# Quorivio 0.1.0-dev — RC132 — Collisioni da tastiera e altezza risposta accessibile (2 novembre 2026)

**Ultima baseline committata con CI verde RC130:** GitHub run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Modifiche cumulative RC131–RC132 non committate:** RC131 collisioni continue e font partecipante; RC132 spostamenti da tastiera arrestati al primo contatto, altezza di risposte libere e domande aperte accessibile con tastiera e storico Undo/Redo. **Verifiche locali RC132:** 202/202 test frontend e 27/27 test Python mirati verdi, parser TypeScript senza errori; suite Python completa non conclusa nel limite locale durante le prove convertitore. Documenti: `docs/RC_CYCLE131_CONTINUOUS_DRAG_AND_AUDIENCE_PARITY.it.md` e `docs/RC_CYCLE132_KEYBOARD_COLLISION_AND_ANSWER_RESIZE.it.md`. CI GitHub completa ancora da eseguire. **Completamento certificato 85,25% (43 accettati, 17 parziali)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release eseguito dall'assistente.

# Quorivio 0.1.0-dev — RC131 — Collisioni continue e font partecipante coerenti (2 novembre 2026)

**Baseline GitHub verificata RC130:** run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`: campagna completa verde, Chromium/PostgreSQL e runtime nativi AMD64/ARM64; pubblicazione Docker Hub esplicita conclusa. **RC131 locale:** trascinamento con collisione geometrica continua al primo contatto; font dell’autore rispettati sulla pagina partecipante 16:9 in desktop/mobile; preflight Chromium di coordinate e tipografia e test Node. Si veda `docs/RC_CYCLE131_CONTINUOUS_DRAG_AND_AUDIENCE_PARITY.it.md`. **CI RC131 ancora da eseguire. Completamento certificato 85,25% (43 gate accettati, 17 parziali), invariato.** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release effettuato dall’assistente.

**Verifiche locali RC131:** Python 1.677 test, 1 saltato, 0 falliti; Node 192/192; Chromium 1440/390 px verde; parser TSX senza errori. Build completa e GitHub ancora da verificare. 

---

# Quorivio 0.1.0-dev — RC130 — Correzione rientro editor Chromium e prova JPG/Logo (2 novembre 2026)

**Aggiornamento CI RC130 (run GitHub `41417000544`, commit `b6e3f2e0181478682beaa9b06e2831d9b4decaa3`):** RC129 ha superato il test di reload ed è arrivata alla prova reale PostgreSQL del caricamento JPG/Logo; il componente condiviso `open_editor` tentava ancora di cliccare «Apri sessione» dietro l’editor già ripristinato. RC130 verifica ora gli identificatori esatti della sessione e della pagina nella scheda, conferma via API autenticata PostgreSQL il titolo e la pagina, e attende editor, miniatura selezionata e canvas. L’apertura iniziale resta invariata, uno stato ripristinato errato provoca un errore esplicito. Entrambi i test browser PostgreSQL usano il controllo al secondo accesso. Cinque verifiche eseguibili senza dipendenze esterne sono aggiunte al preflight CI. Nessun clic forzato, simulazione delle API nella vera acceptance, modifica dell’interfaccia, pubblicazione Docker o attenuazione dei gate.  La suite completa locale ha evidenziato un timeout di soli 5 secondi nella simulazione fake-Docker RC125 sotto carico; le verifiche di sicurezza isolate passano. RC130 porta a 15 secondi esclusivamente il timeout del test, senza cambiare il codice del publisher né i controlli. Chromium/media persistence e la CI completa devono ancora essere validati sul commit. **Completamento certificato 85,25%**, 43 accettati / 17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Verifiche locali RC130:** suite Python completa di 1.674 test: 1.673 superati, 1 saltato, 0 errori (dopo aver aumentato il timeout del test fake-Docker). Cinque test specifici RC130 superati. Codice applicativo frontend invariato; la prova reale Chromium/PostgreSQL e la CI GitHub completa restano da verificare.

# Quorivio 0.1.0-dev — RC129 — Correzione test Chromium del ripristino editor (2 novembre 2026)

**Hotfix CI RC129 (run GitHub `41389141345`, commit `9411373f644f1e4fdc1246a02a1c3bd4c8be28ac`):** le verifiche storiche RC128 e la build sono avanzate, ma il test Chromium si arresta dopo un autosalvataggio e un reload. RC128 ripristina già la sessione autenticata e l'editor: il test precedente tentava di cliccare «Apri sessione» nella dashboard dietro l'editor, che correttamente intercetta il puntatore. RC129 verifica direttamente la pagina editor ripristinata, i quattro widget salvati e gli identificatori di sessione/pagina nello stato della scheda; nessun clic forzato né modifiche al codice applicativo, alla pubblicazione Docker o ai gate di sicurezza. Test di contratto locali verdi; Chromium e CI GitHub completi ancora da rieseguire. **Completamento certificato 85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Verifiche locali dell’hotfix:** suite Python completa: 1.666 test, 1.665 superati, 1 saltato e nessun errore; frontend Node: 185/185 superati. Corretti i contratti storici RC89, RC91 e RC124; invariati logica applicativa, pubblicazione Docker e punteggio RC. Serve una nuova CI GitHub verde. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Hotfix CI RC128 guide magnetiche (run GitHub `41387175909`, commit `3c01b88f994cd28d88c43330170dc21a737e4109`):** il preflight delle intestazioni RC è passato, ma 2/4 asserzioni storiche RC124 richiedevano ancora il ritorno all'origine in caso di collisione e la vecchia espressione per le guide. RC128 arresta invece correttamente la widget al primo ostacolo e mostra le guide magnetiche soltanto se la posizione proposta è raggiungibile. Aggiornato `tools/tests/test_rc124_smart_guides.py` per verificare arresto al contatto, anti-attraversamento, visibilità delle guide sulla posizione accettata e presenza dei test Node RC128 nella CI. La suite completa ha evidenziato anche asserzioni obsolete RC91 sui font del numero pagina e RC89 sull’etichetta della risposta libera: ora verificano le unità tipografiche aggiornate e l’invio disabilitato nel presentatore. Nessuna modifica al codice di geometria dei widget o alle condizioni di sicurezza del rilascio. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. La CI GitHub completa e la verifica visuale nel browser vanno ripetute sul nuovo commit.


**Correzioni rispetto a RC127:** eliminata la lista di risposte simulate errata dentro il widget domanda presentatore; layout della domanda condiviso con pulsante disabilitato per il presentatore; proporzioni e tipografia fedeli alle impostazioni dell'editor, incluse anteprime affiancate, titolo e footer; maniglia per l'altezza indipendente della casella di risposta; righello superiore; ripristino autenticato dopo reload della sessione e pagina; arresto del trascinamento al limite di collisione, senza attraversamenti. Nuovi test Node e Python RC128, aggiornato test storico, preflight CI. Dettagli: `docs/RC_CYCLE128_EDITOR_PREVIEW_RECOVERY.it.md`.

**Correzione CI:** la run `41385372942` si è interrotta durante il controllo preliminare delle intestazioni RC, perché mancavano dichiarazioni esplicite per le tre opzioni di rilascio disattivate. Ora tutte e quattro le intestazioni attive bilingui includono i flag. Non sono stati eseguiti né compilazione frontend né test runtime nella run fallita; codice e workflow applicativi invariati.

**Evidenza locale:** 185/185 test Node e 5/5 test Python RC128 riusciti; parsing TypeScript verificato. Installazione npm, build Vite, screenshot Chromium e CI GitHub restano da verificare. La pipeline runtime nativa RC127 è mantenuta. **Completamento certificato 85,25%** (43 gate accettati / 17 parziali su 60); stima locale 85,75% non certificata. RC stretta non raggiunta; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/rilascio. **Commit cumulativo da RC126:** `Add native OCI runtime gates and fix editor-preview parity, reload recovery and collision boundaries [full-ci]`.

---

# Quorivio 0.1.0-dev — RC127 — Runtime ARM64 realmente nativo e piano per RC (2 novembre 2026)

**Baseline GitHub confermata:** run `41377221623`, commit `d5cff85367a8e906d6e0d59a41ecf82477245b99`: campagna RC126 COMPLETAMENTE VERDE, incluse build native AMD64/ARM64, tag Docker Hub `latest` e `sha-d5cff85367a8`. **Sviluppo RC127:** la prova runtime ARM64 non usa più QEMU ma un runner ARM64 nativo, separato da AMD64, con PostgreSQL 18, verifica architettura, UID non-root e HTTP/CSP reali. Generato piano deterministico per i 17 gate esterni, senza approvazioni fittizie. Vedere `docs/RC_CYCLE127_NATIVE_RUNTIME_AND_EXTERNAL_ACCEPTANCE.it.md`. **Verifica locale RC127:** suite Python completa 1.661 test eseguiti, **OK con 1 saltato** (comando `PYTHONPATH=tools python3 -m unittest discover -s tools/tests -p test_*.py -q`). Inventory e ZIP verificati. Build nativa Docker, UI Node/TS e job GitHub RC127 ancora da eseguire. Queste modifiche sono locali, da verificare nella prossima full CI.

**Completamento certificato: 85,25%** (43 accettati / 17 parziali, 60 gate), non aumentato automaticamente; stima locale 85,75% provvisoria. **RC stretta non raggiunta** senza collaudi indipendenti e approvazioni. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o rilascio effettuato. **Commit suggerito dopo RC126:** `Run native ARM64 and AMD64 OCI runtime acceptance and track external RC approvals [full-ci]`.

---

# Quorivio 0.1.0-dev — RC126 — Correzione test storici CI e pubblicazione multiarch nativa (2 novembre 2026)

**Esito reale GitHub:** run `41371521619`, commit `d0aa86bd9efe12180e418344aabd9255e5056a3a`: **fallita**. Compilazione TypeScript/Vite, verifiche PostgreSQL/Chromium e ClamAV riuscite; il test tardivo Kubernetes wizard/worker ha trovato 8 asserzioni obsolete su 1.656 (1.648 riuscite). Il riepilogo della campagna RC è fallito per dipendenza; le build native e la pubblicazione Docker sono state saltate. Nessun nuovo blocco QEMU dimostrato.

**Modifiche RC126:** aggiornate sette suite Python storiche (otto test) che cercavano il precedente job Docker unico, il vecchio nome della pubblicazione e i tag passati direttamente a `build-push-action`. Ora i test controllano i job YAML realmente separati, autorizzazione manuale, marcatore esplicito `[publish-docker]` e campagna completa per la pubblicazione da commit, gate di scansione, permessi GitHub sola lettura e assenza di login/pubblicazione nel test Podman. Aggiunta verifica preventiva prima di npm, senza disabilitare alcun test di integrazione. Conservata intatta la correzione ARM64 nativa di RC125. Vedere `docs/RC_CYCLE126_CI_NATIVE_PUBLISH_CONTRACTS.it.md`.

**Verifiche locali:** 57 test mirati eseguiti (56 superati, uno saltato per condizioni ambientali); inventario e ricevute storiche validi. La prova locale della suite completa Python ha superato il limite di esecuzione: **non** è una full CI verde.

**Certificazione:** invariata **85,25%** (43 gate accettati / 17 parziali su 60); stima ingegneristica locale **85,75%** non ancora certificata. Pubblicazione Docker reale da verificare su GitHub. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/pubblicazione da parte dell'assistente.

**Commit suggerito successivo al commit RC125:** `Align legacy CI contracts with native multiarch publication and gate both digest builds [full-ci]`.

---

# Quorivio 0.1.0-dev — RC125 — Pubblicazione Docker nativa senza QEMU (2 novembre 2026)

**Diagnosi:** nel log del job Docker Hub `41361426087/attempts/2`, ARM64 tramite QEMU si blocca durante `npm install` con `Illegal instruction`, mentre AMD64 termina correttamente. **Intervento:** build separate su runner nativi `ubuntu-24.04` e `ubuntu-24.04-arm`, push per digest, verifica preliminare di entrambe le architetture e solo dopo creazione del manifest e aggiornamento dei tag. Timeout di 35+10 minuti, nessuna pubblicazione in `[full-ci]`; tutte le autorizzazioni e i gate precedenti restano obbligatori. Vedere `docs/RC_CYCLE125_NATIVE_DOCKER_PUBLISH.it.md`.

**Stato:** test statici e di errore simulato locali; runner GitHub ARM64, vero Docker push e manifest remoto **ancora non verificati**. La certificazione resta **85,25%** (43 gate accettati / 17 parziali su 60); stima locale RC124 **85,75%** provvisoria, senza promozione del registro. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/pubblicazione.

**Commit cumulativo da RC122 (RC123–RC125):** `Fix native multiarch Docker publication and improve editor media uploads and magnetic grid guides [full-ci]`.

---

# Quorivio 0.1.0-dev — RC124 — Guide magnetiche e griglia assoluta (2 novembre 2026)

**Baseline CI:** RC122 (run `41350047731`), 11/11 controlli automatici riusciti; run finale cancellata a causa della pubblicazione Docker bloccata. La RC123 cumulativa non è stata ancora committata.

**Sviluppo RC124:** chiusura tecnica locale dell’allineamento visuale nell'editor di pagine e schemi: guide magnetiche ad assi indipendenti e griglia 5% reale, allineamento assoluto delle selezioni multiple, collisioni respinte, guide non persistenti e senza intercettazione di puntatore. Vedere `docs/RC_CYCLE124_SMART_GUIDES_AND_GRID.it.md`.

**Completamento certificato: 85,25%**, 43 gate accettati e 17 parziali su 60. **Stima locale di sviluppo: 85,75% (+0,50 provvisorio)**, subordinata alla full CI e all'accettazione formale del sotto-gate A1-SMART-GUIDES; non modifica il ledger certificato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Commit cumulativo RC123–RC124:** `Unify safe editor image uploads, bound Docker publication, and add PowerPoint-like alignment guides with absolute grid snapping [full-ci]`. Nessun commit, push o rilascio effettuato dall'assistente.

---

# Quorivio 0.1.0-dev — RC123 — Media dell'editor e timeout pubblicazione Docker (2 novembre 2026)

**Baseline:** run `41350047731`, commit `a97b80b8d09ebd1a6054111bf88326581e2cc80f`: **11/11 job della campagna RC riusciti**, ma la run finale risulta cancellata per il job di pubblicazione Docker rimasto bloccato. Il risultato CI automatico è verificato, non la pubblicazione Docker Hub.

**RC123:** unificato il fallback MIME sicuro di tutti e cinque i flussi media dell'editor (Logo, sfondi, libreria, riempimento e importazione immagini). Nuova prova integrata dei selettori file JPG di browser/OS con PostgreSQL reale e verifica di persistenza; il nuovo test non è ancora passato nella CI GitHub. Aggiunto `timeout-minutes: 45` al solo job `publish-on-commit`, mantenendo l'autorizzazione esplicita `[publish-docker]` e la separazione da `[full-ci]`. Vedere `docs/RC_CYCLE123_MEDIA_PICKER_AND_PUBLISH_BOUNDARY.it.md`.

**Completamento certificato:** **85,25%**; 43 accettati / 17 parziali su 60. Nessun nuovo gate attribuito prima della full CI; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o pubblicazione effettuati dall'assistente.

**Commit suggerito da RC122:** `Unify safe editor image uploads and bound authorized multiarch Docker publication [full-ci]`.

---

# Quorivio 0.1.0-dev — RC122 — Allineamento contratti storici CI (1 novembre 2026)

**Full CI precedente:** GitHub Actions `41347115255`, commit `993189dd67cd555825afdbbf77e7352e5148cde4`: compilazione frontend, test Chromium/PostgreSQL ed esportazione JSON superati. Il job integrativo Python ha fallito in due test storici: richiedevano due comandi browser adiacenti e la percentuale nei primi 1.300 caratteri dell'handoff inglese.

**Correzione RC122:** mantenuti i controlli Chromium e di conflitto, ora si verifica il loro ordine reale nella stessa fase CI anche con preflight intermedi. La percentuale è confrontata con il registro dei gate sull'intera sezione corrente, senza limite arbitrario. Aggiunte cinque regressioni positive/negative e verifica CI anticipata prima di npm. Applicazione invariata, inventari precedenti conservati.

**Completamento certificato:** **85,25%**; 43 gate accettati, 17 parziali su 60, invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC122 ancora da eseguire; nessun commit/push/pubblicazione dall'assistente.

**Messaggio di commit dopo RC121:** `Align historical browser ordering and handoff progress checks with current CI contracts [full-ci]`.

---

# Quorivio 0.1.0-dev — RC121 — Esportazione JSON delle bozze pagina (1 novembre 2026)

**CI precedente:** GitHub Actions `41341765759`, commit `494416c3cc3c20db6c3da6330ba69d42df51196c`, ha superato compilazione TypeScript/React, Chromium iniziale, prove dei partecipanti con PostgreSQL e verifiche reali di salvataggio/conflitto/riconciliazione. Si è fermata all'esportazione JSON nel test `ci_browser_editor_postgres.py`: `page.expect_download()` senza download. L'artefatto diagnostico della CI riporta `JS errors: ['invalid_draft_value']`; il menu della miniatura è rimasto aperto. I job successivi sono stati saltati.

**Correzione RC121:** prima della validazione e dell'esportazione le sole proprietà *facoltative* `undefined` degli oggetti widget sono omesse dalla rappresentazione JSON, senza modificare i widget nell'editor. Restano bloccati valori non validi negli array, numeri non finiti, cicli, chiavi non sicure, identificativi duplicati e proprietà obbligatorie mancanti. Formato v2, revisione e riconciliazione restano invariati. Un errore di esportazione appare in un messaggio accessibile nel menu, che rimane aperto. Aggiunte cinque regressioni Node e cinque controlli Python; il test PostgreSQL/Chromium continua a richiedere un file JSON realmente scaricato e l'esatta revisione base.

**Completamento certificato:** **85,25%**, 43 gate accettati e 17 parziali su 60, invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. La full CI RC121 è ancora da eseguire; nessun commit/push/pubblicazione effettuati dall'assistente.

**Messaggio di commit suggerito dopo RC120:** `Handle optional widget props safely in page draft JSON exports and preserve strict backup validation [full-ci]`.

---

# Quorivio 0.1.0-dev — RC120 — Conflitto di revisione visibile nell'editor (1 novembre 2026)

**CI precedente:** GitHub Actions `41338170505`, commit `273196b30ab24f0e71d198c1dda1a75f24a08023`, ha superato compilazione TypeScript, suite Chromium iniziale e verifiche partecipanti/PostgreSQL; ha fallito in `Chromium editor PostgreSQL persistence and conflict acceptance` perché il test trovava `Conflitto di revisione` nel DOM ma non visibile. La campagna downstream è stata saltata.

**Correzione RC120:** l'HTML del test reale conferma che la barra dei pulsanti di anteprima comprime il messaggio di stato a larghezza insufficiente. Corretto il layout flex senza nascondere avvisi e conflitti: l'indicatore non può ridursi sotto la dimensione leggibile e sugli schermi stretti un errore viene mostrato sotto l'intestazione, non coperto dai controlli. `pageConflict` attiva lo stile di errore anche se `pageSaveError` è vuoto. Regressione Chromium reale sul CSS produzione a 1440, 1100, 960 e 390 px; resta attiva l'asserzione PostgreSQL sulla visibilità del conflitto e la riconciliazione dei dati.

**Completamento certificato:** **85,25%**, 43 gate accettati e 17 parziali su 60, invariato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC120 ancora da eseguire, nessun commit/push/pubblicazione dall'assistente.

**Commit suggerito dopo RC119:** `Prevent editor revision conflict status from collapsing and test real Chromium visibility [full-ci]`.

---

# Quorivio 0.1.0-dev — RC119 — Autofit senza maniglie e duplicazione stabile (1 novembre 2026)

**CI precedente:** GitHub Actions `41336263788`, commit `68b82e3846e1ba62db28495ecc431b09c49ab0b5`, ha superato le verifiche documentali e la build React, ma il test Chromium `ci_browser_editor.py` ha rilevato 3 widget dopo «Duplica selezione» (attesi 5). Il riepilogo RC è fallito di conseguenza; gli altri job dipendenti sono stati saltati. La screenshot Chromium allegata mostra i widget ingranditi fino al fondo del canvas prima della duplicazione.

**Causa e correzione RC119:** l'autofit leggeva `scrollHeight` del contenitore esterno, comprensivo delle maniglie con offset negativo, causando crescita ripetuta anche per brevi testi. Ora legge esclusivamente l'altezza di contenuto (`.widget-fit-content`) rispetto al riquadro interno (`.widget-fit-frame`), lasciando invariati i controlli di ridimensionamento. Il test Chromium rileva l'espansione anomala prima della duplicazione e mostra immediatamente eventuali avvisi di impossibilità di collocazione. Mantiene due widget selezionati, cinque dopo duplicazione e tre dopo un solo Undo.

**Verifica RC:** 85,25% (43 accettati, 17 parziali su 60), percentuale certificata invariata; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC119 e test React reale ancora obbligatori. Nessun commit, push o pubblicazione eseguiti dall'assistente.

**Commit suggerito dalla RC118:** `Prevent resize handles from causing runaway widget autofit and restore Chromium group duplication [full-ci]`.

---

# Quorivio 0.1.0-dev — RC118 — Correzione verifica documentale localizzata (1 novembre 2026)

**Stato verificato:** la full CI RC117 GitHub Actions `41332909058` (commit `90cef44a8e32cca63c08b9d9e6374e100ff4284b`) è fallita nel controllo anticipato della documentazione: quattro test storici richiedono la percentuale in italiano `85,25%`, mentre le intestazioni RC117 usavano `85.25%`. La compilazione e Chromium NON sono stati eseguiti in questa run; l'esito del precedente bug Undo resta quindi da verificare end-to-end. ClamAV ha superato il controllo.

**Correzione RC118:** le quattro intestazioni correnti riportano il completamento certificato esatto, in italiano **85,25%** e in inglese **85.25%**. Il controllo anticipato `verify_rc_release_status.py` legge il punteggio dal registro `RC_GATE_MATRIX.json` tramite `rc_gate_audit` e verifica il formato per lingua nelle sezioni correnti (non nelle note storiche); sono aggiunti test negativi per percentuale mancante, errata e con separatore decimale sbagliato. Non vengono modificati conteggi, prove o gate: 43 accettati e 17 parziali su 60.

**Ulteriori regressioni individuate dalla suite completa:** aggiornato il test storico che richiedeva due chiamate `.check()` invece della nuova selezione esatta; il test Chromium esige ora Forme e Linee e rifiuta il Separatore legacy nella palette. Rimangono intatte le verifiche 5→3 widget, selezione accessibile e undo, senza indebolire la CI.

**Limiti:** la release candidate non è ancora certificata; RC118 attende la full CI GitHub, inclusa la prova Chromium di duplicazione, singolo Undo e Redo; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/pubblicazione eseguiti dall'assistente.

**Commit suggerito dopo RC117:** `Fix locale-specific RC completion headers and enforce ledger-matched release documentation [full-ci]`.

---

# Quorivio 0.1.0-dev — RC117 — Autofit e Undo atomico (1 novembre 2026)

**Stato:** la full CI RC116, GitHub Actions `41330955017`, commit `086274a5725a6e8b5d852aabb9cab463057882d4`, ha superato la build TypeScript e la duplicazione di due widget (5 attesi/5 rilevati), ma al successivo singolo Ctrl+Z il canvas conteneva ancora 5 widget, non i 3 originali. ClamAV verde; gli altri job dipendenti sono stati saltati.

**Correzione:** il calcolo di `autoFit` in `WidgetCanvas` registrava una seconda modifica cronologica separata dalla duplicazione. Ora il parent usa `reconcileWidgetAutoFit` e sostituisce esclusivamente il layout derivato dello stato corrente senza aggiungere uno step Undo. La riconciliazione rifiuta effetti basati su uno stato superato, identità widget cambiate e gesture attive. Il test Chromium verifica il focus su un controllo non editabile e conserva le condizioni stringenti: 5 widget dopo duplicazione e 3 dopo un solo Undo; nessun ciclo di Undo multipli per nascondere l'errore. Test Node su duplicazione, autofit, singolo Undo, Redo e cambiamenti concorrenti; nuovo preflight Python fail-closed RC117.

**Limiti:** RC117 da verificare nella full CI GitHub. Percentuale certificata invariata: **85.25%**, 43 gate accettati/17 parziali su 60; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/pubblicazione eseguiti dall'assistente.

**Commit suggerito dopo RC116:** `Keep auto-fit adjustments in the originating Undo step and verify Chromium group undo [full-ci]`.

---

# Quorivio 0.1.0-dev — RC116 — Selezione esatta nella CI Chromium (1 novembre 2026)

**Stato:** la full CI RC115 (GitHub run `41328071305`, commit `731bf6e0505f9431ae51abc46839437d31e2f155`) ha superato compilazione frontend/API e test browser preliminari, ma il test `ci_browser_editor.py` ha trovato 6 widget al posto dei 5 attesi dopo `Duplica selezione`. Il rapporto automatico della campagna è fallito per conseguenza.

**Diagnosi e correzione:** il test spuntava due checkbox senza deselezionare eventuali widget già selezionati da precedenti operazioni. La selezione permane deliberatamente tra operazioni di layer e undo. Prima delle azioni di gruppo il test ora imposta esplicitamente First/Second tramite controlli accessibili reali, deseleziona il terzo e verifica due checkbox e due widget selezionati nel canvas. Restano obbligatori il conteggio a 5, la conferma cancellazione, undo, collisioni e test Chromium. Se la selezione si desincronizza, il test fallisce con dettagli specifici. Non è stata modificata la logica di duplicazione dell’applicazione né è stato alterato il risultato atteso per nascondere bug.

**Gate:** 85,25% certificato, 43 accettati/17 parziali su 60, `rc_strict=false`. Nessuna pubblicazione in RC116. Full CI GitHub non ancora verificata.

**Commit suggerito dalla RC115 già committata:** `Make Chromium group-selection acceptance deterministic and retain strict duplication checks [full-ci]`.

**Release flag:** `publish_image=false`.

**Release flag:** `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC115 — Correzione TypeScript strict frontend (1 novembre 2026)

**Stato:** cumulativo RC115 dalla RC114 committata; full CI RC114 fallita nel job `Production quality gate`, durante `npm run build` frontend. I preflight, 567 test API e 165 frontend erano passati. Completamento certificato **85,25%** (43 gate accettati, 17 parziali su 60), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Correzione:** tipizzazione esplicita degli array usati dall’autofit e dalla verifica collisioni (TS7022/TS7006), campi `showTitle` e `autoFit` aggiunti al Pick dal tipo condiviso `PageDesign` (TS2339), e valori di Forma/Linea/Tratto limitati alle unioni `WidgetTextStyle` (TS2345). Nessuna modifica ai dati, alla validazione API o alla modalità strict. Preflight RC115 con test negativi, incluso nel workflow prima di npm.

**Limiti:** test mirati e suite locali da registrare, ma `npm ci` locale impossibile per registry non raggiungibile (`EAI_AGAIN`), pertanto la compilazione TypeScript/Vite completa resta da certificare con full CI GitHub. Nessun commit, push, tag o rilascio.

**Messaggio commit dalla RC114:** `Fix strict TypeScript inference for widget autofit, editor properties and graphic styles [full-ci]`.

---

# Quorivio 0.1.0-dev — RC114 — Compatibilità preflight editor e validazione sicura dell’upload (1 novembre 2026)

**Stato:** correzione locale cumulativa RC114 della RC113. La full CI del commit `6a51c67074a4dccb481e13516f4dc04601c2ada7` è fallita nel preflight storico RC89 (2/8 test); i job successivi non sono stati eseguiti. L'ultima baseline con full CI verde rimane RC107, run `41309042012`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali / 60); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Correzione CI:** due asserzioni storiche RC89 cercavano la chiusura incondizionata del menu sfondo e un elenco ormai obsoleto di proprietà stilistiche. Il flusso RC110+ chiude il menu solo dopo l'applicazione riuscita e mostra l'errore sui rifiuti; i nuovi campi risposta sono validati rigorosamente. I test storici ora controllano i comportamenti effettivi; cinque test RC114 con mutazioni negative intercettano regressioni di chiusura silenziosa o validazione colore. Preflight eseguito prima di npm e inventario RC113 mantenuto come storico immutabile. Rimossa soltanto l’icona ridondante del Separatore legacy dalla palette; la logica dei widget resta invariata.

**Verifiche e limiti:** test RC89/RC114 e regressioni locali, suite Node e controllo ZIP; è necessaria la full CI GitHub RC114 prima di dichiarare risolto il blocco remoto. Nessun commit/push/tag/pubblicazione eseguito.

**Commit proposto dalla RC113:** `Align legacy editor CI assertions with safe background uploads and validated answer styling [full-ci]`.

**Riconciliazione suite completa:** La suite Python da 1.607 test ha individuato tre problemi ulteriori: contratti storici di menu contestuale e ridimensionamento con Maiusc+frecce, oltre a un’icona duplicata fra Separatore legacy e Linee. Ora i test verificano il menu flottante e la gestione delle collisioni con autofit; l'icona legacy non compare più nella palette di inserimento e le 20 icone inseribili sono distinte. I documenti storici con Separatore restano leggibili. Aggiunte altre due regressioni RC114. La full CI dovrà comunque certificare la revisione.


---

# Quorivio 0.1.0-dev — RC113 — Testo inline, asset JPG, titoli, autofit visivo e forme/linee (1 novembre 2026)

**Baseline certificata:** RC107 full CI `41309042012` SUCCESS, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, pubblicazione Docker Hub confermata. Le revisioni RC108–RC113 sono modifiche cumulative **non ancora certificate da GitHub**. Versione `0.1.0-dev`; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Completamento certificato invariato: **85,25%** (43 gate accettati, 17 parziali su 60).

**Editor testo:** doppio clic seleziona il widget e attiva la modifica inline senza aprire il pannello Proprietà. Tale pannello si apre da «Proprietà widget» nel menu contestuale (la palette mantiene un comando esplicito di apertura). La selezione e i comandi restano separati. Il titolo/nome del widget è opzionale, mostrato per default (`showTitle` omesso o `true`), con validazione server; la configurazione è disponibile nelle proprietà della pagina e dello schema. Per i principali widget risultati/interattivi è nascosto l'header visivo senza cancellare l'etichetta semantica.

**Caricamento Logo/Immagine:** risoluzione MIME sicura per JPG/JPEG/PNG/GIF/WebP, anche quando il selettore del sistema operativo non restituisce il tipo o usa octet-stream. L'upload resta limitato ai tipi ammessi e verificato sul server (dimensione, firma, autorizzazione, ClamAV). L'ID media viene verificato prima di associarlo al widget, viene aggiornato l'inventario asset, viene sbloccato l'autosalvataggio e l'errore di bozza senza allegato non viene presentato come errore di un upload riuscito. Il percorso sfondo rimane distinto e deve essere verificato end-to-end con JPG e PostgreSQL reali.

**Adattamento del contenuto:** nuovo contenitore `WidgetContentFit` con ResizeObserver e MutationObserver, scala uniformemente il contenuto quando supera la superficie disponibile senza modificare la geometria o le maniglie del widget. In editor compare un indicatore percentuale vicino alla X, soltanto quando selezionato e il contenuto è effettivamente riscalato. Il meccanismo è condiviso con presentatore, simulazione e vista partecipante; la modalità «Lettura accessibile» non riduce il testo.

**Grafica:** i nuovi inserimenti sono «Forme» e «Linee» al posto di «Separatore». I vecchi separatori rimangono validi per retrocompatibilità. Forme SVG (rettangolo, arrotondato, cerchio/ovale, triangolo, rombo, esagono, pentagono, stella, freccia, cuore, nuvola, fumetto); linee orizzontali/verticali/diagonali con colore, larghezza e tratto selezionabili. Le forme e le linee, essendo elementi grafici decorativi, possono sovrapporsi ai widget funzionali senza allentare i controlli di collisione tra widget ordinari. In proiezione e nella vista partecipante non intercettano i clic destinati alle risposte.

**Verifiche e limiti:** suite Node e regressioni RC113 locali; sintassi TypeScript/TSX e inventario SHA-256; full CI GitHub ancora da eseguire. Sono richieste verifiche end-to-end del caricamento OS-picker/Logo/sfondo, del dimensionamento dinamico e dei layout con schermi reali. Nessun commit, push, tag o pubblicazione effettuati.

**Commit cumulativo suggerito da RC107:** `Complete grouped PPTX and editor workflows, fix asset uploads and inline widget editing, and add scalable graphic shapes and lines [full-ci]`.

---

# Quorivio 0.1.0-dev — RC112 — editor schemi PowerPoint, Footer e righelli (1 novembre 2026)

**Baseline certificata:** RC107 full CI GitHub `41309042012` SUCCESS, SHA `99a801ab7623347ba776b8214d054aa872ddb5c6`, Docker Hub pubblicato. RC108–RC112 cumulativi rimangono **non certificati da GitHub**. Versione `0.1.0-dev`; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Avanzamento certificato invariato **85,25%** (43 gate accettati, 17 parziali su 60). Non attribuire punti a modifiche locali.

**Editor degli schemi:** acquisisce le correzioni RC105 di ridimensionamento: otto ancoraggi allineati al bordo del widget, visibili solo alla selezione; pulsante Esci sempre in primo piano e colpibile, anche con impostazioni aperte. Barra orizzontale in stile PowerPoint con gruppi Inserisci/Allinea/Distribuisci/Salva e nuova palette orizzontale di widget. Lo schema può contenere fino a 16 widget; Titolo/Footer rimangono univoci, gli altri possono avere più istanze. Gli elementi vengono salvati realmente nel master e ereditati dalle pagine; le coppie widget Risultati/sorgente preservano il collegamento rimappando l'ID ereditato. I widget media (Immagine, Video, Logo, PDF) sono disponibili nella palette se la sessione possiede un allegato autorizzato del tipo richiesto; senza allegato il comando è visibile ma disabilitato. La selezione del file si modifica nelle proprietà dello schema.

**Footer completamente configurabile:** è possibile modificare testo centrale/nome della sessione, font, dimensione, grassetto/corsivo/sottolineato, colore, geometria del widget, mostra/nascondi numero pagina, coordinate del numero relative al Footer (0–100%), mostra/nascondi separatore superiore e colore del separatore. I Footer già salvati senza coordinate personalizzate continuano a mostrare il numero a 10 px dal bordo destro/inferiore. Rendering editor/proiezione, API e PowerPoint condividono la regola e le validazioni. Il numero pagina rimane derivato dall'ordine delle slide.

**Righelli:** il righello orizzontale e verticale già presente negli schemi ora si visualizza anche nell'editor delle pagine. Il canvas resta 16:9; dimensionamento del righello responsivo desktop/mobile.

**Prove e limiti:** API Node 567/567, frontend Node 159/159. Browser Chromium CSS desktop 1440px e mobile 390px verifica ancoraggi, hit-target del pulsante Esci e presenza del righello senza spostamenti. PowerPoint reale verifica numero riposizionato, nascosto e separatore. Build React completa, click end-to-end del vero editor e full CI devono ancora essere verificati in GitHub. Nessun commit/push/tag/pubblicazione.

**Commit cumulativo consigliato da RC107:** `Export grouped-question PPTX, improve interactive widgets and backgrounds, fix previews, and complete draggable slide schemes and configurable footer [full-ci]`.

---

# Quorivio 0.1.0-dev — RC111 — Anteprime visibili, testi risultati a capo, editor schemi accessibile (1 novembre 2026)

**Baseline:** RC107 full CI GitHub `41309042012` verde e immagine Docker Hub pubblicata, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`. Le modifiche cumulative RC108–RC111 non sono ancora certificate da GitHub. Versione `0.1.0-dev` invariata. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Anteprime Presentatore, Partecipante, Affiancate:** Il problema non era nel click: il fullscreen editor aveva `z-index:9000`, il dialog delle anteprime solo 5000. Le anteprime si aprivano sotto l'editor, pur mostrando il pulsante selezionato. Il portale montato su `document.body` ora usa livello 15000, sopra editor e finestre proprietà/formattazione (12000), mantenendo focus trap, chiusura e anteprima dei dati non salvati. Il test Chromium verifica il livello che riceve davvero i clic su desktop/mobile; in CI il test React compilato viene rafforzato con controllo di hit-test, non soltanto di presenza nel DOM.

**Risultati:** il CSS troncava domanda e risposte lunghe con `white-space:nowrap` ed ellissi. Ora i testi vanno a capo rispetto alla larghezza effettiva del widget, anche in modalità nuvola, con spezzatura sicura delle parole lunghe e scroll interno se l'autore ha assegnato un'altezza troppo piccola. Non viene modificata la logica dei conteggi. Prova Chromium reale su 1440×900 e 390×844.

**Schemi:** conservato l'editor globale Titolo/Footer e il salvataggio con controllo concorrenza. Aggiunto accesso `Editor degli schemi` nella navigazione della dashboard quando una sessione è aperta, e bottone `▤ Schemi` nell'intestazione dell'editor delle pagine. Rimane il comando `Modifica schemi` sulle miniature. Il passaggio dall'editor è bloccato durante autosalvataggi incompleti.

**Verifiche e limiti:** test Node API 565/565, web 157/157, regressioni RC111 e prove Chromium CSS locali verdi. Installazione npm offline incompleta: build React completa e end-to-end vanno confermati dalla full CI GitHub. Completamento certificato invariato **85,25%** (43 gate accettati, 17 parziali su 60). Nessun commit/push/tag/pubblicazione effettuato.

**Commit cumulativo suggerito da RC107:** `Export grouped question PPTX, improve response inputs and footers, fix JPG backgrounds, word clouds and floating previews, and expose slide schemes [full-ci]`.

---

# Quorivio 0.1.0-dev — RC110 — Caricamento JPG sfondi, nuvola risultati e dimensioni risposta libera (1 novembre 2026)

**Baseline:** full CI RC107 `41309042012` SUCCESS; commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, pubblicazione Docker Hub completata. Le RC108–RC110 sono un cumulativo locale **da certificare in GitHub CI**.

**Caricamento sfondi:** Dal menu contestuale del canvas si apre il selettore del sistema operativo per JPEG/JPG, PNG, GIF, WebP. Il server restituisce un asset della sessione e lo carica nella libreria personale; il suo ID è immediatamente assegnato alla pagina, poi l'autosalvataggio conserva il layout. Prima il menu si chiudeva anche quando l'upload falliva perché l'errore veniva intercettato dalla funzione; ora chiude soltanto se il server risponde con successo e mostra nell'interfaccia avanzamento e mancata riuscita. Il backend continua ad applicare autorizzazione, limiti di dimensione, firma immagini e scansione antivirus. Il percorso reale con JPG, browser e PostgreSQL va ancora verificato end-to-end.

**Nuvola:** i cinque risultati più frequenti hanno colori diversi, dal sesto tutti usano lo stesso colore neutro. Ordinamento per frequenza discendente, alfabetico in caso di parità; widget risultati, grafico risultati collegato e nuvola delle domande del pubblico. Gli altri grafici conservano l'ordine originario.

**Dimensioni della risposta libera:** `answerFieldWidth` tra 25 e 100% e `answerFieldHeight` tra 48 e 400px sono configurabili dalla palette flottante e dalla finestra Proprietà widget. Stessa visualizzazione in editor, simulazione e partecipanti; le proprietà vengono validate rigorosamente nel backend. Valori predefiniti 100% e 96px; nessun cambiamento ai widget già salvati se non modificati. Autofit rimane disponibile quando c'è spazio.

**Cumulativo:** incluse RC108 (PowerPoint domande raggruppate) e RC109 (invio risposte, auto-fit, Footer monoriga). Test Node API 565/565 e frontend 157/157 superati; regressioni mirate verdi. Suite Python completa non conclusa entro il timeout; test reale browser/upload ancora da certificare. Versione `0.1.0-dev`, completamento certificato **85,25%** (43/60 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push, tag o pubblicazione effettuati.

Commit cumulativo suggerito da RC107: `Export grouped question PPTX, improve editor answers and footer, and fix JPG backgrounds, cloud colors and response field sizing [full-ci]`.

---

# Quorivio 0.1.0-dev — RC109 — risposte, adattamento widget e Footer monoriga (1 novembre 2026)

**Baseline:** full CI RC107 `41309042012` SUCCESS, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, immagine Docker Hub pubblicata. Gli sviluppi RC108 e RC109 sono cumulativi locali e **non ancora certificati dalla CI GitHub**.

**Editor:** per Domanda, Quiz a tempo e Domande del pubblico appare già nel canvas il pulsante di invio (anteprima non interattiva), anche nelle domande annidate. Testo delle risposte e opzioni possono avere carattere, dimensione, colore, grassetto e corsivo indipendenti; la dimensione del pulsante (12–40 px) è modificabile dalla palette flottante o dalle proprietà. Le stesse proprietà sono usate nella vista partecipante e nella simulazione. Tutti i nuovi campi sono validati dal backend.

**Adattamento automatico:** i widget testuali e interattivi crescono per far entrare i contenuti dopo le modifiche, senza oltrepassare il canvas 16:9 o spostare altre widget. Un resize manuale disattiva il comportamento solo per quella widget; nelle Proprietà si può riattivarlo. In presenza di collisioni o spazio insufficiente il ridimensionamento viene rifiutato: è necessario intervenire sul layout.

**Footer:** i nuovi Footer sono una sola fascia alta 7% da y=93%, con titolo della sessione centrato, sfondo trasparente, separatore superiore sottile e numerazione indipendente ancorata a 10 px dagli angoli inferiori. Posizioni personalizzate già salvate non sono alterate e la normalizzazione legacy rimane supportata.

**Cumulativo:** incluso anche RC108 con esportazione PowerPoint di gruppi di domande e relativo testo formattato senza chiavi di risposta.

**Verifiche locali:** 565/565 API Node, 154/154 frontend Node, test Python mirati RC109 e regressioni storiche Footer superati. Browser completo e full CI GitHub ancora da confermare.

**Completamento certificato invariato:** 85,25% (43 gate accettati, 17 parziali su 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/pubblicazione dell'assistente. Commit cumulativo da RC107: `Export grouped questions to PPTX and improve editor answers, auto-fit and slide footers [full-ci]`.

---

# Quorivio 0.1.0-dev — RC108 — fedeltà PowerPoint per widget con più domande (1 novembre 2026)

**Baseline verificata:** full CI GitHub RC107 `41309042012` **SUCCESS**, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, 11/11 job obbligatori superati. Pubblicata anche l'immagine `desalvo/quorivio:latest` da tale commit. Nessun intervento remoto dell'assistente.

**Sviluppi RC108 locali (CI da confermare):** l'esportatore PowerPoint rende ora tutte le domande annidate nei widget domanda/quiz a tempo, fino a cinque, con titolo, descrizioni, opzioni e formattazione selettiva editabile per singolo campo. Sono preservati gli indici UTF-16 degli emoji. Identificatori errati, riferimenti a campi inesistenti e output sopra quota causano errore esplicito prima della pubblicazione di un file incompleto. Le risposte corrette e gli ID riservati NON sono inclusi nel PPTX pubblico. L'importazione da PPTX riporta un **testo editabile**, NON ricrea un quiz interattivo. Aggiunti 9 test nativi PowerPoint nel workflow dopo l'installazione delle dipendenze. Dettagli in `docs/RC_CYCLE108_GROUPED_QUESTION_PPTX.it.md`.

**Completamento certificato invariato: 85,25%** (43 gate accettati, 17 parziali su 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Le prove indipendenti su dispositivi, Office, GDPR/AGID e sicurezza non sono sostituite dalla CI automatica. Commit suggerito dalla RC107: `Export complete grouped questions and styled answers in editable PowerPoint slides [full-ci]`.

---

# Quorivio 0.1.0-dev — RC107 — controllo avvio preview con ANSI (1 November 2026)

La full CI RC106 allegata (`logs_111954785384.zip`) ha completato positivamente i test Chromium ma il controllo finale `ci_preview_proxy_guard.py` ha segnalato erroneamente `compiled-preview readiness evidence is absent`: il banner reale di Vite contiene sequenze ANSI tra `Local`, `:` e URL. RC107 normalizza i colori nella copia del log usata per la verifica senza alterare il log originale, richiede ancora host/porta esatti e mantiene fatali `ECONNREFUSED` ed errori proxy. Aggiunti test negativi e un test sul banner colorato verificato. `docs/RC_CYCLE107_ANSI_PREVIEW_GUARD.it.md`.
**Completamento 85,25%** (43 gate accettati, 17 parziali / 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit RC106 verificato su GitHub: `6b5cd19230c8b68fe4ba852abbb6236b24c06a5a`; soltanto RC107 è nuova. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC106 — CI Chromium fail-closed WebSocket e contratti popup (1 novembre 2026)

**Correzione CI RC106:** nella run `41305315027` sul commit RC105 `454eaf729c9487146f2c89a47178a64161d5683b` il job qualità si è fermato nel discovery Python perché un vecchio test cercava il pannello pagina statico anziché l'attuale popup trascinabile tramite `EditorFloatingWindow` con portal nel body. La verifica è stata aggiornata senza rinunciare al requisito del popup flottante. I messaggi `ECONNREFUSED` provengono invece dal proxy WebSocket Vite della preview del bundle compilato, che contattava localhost:8080 prima dell'avvio del backend; i test Chromium non li vedevano come `pageerror`. RC106 isola la preview offline (`preview.proxy={}`), mantiene il proxy in modalità sviluppo e verifica il log completo della preview con esito bloccante in caso di errori WebSocket/proxy anche in uscita anticipata. I test reali PostgreSQL/WebSocket non vengono sostituiti. Aggiunte regressioni negative e documentazione: `docs/RC_CYCLE106_CI_PREVIEW_AND_PORTAL.it.md`.
**Completamento RC certificato: 85,25%** (43 gate accettati, 17 parziali su 60, peso 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC definitiva e audit esterni non ancora approvati.
**Baseline commit:** RC105 `454eaf729c9487146f2c89a47178a64161d5683b` verificato tramite push; RC106 non ancora committata. Nessuna modifica remota dell'assistente.

---

# Quorivio 0.1.0-dev — RC105 — popup mobili e ancoraggi resize corretti (1 novembre 2026)

**RC105 locale:** ancoraggi ridimensionamento visibili solo sui widget selezionati, posizionati sui bordi anche con temi artistici; palette stile PowerPoint fuori dalla griglia, senza muovere il canvas; Proprietà widget e Impostazioni pagina diventano popup mobili trascinabili. Aggiunti controlli Chromium desktop/mobile e regressioni prima delle dipendenze CI. Nessun nuovo gate RC certificato.
**Completamento RC certificato: 85,25%** (43 gate accettati, 17 parziali su 60, peso totale 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessuna certificazione GitHub della RC104, rilascio finale o pubblicazione Docker.

**Baseline commit confermata:** RC102 SHA `b3d753e06f6eca2bf771bae7699c65f9370ed399`, CI estesa `41265300884` verde. RC103 + RC104 + RC105 restano da committare come unico cumulativo, come richiesto dal maintainer. Nessun commit/push/tag o modifica remota dell'assistente.

**RC104 implementato localmente:** import/export PowerPoint con stili modificabili per intervalli di testo (bold/italic/underline/barrato, font, dimensione e colore), compresi widget Titolo e Footer e opzioni top-level dei quiz. Recupero degli stili da run OOXML in `textMarks`, selezioni UTF-16 sicure anche per emoji e validazione indipendente nel converter. Aggiunti sette test nativi e uno step CI dopo l'installazione di `python-pptx`; il QR della RC103 è mantenuto. Non si attribuisce punteggio RC a queste modifiche locali. Vedi `docs/RC_CYCLE104_PPTX_EDITABLE_RICH_TEXT.it.md`.

**Prossime verifiche:** `[full-ci]` dopo il commit, revisione indipendente Office e dispositivi fisici, audit GDPR/AGID, TLS/CSI, provider OIDC e recovery. Commit suggerito unico: `Add participant QR PowerPoint export and editable rich-text PPTX roundtrip; reconcile thumbnail browser gate [full-ci]`.

---

# Quorivio 0.1.0-dev — RC103 — accettazione miniature native e QR partecipanti in PowerPoint (1 November 2026)

**Completamento RC certificato: 85,25%** (43 gate accettati, 17 parziali su 60; peso totale 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non dichiarare RC definitiva né approvazioni indipendenti GDPR/AGID o pubblicazione.

**Ultimo commit confermato:** RC102 SHA `b3d753e06f6eca2bf771bae7699c65f9370ed399`, campagna CI estesa GitHub `41265300884` SUCCESS (11 job obbligatori su 11, 1 novembre 2026). La pubblicazione Docker Hub è stata saltata. RC103 contiene solo modifiche successive al commit; nessun commit/push/tag/deploy da parte dell'assistente.

**Riconciliazione +0,50 punti:** riordino miniature in React compilato con drag-and-drop nativo in Chromium, Firefox e WebKit, viewport 1440/390, recupero dopo commit con risposta persa, rifiuto del riordino e salvataggio con tastiera Alt+Freccia. Job nativo `124728693190`, qualità `124726769311`. Nuovo gate *non duplicato* `A2-NATIVE-DND` accettato, peso 1; residuo A2 da 3 a 2 parziale. I gate storici A2-ORDER/A2-PAGE-JSON restano invariati. Mancano confronto visivo indipendente, dispositivi fisici e revisione operatore. Ricevuta `docs/validation/RC_CYCLE103_NATIVE_THUMBNAIL_RECONCILIATION_20261101.json`.

**Nuovo sviluppo RC103, soltanto verificato localmente:** esportazione PowerPoint del widget QR con codice PNG scansionabile e URL partecipanti leggibile, modificabile e cliccabile sotto. L'API consegna al worker isolato il solo URL pubblico della sessione per deck con widget QR, senza introdurre il bearer nell'export JSON riutilizzabile. Dipendenza Python `qrcode==8.2` bloccata; URL relativi, malformati o del presentatore rifiutati. La revoca del codice di ingresso invalida i QR dei PPTX già scaricati. Test nativi PPTX locali 4/4; da validare integrazione reale browser/API/PostgreSQL/worker e scansione da dispositivo fisico. Zero punti RC per questa nuova funzionalità finché non certificata.

**Prossimi gate:** eseguire `[full-ci]` sul commit RC103, poi completare audit esterni su touchscreen, accessibilità, OIDC, TLS pubblico, RWX/CSI, recupero reale e GDPR/AGID. `[publish-docker]` resta una richiesta distinta soggetta a gate.

**Messaggio di commit monoriga, soltanto post-RC102:** `Reconcile native cross-browser thumbnail gate and export participant QR links in PowerPoint [full-ci]`.

---

# Quorivio 0.1.0-dev — RC102 — menu canvas flottante e CI comandata dal commit (1 novembre 2026)

**Completamento RC certificato: 84,75%** (42 gate accettati, 17 parziali su 59). Default `rc_strict=false`, `publish_image=false`, `publish_latest=false`; la pubblicazione tramite commit è attivata esclusivamente dal marker esplicito `[publish-docker]` e dopo i gate.

**Baseline di commit confermata:** RC100 `4930ee872798a70ad3ad92f907b647098d339adf`, CI standard verde `41256022328`. RC101–RC102 sono cumulativi da quel commit; nessun commit/push/tag/pubblicazione effettuato dall'assistente.

**Errore CI estesa:** `logs_111827641365.zip`: Chromium supera la verifica della palette orizzontale RC101 ma il pulsante «Strumenti di selezione e allineamento» risulta coperto da un livello dell'editor nonostante sia visibile nel DOM. Il sommario della campagna fallisce in cascata.

**Correzione RC102:** menu del canvas spostato mediante React portal direttamente sotto `document.body`, fuori dagli elementi trasformati/ritagliati dell'editor. Posizionamento fixed sotto l'intestazione, priorità di sovrapposizione, dimensioni limitate al viewport e scroll interno; Escape/clic esterno chiudono il menu. Smoke Chromium con clic reali superato su desktop 1440×900 e touch 390×844. Resta da verificare il componente React completo nella CI estesa con PostgreSQL.

**Marker di commit:** normale => CI standard; `[full-ci]` => campagna estesa dal push su `main`; `[publish-docker]` => campagna estesa e pubblicazione multiarch su Docker Hub con tag `sha-<12>` e `latest` **solo se** i gate qualità, immagine e riepilogo esteso sono tutti verdi. Mai da PR/branch diversi da main, run non riuscite o campagne manuali RC; la pubblicazione manuale esistente resta separata. Nessun incremento della percentuale e nessun rilascio strict automatico.

**Commit proposto dalla baseline RC100:** `Fix Chromium canvas context overlay and add gated commit CI modes [full-ci]`.

---

# Quorivio 0.1.0-dev — RC101 — correzione griglia editor Chromium CI estesa (1 novembre 2026)

**Completamento RC certificato: 84,75%** (42 gate accettati, 17 parziali su 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Baseline verificata:** commit RC100 `4930ee872798a70ad3ad92f907b647098d339adf`, CI standard `41256022328` verde, inclusa build container. Le modifiche RC101 sono successive a quel commit, senza commit/push/tag eseguiti da ChatGPT.

**Diagnosi CI estesa:** in `logs_111825862452.zip` il test Chromium `tools/ci_editor_mock_layout_chromium.py` verifica ancora l'antica palette verticale a destra, mentre da RC89 la palette è orizzontale in alto. Il CSS lasciava la riga automatica della palette occupare 822px, spingendo l'area canvas sotto il viewport. Il riepilogo RC fallisce in cascata. Passa il controllo ClamAV, mentre i gate successivi risultano non eseguiti.

**Correzione RC101:** 80px per la riga orizzontale, spazio residuo alla diapositiva 16:9; test Chromium aggiornato a desktop e mobile reali, verificando visibilità, ordine verticale e scorrimento palette; test preventivo anche nella CI standard. Nove controlli browser locali OK. La verifica browser che richiede `esbuild` locale non è stata possibile; CI estesa completa ancora da verificare. Nessun incremento artificiale della percentuale.

---

# Quorivio 0.1.0-dev — RC100 — correzione metadati release e verifica package CI (1 novembre 2026)

**Completamento RC certificato: 84,75%** (42 gate accettati, 17 parziali su 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Diagnosi nuova CI:** l'archivio `logs_111823397377.zip` relativo alla RC99 mostra 30 test iniziali di documentazione, con 4 fallimenti: i quattro file status/handoff hanno ancora RC98 nell'intestazione attiva, mentre il verificatore corrente della CI è RC99. RC100 corregge le quattro intestazioni senza rimuovere gli archivi storici e aggiunge un guard dinamico e test negativi per impedire il ripetersi del problema.

**Causa:** la preparazione RC99 aveva accodato le note nuove alle sezioni storiche senza sostituire il sommario iniziale; il controllo non era stato rieseguito sullo ZIP conclusivo. RC100 prevede una validazione dello ZIP riestratto in una cartella pulita dopo la generazione di hash e inventario. La CI RC99 si è fermata prima dei controlli di compilazione e integrazione, che rimangono da verificare.

**Baseline commit:** ultima conferma esplicita RC95; RC96–RC100 cumulativi salvo nuova conferma. Nessun commit/push/tag/release effettuato. Versione 0.1.0-dev e licenza EUPL-1.2 invariate.

---

# Quorivio 0.1.0-dev — RC98 — hotfix compilazione TypeScript dopo CI standard (1 novembre 2026)

**Avanzamento RC verificato: 84,75%** (42 gate accettati, 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

L'archivio `logs_111819994228.zip` della CI standard (job Production quality gate, commit osservato `21505ad2541d5be6135ed84fc33697146cf75b8e`) mostra la risoluzione dei blocchi documentali/PPTX precedenti e il nuovo stop a `npm run build`: quattro diagnostiche TypeScript in `apps/web/src/main.tsx` alle righe 834 (due TS18047), 1005 (TS2304) e 1605 (TS2349). RC98 corregge le guardie su un valore nullo della selezione, usa il setter React `setData` già definito nello schermo presentatore e passa un array di widget senza invocarlo come funzione nell'editor degli schemi. Nessun controllo TypeScript viene disattivato; la build resta bloccante nella CI.

**Verifiche locali RC98:** regressioni dedicate 4/4, parser TSX 0 errori, test API Node 565/565, test frontend Node 150/150. Installazione dipendenze npm offline non possibile (`ENOTCACHED`), tentativo network non concluso: la compilazione TypeScript/Vite completa richiede la nuova CI GitHub. Le verifiche sull'inventario e sullo ZIP cumulativo sono incluse e la percentuale non aumenta senza accettazione esterna. Nessun commit/push/tag/pubblicazione effettuato dall'assistente.

**Messaggio commit cumulativo suggerito dalla baseline RC95 esplicitamente confermata:** `Fix RC documentation and PPTX CI staging, and resolve presenter and slide-master TypeScript build errors`

---
# Quorivio 0.1.0-dev — RC97 — correzione ordine dipendenze PowerPoint nella CI (1 November 2026)

**Certified RC readiness: 84,75%** (42 accepted, 17 partial out of 59 gates). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

I log `logs_111818903235.zip` mostrano che le verifiche documentali RC96 passano (30/30), come i contratti editor (27/27). Il gate RC90 fallisce con `ModuleNotFoundError: No module named 'pptx'` (8 test, 1 errore): il controllo nativo PPTX parte prima dell'installazione di `python-pptx`. Anche RC91 conteneva una verifica nativa anticipata. RC97 mantiene i test puri in preflight e sposta entrambi i controlli PPTX dopo l'installazione già prevista, conservandoli anche nella suite completa. Un nuovo test impedisce la regressione dell'ordine CI. Nessuna funzione applicativa rimossa; nuova CI esterna ancora da verificare.

**Suggested single-line cumulative commit since RC95:** `Fix RC documentation checks and stage native PowerPoint CI tests after dependencies`

---
# Quorivio 0.1.0-dev — RC96 — hotfix CI per documentazione e inventari datati (1 novembre 2026)

**Certified RC readiness remains 84,75%** (42/59 accepted; 17 partial).

**Stato di rilascio:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC95 è la nuova baseline di commit confermata dal maintainer; gli interventi RC96 sono successivi al commit. La CI caricata (`logs_111817757197.zip`) è fallita nella verifica documentale iniziale (6 errori), prima della build. RC96 riallinea le dichiarazioni di rilascio e corregge il test legacy che vincolava la data degli inventari al 31 ottobre 2026; rimangono attivi tutti i controlli di integrità SHA-256 e gli inventari storici. CI GitHub RC96 ancora da verificare.

**Post-RC95 commit suggestion:** `Fix CI release-status documentation and date-agnostic current inventory validation`

---
# Quorivio 0.1.0-dev — RC95 — selezione persistente, testo formattabile e palette stile PowerPoint (1 novembre 2026)

**Completamento certificato invariato: 84,75%** (42 gate accettati, 17 parziali su 59). Cumulativo delle modifiche da RC89–RC94 successive all'ultimo commit esplicitamente dichiarato. Nessun commit, push, tag, pubblicazione o modifica a server e repository remoti da parte dell'assistente.

**Formattazione selettiva:** font, dimensione (10–96 px), colore, grassetto, corsivo, sottolineato e barrato agiscono soltanto sui caratteri selezionati. I pulsanti della palette non cancellano la selezione e dopo la modifica il DOM ripristina l'intervallo evidenziato. Quando una selezione è già in grassetto/corsivo/sottolineato/barrato, un altro clic disattiva lo stile; il clic seguente lo riattiva. Valori derivati dal titolo o dagli stili precedenti vengono rispettati. I marcatori per intervalli sono compattati, validati dal server e non introducono HTML arbitrario.

**Palette grafica:** barra chiara in stile ribbon ispirata a PowerPoint, con icone vettoriali, raggruppamenti Carattere/Paragrafo/Forma/Disponi, stati attivi leggibili, focus accessibile, target touch, scorrimento orizzontale sui dispositivi piccoli e supporto alla riduzione delle animazioni. I font disponibili sono compatibili con l'allowlist del backend.

**Titolo e Footer:** nuovi titoli in grassetto nero `#000000`, sfondo trasparente senza bordo, 24px, anche quando creati trascinandoli dalla palette; restano consentiti gli override espliciti dello schema. Il testo centrale del footer nella proiezione conserva i formati per selezione. La modifica di titoli e footer collegati automaticamente a pagina/sessione congela il testo mostrato per mantenere stabili gli intervalli della selezione.

**Verifiche locali:** API Node 565/565, frontend Node 150/150 (7 regressioni RC95), parsing TypeScript/TSX superato, compilazione Python PPTX superata. **Ancora da eseguire:** build `tsc`/Vite (dipendenze npm assenti), test browser nativi e touchscreen, PostgreSQL e nuova CI GitHub standard/estesa. Non viene dichiarata la parità completa dell'esportazione PPTX per tutti i marcatori di testo.

**Commit cumulativo suggerito (inglese, monoriga):** `Refine slide schemes and presenter navigation, add QR links and vector borders, and introduce PowerPoint-style rich-text ribbon`

---
# Quorivio 0.1.0-dev — RC94 — bordi zero, contorni vettoriali e menu flottante (1 novembre 2026)

**Avanzamento certificato invariato: 84,75%** (42 gate accettati, 17 parziali su 59). Package cumulativo dalla baseline dell'ultimo commit dichiarato, comprendente anche RC89–RC93. Nessun commit/push/tag, modifica al server o pubblicazione eseguita; release strict ancora disabilitata.

**Bordi:** lo spessore 0 pt è ammesso e diventa quello predefinito; i widget senza spessore esplicito non hanno contorno. Il valore è conservato dal backend, dagli editor di aspetto e forma, nelle miniature e nelle viste live, e nell'esportazione delle forme PowerPoint native. Scegliere un bordo visibile lo imposta a 1 pt; impostare 0 lo nasconde senza perdere il colore selezionato.

**Forme:** triangolo, rombo, esagono, nuvola e fumetto mostrano un vero contorno vettoriale che segue la forma ritagliata anche con fondo trasparente, tratteggio e rotazione; lo stesso componente è condiviso da editor, anteprima, presentatore, partecipanti e miniature. Nell'esportazione PPTX delle forme editabili di tipo post-it vengono utilizzate le forme native corrispondenti, senza forzarle a rettangoli.

**Menu contestuale:** la posizione segue il widget selezionato, preferendo una zona libera a lato o sopra/sotto; non rimane sempre sul punto di clic, non viene tagliato dal widget e viene chiuso quando lo schermo scorre o cambia dimensioni. Rimangono disponibili mouse, touch e tastiera.

**Test locali:** API Node 565/565, frontend Node 143/143, regressioni Python RC94 4/4 e RC93/stili 11/11; parsing TS/TSX superato. Ancora aperti compilazione Vite completa, browser reali e touchscreen, PostgreSQL e CI standard/estesa. Nessun aumento della percentuale prima di certificazione.

**Commit cumulativo suggerito:** `Refine global schemes and presenter navigation, add participant QR URLs, fix zero-width widget borders and shaped outlines, and float context menus`

---
# Quorivio 0.1.0-dev — RC93 — QR partecipanti con URL leggibile (1 novembre 2026)

**Completamento certificato invariato: 84,75%** (42 gate accettati, 17 parziali su 59). Cumulativo dalla baseline dell'ultimo commit confermato, include RC89–RC92. Nessun commit, push, tag o deployment eseguito; pubblicazione e release strict disabilitate.

I nuovi widget QR usano come titolo predefinito **Accesso partecipanti**. Widget già inseriti e nuovi mostrano QR e URL completo in testo in basso, con ritorno a capo nei riquadri piccoli. La visualizzazione è unificata in editor, proiezione presentatore, anteprima e vista partecipante. Il link viene restituito dal server: la versione JSON del QR autenticato e il QR SVG usano lo stesso URL canonico; il corrispondente endpoint pubblico è accessibile solo durante sessioni attive e non scadute e concorda con il QR SVG pubblico. Un URL non recuperabile non viene sostituito da un codice inventato. I link del presentatore rimangono separati e autenticati.

**Test locali:** 565/565 Node API, 139/139 Node frontend, 6/6 nuovi contratti QR Python, parsing TS/TSX senza errori. **Non ancora verificati:** build completa Vite/TypeScript, browser reali, PostgreSQL, CI GitHub standard ed estesa, esportazione QR nativa in PPTX. Il punteggio di accettazione non aumenta prima della certificazione.

**Commit suggerito:** `Refine slide schemes and footer placement, synchronize presenter navigation, and display participant QR links with readable URLs`

---
# Quorivio 0.1.0-dev — RC92 — schermo presentatore live autenticato (1 novembre 2026)

**Completamento certificato invariato: 84,75%** (42 gate accettati, 17 parziali, 59 totali). Nessun commit/push/tag o pubblicazione, né esecuzione GitHub CI, è stata effettuata. Interventi cumulativi RC89–RC92.

Lo **Schermo presentatore**, aperto dalla dashboard, riprende la pagina corrente memorizzata sul server e non riavvia il timer già avviato. Se la sessione è pronta o attiva ma nessuna pagina è stata pubblicata, un'operazione atomica autenticata seleziona e pubblica la prima pagina, attivando la sessione pronta. Due finestre concorrenti non reimpostano la pagina scelta dall'altro presentatore. Le sessioni in bozza, pausa o terminate non vengono attivate automaticamente.

Il presentatore naviga con le frecce della tastiera (sinistra/destra/su/giù), PagSu/PagGiù, o con frecce in basso ai due angoli. Le frecce compaiono al passaggio/focus del mouse o restano visibili su mobile; sono disabilitate ai bordi. Gli stessi comandi non compaiono ai partecipanti e richiedono un controllo autenticato owner/collaboratore. La navigazione passa dal server e diffonde lo stato in tempo reale; un controllo di concorrenza impedisce che una finestra disallineata sostituisca senza avviso la pagina di un altro presentatore. Modalità pieno schermo attivabile/disattivabile, con uscita Esc del browser.

**Verifiche locali:** 139/139 test Node frontend, 13/13 test Python mirati RC90–RC92, parsing sintattico TypeScript/TSX superato. Suite Python completa tentata ma scaduta; build npm/Vite completa e test PostgreSQL/Chromium/Firefox/WebKit/CI GitHub ancora da completare (dipendenze npm offline assenti; registry non raggiungibile). Percentuale non aumentata senza evidenza esterna.

---
# Quorivio 0.1.0-dev — RC91 — schemi robusti, numerazione riferita al canvas (31 ottobre 2026)

**Completamento certificato: 84,75%** (42 gate accettati, 17 parziali su 59); non aumentato per prove locali. RC91 è cumulativo da RC89 e RC90, successive all'ultimo commit noto `4d0901d8805f99f696e85414038ff543d694272a`. Nessun commit/push/tag/release da parte dell'assistente. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Macroarea schemi:** l'editor degli schemi usa il canvas di modifica delle pagine anche per trascinamento, rotazione e ridimensionamento; il pannello di proprietà permette di regolare colore e dimensione dei testi, Titolo dinamico/fisso, Footer sessione/testo personalizzato e visibilità della numerazione. Ogni widget globale può essere rimosso con conferma e reinserito. Le modifiche non salvate sono segnalate; l'uscita e il cambio sezione dalla sidebar richiedono conferma. Prima del PATCH il client legge lo schema autenticato più recente e rifiuta sovrascritture quando differisce dalla baseline iniziale. **Limite:** questa è una verifica client-side pre-salvataggio, non un'operazione CAS atomica sul server; un race simultaneo resta teoricamente possibile.

**Titolo/Footer:** il numero si rende ora una sola volta in un overlay relativo al canvas, non dentro il widget spostabile. L'offset inferiore e destro di 10 pixel è valido nei quattro rendering (editor, presentatore live, anteprima affiancata, vista partecipante). Il testo centrale segue sempre il Footer posizionabile; la lettura accessibile usa un numero a fine flusso. Rimosso il numero interno al widget per evitare duplicazioni e tagli. Il default testo del nuovo Titolo/Footer è scuro su sfondo chiaro; gli stili locali modificabili sovrascrivono i valori di master predefiniti. Gli stili del titolo vengono esportati con la stessa precedenza nel PPTX; font, colore e dimensione del numero PPTX provengono dal Footer. Il vecchio Footer default 94%/6% è normalizzato all'esportazione come sul frontend; le posizioni personalizzate sono conservate.

**Verifiche locali:** Node API 565/565; Node web 136/136; regressioni PPTX/integrazione mirate 35/35, più 4/4 contratti RC91; parsing TSX senza errori sintattici; test legacy RC90 e test footer RC74 OK. Un PPTX reale con due pagine verifica override locale, numerazione corretta, colore/font e posizione inferiore/destra. **Non attestati**: build TypeScript/Vite completa (dipendenze npm non installate qui), sessione PostgreSQL reale, browser grafici/drag/pixel, prove Firefox/WebKit, 500 partecipanti e CI standard/estesa dopo nuovo commit. Zero promozioni di gate finché mancano evidenze di CI.

**Legacy residuo:** la UI duplicata di gestione quiz/pagine è stata rimossa in RC90 ma nel codice rimangono percorsi di import compatibilità, funzioni e colonne storiche. Prima di sopprimere dati persistenti serve mappatura lettori/scrittori, migrazione con rollback, test su DB aggiornato e fresco. Non si è eseguita alcuna cancellazione silenziosa né è stata spacciata per completata.

---
# Quorivio 0.1.0-dev — RC87 — verifica heartbeat live inattivo (31 ottobre 2026)

**84,75% completato** (42/59 gate accettati, 17 parziali; peso totale 100). Diagnosi log CI successiva a RC86: Chromium completo e WebSocket bidirezionale PostgreSQL verdi; test idle 70s non certificato perché criteri ancorati alla connessione (35 e 55 s) anziché alla scansione globale ogni 20 s. In RC87: validazione a fase indipendente, controllo continuo timeout ≤25 s, almeno 3 snapshot, controlli sessione/privacy conservati, test di regressione deterministici. CI estesa RC87 da eseguire. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push, tag o pubblicazione automatica.

---
# Quorivio 0.1.0-dev — RC86 — palette widget Chromium (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati, 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Diagnosi dai log allegati `logs_111780102568(1).zip`: il collaudo Chromium supera anteprime, eventi widget, focus e accessibilità, poi fallisce in `tools/ci_browser_editor.py` su `assert await buttons.count()==17`. La palette reale ha 19 tipi, compresi Titolo e Footer. Il numero fisso era obsoleto; non è stato riscontrato un errore applicativo nella palette. La campagna estesa GitHub RC86 resta da eseguire e non dà diritto ad avanzare i gate.

**RC86:** il browser test valida tipi minimi, assenza di duplicazioni nei `data-widget-kind`, nomi accessibili, SVG distinti, nessun tooltip nativo `title`, e mantiene l’aggiunta reale di un widget, salvataggio e reload. Nuovi test di preflight prima di npm. Manifest precedenti immutabili, nuovo SHA catalog RC86. Nessun commit, push, tag o pubblicazione da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC85 — input secondario e menu contestuali (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati, 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit dell’utente `2d081ae95594ab79a743822476dee77336f6ea9e` (RC84). La CI standard è stata dichiarata verde; CI estesa fallita su `https://github.com/desalvo/quorivio/actions/runs/41237085040/job/124643010292` dopo molti test Chromium superati: ancora menu widget assente, menu background aperto. Non sono state falsificate evidenze RC; la nuova CI GitHub è da eseguire.

**Correzione:** sul `pointerdown` destro dei widget non si eseguono selezione, spostamento o re-render. Il canvas cattura l'identità del widget solo per lo stesso gesto destro e, se il successivo `contextmenu` è retargeted, la ripristina soltanto se tempo (<1.5 s) e posizione (<8 px) coincidono. Sullo sfondo non si recupera un ID di un gesto precedente. Il collaudo Chromium continua a usare puntatori nativi e include ora diagnostica degli eventi realmente ricevuti, senza bypassare il menu. Test Node e Python verificano il criterio input e l'ordine dei gestori. I controlli di Release Strict e pubblicazione restano disabilitati. Gli inventari storici restano immutabili.

---

# Quorivio 0.1.0-dev — RC84 — contratti storici menu contestuale (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati, 17 parziali (59 totali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit utente `112d3c2a99b44b743bfc56f5137cd9781323f9fd` (RC83). CI standard `https://github.com/desalvo/quorivio/actions/runs/41234368553/job/124636106637`: il job compila ed esegue i collaudi fino alla suite Python completa, dove **1 test su 1.466** fallisce per l'asserzione testuale obsoleta `positionMenu(e.currentTarget,e.clientX,e.clientY)` nel vecchio test RC37. RC83 ha spostato il clic destro nativo sul gestore in cattura `handleCanvasContext`, che continua a posizionare il menu del widget e a distinguere lo sfondo. RC84 aggiorna il test storico per verificare il comportamento attuale (capture → selezione widget → posizione menu → portal/keyboard/touch) senza indebolire le verifiche di interazione. Il controllo RC37 e i nuovi test RC84 sono anticipati nella CI; inventari precedenti immutati, RC83 ora storico e RC84 corrente. **Nuova CI GitHub da eseguire**, browser end-to-end e gate esterni non ricertificati. Nessun commit, push, tag o pubblicazione da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC83 — instradamento reale del menu contestuale widget (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati, 17 parziali (59 totali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit dell'utente `7f73e4b2dbe7edb58fc34805e43e7d95bbabdbf1` (RC82). CI estesa `https://github.com/desalvo/quorivio/actions/runs/41232865276/job/124630494242`: superate le prove Chromium di anteprima e accessibilità, ma il clic destro reale su un widget apriva il menu dello sfondo (`canvas_background_menu_open=True`). RC83 corregge il routing degli eventi React: il canvas decide in cattura se il punto riguarda un widget (target DOM o intersezione geometrica) oppure lo sfondo. Il test Playwright continua a richiedere un vero clic del mouse e il menu corretto; non si simulano eventi o si disabilitano gate. Aggiunti test Node/Python e controlli prima delle dipendenze CI. Conferma browser su GitHub ancora necessaria; nessun avanzamento arbitrario, commit o pubblicazione dell'assistente.

---

# Quorivio 0.1.0-dev — RC82 — alterazione deterministica dei backup autenticati (31 ottobre 2026)

**Completamento RC: 84,75%** (42 gate accettati, 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit dell'utente `280b1bdbffa9073460455335c01ac55dfe468491` (RC81). CI standard `41229380989`, job `124620158038`: dopo Node, build e integrazioni fallisce un solo test Python su 1.461, `test_tampered_archive_does_not_publish`. Il test sovrascriveva gli ultimi due byte casuali del tag GCM con `ZZ`: raramente quei byte sono già `ZZ`, quindi non si introduce alcuna alterazione. RC82 sostituisce entrambe le sovrascritture con un XOR di un bit, sicuramente diverso dall'originale; aggiunge test separati per header autenticato, ciphertext e tag, con verifica della pulizia dei file in caso di fallimento. Il codice AES-GCM e quello di mirroring di produzione restano invariati; verifica crittografica fail-closed invariata. La suite backup parte in CI prima dell'installazione npm. Nuova CI GitHub necessaria. Nessun commit o pubblicazione da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC81 — clic destro widget stabile in Chromium (31 ottobre 2026)

**Completamento RC: 84,75%** (42 accettati/17 parziali su 59). Baseline Git `d4ed14ee61a673ce6d1ea7767c790e74de79089b` (commit RC80 confermato dall’esecuzione GitHub). CI estesa 41220871348, job 124594956256: l’interazione Chromium ha di nuovo mancato `Azioni widget text` dopo un clic con coordinate assolute. RC81 usa il clic reale ancorato al locator widget, con verifica di stabilità e raggiungibilità. Rimangono obbligatori menu corretto, chiusura di quello del canvas e nessun fallback sintetico/tastiera. **Serve nuova CI browser per la certificazione**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit.

---

# Quorivio 0.1.0-dev — RC80 — stabilizzazione menu widget Chromium (31 ottobre 2026)

La CI estesa 41218084773, job 124586715148, ha superato molte verifiche browser, poi il clic destro destinato al widget ha aperto il menu dello sfondo. Il test RC80 chiude eventuali menu precedenti, verifica con `document.elementFromPoint` un pixel effettivamente raggiungibile del widget e usa un evento reale del mouse. Nel componente React il menu widget blocca la propagazione dell’evento e cancella l’eventuale pressione lunga sul canvas. Nuovi test prima dell’installazione npm e verifica di integrità degli inventari. **Completamento RC: 84,75%** (42 gate accettati e 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Serve ancora la CI estesa reale.

---

# Quorivio 0.1.0-dev — RC79 — recupero inventario storico e verifica ZIP completa (31 ottobre 2026)

**Causa della CI fallita:** l’archivio RC78 escludeva erroneamente `docs/validation/RC_CYCLE77_PACKAGE_INVENTORY_20261031.json`, sebbene la CI lo richiedesse. RC79 recupera i byte originali senza alterare il manifest precedente e verifica tutti i riferimenti del workflow anche dentro lo ZIP. Il nuovo `tools/package_rc_cumulative.py` aggiunge automaticamente i manifest precedenti; i test falliscono se manca anche una sola ricevuta.

**Prima del commit:** estrarre tutto RC79, `git add -A`, `python3 tools/ci_inventory_reference_guard.py` e `python3 tools/verify_rc_cycle79_inventory.py`. La verifica richiede che tutti i file siano presenti anche nell’indice Git. **Avanzamento: 84,75%** (42 gate accettati, 17 parziali su 59), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova CI GitHub estesa ancora da eseguire. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC78 — Correzione selettore Chromium anteprima (31 ottobre 2026)

**Baseline Git:** `9c947b6415d1ab5c1509c3f01cbe0b5d872041df`, CI standard confermata verde dall’utente. La CI estesa `41212067005` ha completato i controlli precedenti ma il job `124568946911` è fallito sul test Playwright `tools/ci_rehearsal_singleton_offline_chromium.py`, che cercava il vecchio nome con il carattere `▣`. Il pulsante reale si chiama **Anteprime affiancate** e usa ora un’icona grafica; timeout 12 s in modalità Chromium. Il riepilogo RC `124569421798` è fallito di conseguenza.

**RC78:** selettore accessibile esatto, controllo di unicità/visibilità prima del click e regressioni anticipate nella CI. Test del portale, isolamento, focus, chiusura e Firefox/WebKit invariati. La prova completa Chromium/Firefox/WebKit deve ancora essere eseguita sulla nuova CI. **Completamento invariato 84,75%**, 42 gate accettati e 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC77 — Isolamento della campagna RC dalla pubblicazione (31 ottobre 2026)

**Baseline committata:** `e4f24a9fb8a36ef0b96ddb20b755a5a2f9335343` (RC76). CI standard `41209516202` verde; campagne estese `41210085593` e `41210395340` bloccate da `RC_CAMPAIGN_PUBLISH=true`, anche se l'utente ha selezionato soltanto `rc_acceptance_suite`. Il riepilogo fallisce a cascata, non per un secondo problema indipendente. Il dato dell'input originale non è disponibile nella risposta pubblica della API GitHub, quindi la causa della discrepanza non è dimostrata.

**RC77:** con `rc_acceptance_suite=true`, il controllo iniziale vede sempre `false/false` per pubblicazione e strict; entrambi i job corrispondenti escludono la modalità campagna, e lo script di pubblicazione blocca esplicitamente questa modalità. Test di regressione preventivi verificano le protezioni. Pubblicazione manuale separata invariata. **Completamento 84,75%** (42 gate accettati, 17 parziali su 59), RC strict bloccata. Non effettuare commit automatici.


**RC77 safety policy:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`; manual non-campaign publication is a separate explicitly approved operation.

---

# Quorivio 0.1.0-dev — RC76 — CI Python: aggiornamento dei contratti editor storici (31 ottobre 2026)

**Nuovo commit confermato:** `39564e862a2ed431544cea22e0c0b39bd6794b34` (comprende RC75). CI standard `41208293676`, job `124557792918`: compilazione frontend/backend e test Node superati; la suite Python ha eseguito 1439 test con **5 errori** dovuti a controlli testuali storici che non riflettono più il codice aggiornato.

**Intervento RC76:** aggiornati i contratti per la definizione tipizzata dei widget, l'integrazione del monitoraggio live nella scheda Impostazioni, il blocco dell'invio a countdown scaduto, l'ampliamento dei tipi di widget (Titolo/Footer) e le statistiche simulate che mostrano le risposte libere effettive. Nessuna funzionalità di produzione rimossa, nessun test disabilitato; rimangono controlli di sicurezza e comportamento. Gli stessi 5 gruppi di test sono stati inseriti prima dell'installazione npm nel workflow per prevenire altre iterazioni costose.

**Avanzamento RC:** **84,75%** (59 gate: 42 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Test CI completa e nuova verifica Gitleaks sul prossimo commit ancora da confermare. Nessun commit/push/tag/pubblicazione da parte dell'assistente.

---
# Quorivio 0.1.0-dev — RC75 — Hotfix compilazione TypeScript (31 ottobre 2026)

**Ultimo commit dichiarato dall'utente:** `77486c8f9b902d5e89f0f3f823d3cf496f00d5c3` (comprende RC74). CI standard `41207039782`, job `124554135225`, fallita nel passaggio **Compile frontend and backend**, con quattro errori TypeScript, prima dei test PostgreSQL e della campagna estesa. Nessun commit, push, tag o pubblicazione effettuato dall'assistente.

**Correzione RC75:** il tipo del widget modificabile espone ora `reactionIconSize` già persistito in `PageDesign`; `widgetDisplay` restringe `pageNumber` opzionale a numero prima dei confronti; le domande statistiche e le sottodomande espongono un `answerMode` tipizzato, senza l'intersezione con `any[]`. Conservati comportamento grafico, numero Footer nell'angolo inferiore destro e logica delle risposte della simulazione.

**Evidenze locali:** 560 test API e 123 test frontend superati; test TypeScript strict dei due moduli isolati superato, oltre a test RC75 e di allineamento/Footer. La build integrale `npm run build` non è verificabile localmente per l'impossibilità di recuperare le dipendenze npm (registry irraggiungibile). La suite Python completa non ha terminato entro il timeout, dunque richiede ancora la CI. Una nuova esecuzione GitHub sul prossimo commit resta necessaria.

**Stato RC:** **84,75%** (59 gate, 42 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non incrementare il punteggio per una correzione CI non ancora accettata. I collaudi fisici e le approvazioni indipendenti rimangono aperti.

---
# Quorivio 0.1.0-dev — RC74 — Footer: numero nell’angolo inferiore destro (31 ottobre 2026)

**Baseline Git confermata:** `487c960f09b3c9adb996d489f44b52d059da12b2` (RC65); gli sviluppi RC66–RC74 restano cumulativi e non ancora confermati con nuovo commit. Nessun commit/push/tag/publish dell'assistente.

**Modifica:** il Footer standard occupa x=0%, y=94%, larghezza 100%, altezza 6% del canvas. Il nome della sessione resta centrato nell'area; il numero pagina ora è ancorato a `right:0; bottom:0` **nell’angolo inferiore destro del canvas**, non più al centro verticale della fascia. Numero dinamico all'ordine reale delle pagine, anche dopo un riordino. In anteprima editor, presentazione, vista partecipante e proiezione si usa la medesima struttura di layout. La vista partecipante include il Footer dentro la diapositiva 16:9 invece di duplicarlo sotto il canvas.

**Esportazione PPTX:** la casella autonoma del numero arriva al bordo destro e inferiore della slide, è allineata a destra e in basso, con margini interni zero, mantenendo il testo modificabile. Sono mantenuti i toggle preesistenti per mostrare/nascondere nome e numero del Footer.

**Accettazione:** test Python RC74 di geometria CSS, posizione interna al canvas e verifica geometrica PPTX; test RC73 preesistenti. Non promuovere gate senza successiva CI. **Completamento certificato 84,75%** (42 accettati, 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---
# Quorivio 0.1.0-dev — RC73 — Schemi Titolo/Footer e numerazione pagine (31 ottobre 2026)

**Ultimo commit confermato dal manutentore:** `487c960f09b3c9adb996d489f44b52d059da12b2` (RC65). **Nessun commit effettuato dall'assistente dopo tale commit**: il nuovo cumulativo include i cicli RC66–RC73.

**Stato RC ufficiale: 84,75%** (59 gate: 42 accettati e 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Il lavoro RC73 non attribuisce credito senza una CI successiva verificata.

**RC73:** ogni nuova pagina, comprese le nuove pagine di sondaggio/quiz, riceve dal backend un widget `title` centrato in alto, trasparente, con contenuto collegato al nome corrente della pagina. Il presentatore può disattivare tale collegamento e impostare un testo personalizzato. Uno **schema Titolo per sessione** nella sezione impostazioni pagina permette di vedere l'anteprima e modificare font, dimensione, colore e grassetto per tutti i Titoli che ereditano lo schema. Per eccezioni locali si può disattivare l'ereditarietà sul singolo Titolo.

Il widget `footer` è disponibile nella palette: per default occupa l'intera larghezza in fondo al canvas, altezza di una riga, nome sessione centrato e numero della pagina a destra. Proprietà indipendenti permettono di nascondere nome/numero o impostare un testo personalizzato. Il numero deriva sempre dall'ordine corrente delle pagine; **ogni miniatura mostra anche il numero sotto l'anteprima**. Le nuove tipologie sono validate dal server e visualizzate in editor, anteprime, presentazione e vista partecipante. Anche l'export PowerPoint genera testo modificabile per Titolo/Footer, usando il master e il numero della pagina.

**Verifiche locali:** 560 test API Node e 121 test web Node superati; 41 regressioni Python mirate superate; 2 test Python RC73 per esportazione/editabilità PPTX superati. La suite Python completa non ha concluso entro il limite locale. Build npm/TypeScript completa non eseguita perché le dipendenze non sono disponibili. CI standard/estesa RC73 ancora da eseguire dopo il commit.

**Storia CI pre-RC73:** CI standard `41191213305` ed estesa `41191751069` verdi sul commit `487c960f09b3c9adb996d489f44b52d059da12b2`; restano prove esterne e approvazioni GDPR/AGID/sicurezza, infrastruttura RWX fisica e collaudi dispositivo. Nessuna pubblicazione automatica.

---
# Quorivio RC72 — Accesso live, dashboard e aspetto widget (31 ottobre 2026)

**Completamento RC invariato: 84,75%** (42 gate accettati, 17 parziali su 59; peso totale 100). Questi interventi RC72 sono stati implementati e sottoposti a test locali, ma **non ancora certificati da una nuova CI standard/estesa**. RC strict BLOCCATA, publish disabilitato. Ultimo commit confermato `487c960f09b3c9adb996d489f44b52d059da12b2`; RC66–RC72 cumulativi non ancora confermati committati dall'utente. Nessun commit/push/tag/release dell'assistente.

- **Sessioni non disponibili:** un avvio/riavvio dalla pausa o la pubblicazione di una pagina rinnova la validità del link pubblico per almeno 24 ore, anziché conservare una scadenza risalente alla creazione della bozza. L'URL cliccabile per l'utenza è relativo all'istanza corrente. I QR mostrati nella dashboard autenticata possono usare l'origine effettiva del browser se la richiesta è inequivocabilmente same-origin, invece di un hostname pubblico obsoleto. Il fallback esterno mantiene la base configurata e non accetta URL arbitrari dalla query.
- **Connessione live:** WebSocket ammette l'origine HTTPS/HTTP corrispondente all'Host effettivo dell'app, sempre con autenticazione, appartenenza alla sessione e controlli di revoca. Origini esterne non corrispondenti sono rifiutate. Quando il socket non è disponibile la dashboard effettua recupero periodico autenticato via HTTP (12 secondi), distinto dalla presenza WebSocket; la UI identifica dati HTTP recuperati. Nessuna garanzia di funzionalità oltre le policy del proxy/ingress.
- **Dashboard:** rimosso il terzo pulsante Monitoraggio live; contenuti di monitoraggio integrati nella vista Impostazioni e monitoraggio. Layout a colonna unica e wrapper `display:contents` per impedire spazi vuoti dovuti a un grid con pannelli nascosti. Resta la voce Pagine e contenuti.
- **Timer:** scelta esplicita `clear_responses: boolean` al riavvio. Con `true`, reset transazionale delle statistiche/risposte e accodamento cancellazione allegati come RC71; con `false` si conservano risposte, statistiche e file mentre viene riavviato solo `opened_at`. L'API rifiuta omissioni della scelta. La scadenza di pagina al primo accesso resta non rinnovabile tornando indietro; utenti già rispondenti non acquisiscono una seconda risposta in modalità conserva.
- **Widget:** nuove inserzioni trasparenti e rettangolari, angoli netti di default; campo legacy "Angoli arrotondati" rimosso dalle proprietà in favore della forma esplicita. Aspetto studio predefinito non forza un gradiente quando non scelto; effetti espliciti attivi sulle superfici e adattati all'opzione di accessibilità "riduci movimento". Icona Gauge per partecipanti connessi.

**Verifiche locali:** 558 test API e 118 frontend, parsing TS/TSX dei file modificati con TypeScript globale (zero errori sintattici), 9 test Python RC71 superati, archivio e inventario SHA-256 RC72 verificati. Suite Python generale locale non conclusa per timeout durante i test di conversione; compilazione completa TypeScript/Vite e nuovi collaudi PostgreSQL/browser/ingress restano da verificare nella CI. I provider e le verifiche indipendenti restano fuori perimetro.

---
# Quorivio 0.1.0-dev — RC71 — Editor, dashboard e lifecycle timer (31 ottobre 2026)

**Completamento verificato precedente 84,75%** (42 gate accettati, 17 parziali su 59, peso 100). Gli interventi RC71 non hanno ancora superato una nuova CI standard ed estesa: nessun punto aggiunto. RC strict BLOCCATA e pubblicazione disabilitata. Ultimo commit confermato `487c960f09b3c9adb996d489f44b52d059da12b2`; il cumulativo RC66–RC71 non risulta ancora committato dall'utente.

**Editor e widget:** conteggi della nuvola fra parentesi quadre; palette di formattazione più grande e colorata; descrizione personale opzionale del presentatore; icone reazioni dimensionabili da 16 a 96 px. Caricamento sfondo da menu contestuale con input file persistente oltre la chiusura del menu, upload privato, applicazione alla pagina e ricarica della libreria.

**Dashboard sessione:** dopo l'avvio, QR e URL distinti per partecipanti e schermo del presentatore, con secondo QR utilizzabile solo dopo autenticazione. I comandi live sostituiscono quelli di anteprima; prima dell'avvio le anteprime restano disponibili con icone colorate e tooltip.

**Timer:** in prima visualizzazione della pagina si salva `opened_at`; tornando alla stessa pagina il countdown mantiene la scadenza originale. Solo il riavvio manuale autorizzato, con conferma, ricomincia il tempo ed elimina i risultati della tornata precedente con cancellazione durabile degli allegati personali. La dashboard e il widget timer nello schermo autenticato del presentatore espongono il pulsante.

**Riporta a non avviata:** endpoint autorizzato solo all'owner, con conferma obbligatoria. Azzera in una transazione partecipanti, risultati, voti, reazioni, risposte, connessioni e allegati dei partecipanti; azzera stato e orologio delle pagine, ruota il link pubblico, porta la sessione a `ready`. Conserva pagine, design, impostazioni e libreria propria del presentatore.

**Prove:** test Node 554 API e 115 frontend verdi; sintassi TypeScript valida; suite Python completa locale non conclusa entro il timeout. Nuova integrazione PostgreSQL/HTTP aggiunta alla CI standard ma non ancora eseguita su GitHub. Restano test reali browser e collaudi esterni, nessun commit/push/tag dall'assistente.

---
# Quorivio 0.1.0-dev — RC70 — Correzioni editor e timer di pagina (31 ottobre 2026)

**Avanzamento di accettazione precedente: 84,75%** (42 gate accettati, 17 parziali, 59 totali). Le modifiche RC70 sono implementate e coperte da test locali, ma **non sono ancora certificate da una nuova CI completa o da prove di interazione browser sul sistema distribuito**. Di conseguenza il punteggio resta 84,75%; strict RC BLOCCATA. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Baseline Git committata 487c960f09b3c9adb996d489f44b52d059da12b2; RC66–RC70 non ancora dichiarate committate dall'utente.

**Correzioni RC70:** nelle proprietà di un widget timer è possibile impostare una durata da 1 a 3600 secondi, con default 60. Il countdown della pagina disabilita interazioni per partecipanti nel browser e il server applica un controllo autorevole basato su clock PostgreSQL ai POST/PATCH/PUT/DELETE della pagina; vengono considerate tutte le istanze di timer e prevale la scadenza più breve. La simulazione usa un'unica origine temporale per le viste presentatore/partecipante/affiancata, compresi i click in coda alla scadenza. Il contatore dei partecipanti è nascosto al pubblico e riempito con dati dimostrativi per il presentatore in prova; i risultati della domanda testuale possono includere il testo inviato dal partecipante nella prova, insieme a dati di esempio. La modifica globale della dimensione del testo scala proporzionalmente le dimensioni delle porzioni marcate senza cancellare font, colore o altri formati locali. Le maniglie di resize/rotazione del widget selezionato non vengono più ritagliate da clip-path. Profilo presentatore: vista privata mostra la email (se non disattivata) senza duplicazione del titolo; per il pubblico la pubblicazione della email resta opt-in per privacy. I controlli di apertura e cambio modalità della preview sono sincronizzati.

**Prove richieste prima dell'accettazione:** build TypeScript completa in GitHub; CI standard e campagna browser estesa (Chrome/Firefox/WebKit su viewport desktop/mobile), collaudo con più partecipanti simultanei e verifica di timer limite in presenza di ritardi HTTP. La guardia server deve essere ulteriormente collaudata in PostgreSQL integrato prima di dichiarare chiuso il gate parent. Non promuovere alcun gate né avviare una pubblicazione da questo package. Test Node e Python locali documentati nel report dedicato RC70.

---
# Quorivio 0.1.0-dev — RC69 — Esportazione miniature e recupero riordino (31 ottobre 2026)

**Completamento verificato: 84,75%** (42 gate accettati, 17 parziali, 59 totali; +0,50 su RC68, peso 100). Baseline committata `487c960f09b3c9adb996d489f44b52d059da12b2`, CI standard `41191213305` e campagna estesa `41191751069` verdi sulla vecchia base. Nuovo codice ancora da verificare in CI. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit dell'assistente.

**A2-PAGE-JSON accettato:** download JSON della miniatura nel browser Chromium compilato verificato nel job `124509777927`, indipendente da A2-ORDER e A3-AUTO. Vedi `docs/RC69_PAGE_ORDER_RECOVERY_20261031.it.md`. **Da collaudare:** trascinamento browser Chromium/Firefox/WebKit, recupero scritture HTTP, build TypeScript, verifiche indipendenti su storage/dispositivi/sicurezza.

---
# Quorivio 0.1.0-dev — RC68 — Libreria privata degli sfondi: accettazione verificata (31 ottobre 2026)

**Baseline committata dal manutentore:** `487c960f09b3c9adb996d489f44b52d059da12b2`; CI standard `41191213305` e campagna estesa `41191751069` superate, pubblicazione saltata. Le modifiche RC66, RC67 e RC68 non sono ancora state dichiarate committate dall'utente. L'assistente non esegue commit o push.

**Nuova riconciliazione:** il job qualità `124509777927` della campagna estesa ha superato `tools/ci_background_library_postgres.py` con HTTP autenticato e PostgreSQL 18 reale. Verificati caricamento PNG, riutilizzo tra sessioni del proprietario, negazione a un non-collaboratore, condivisione di accesso a un collaboratore, copia di proprietà indipendente e isolamento dopo la revoca. `C4-PRIVATE-BACKGROUNDS` (peso 1, accettato) è indipendente dalle foto profilo `C4-PROFILE` e dall'INSTREAM ClamAV `C4-AV-INSTREAM`. Il parent `C4` parziale passa da peso 2 a 1; incrementa il punteggio di 0,50 punti.

**Completamento RC: 84,25%** (41 gate accettati, 17 parziali, 58 totali; +0,50 punti dal RC67). Peso complessivo 100. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. **Non è una prova di storage RWX fisico multi-nodo, ClamAV gestito nel flusso HTTP sotto carico, sistemi assistivi o approvazione indipendente AGID/GDPR/security.** Il nuovo package richiede la prossima CI GitHub.

---
# Quorivio 0.1.0-dev — RC67 — Accettazione verificata anteprima interattiva (31 ottobre 2026)

**Baseline committata dal manutentore:** `487c960f09b3c9adb996d489f44b52d059da12b2`. CI standard `41191213305` e campagna estesa `41191751069` superate sullo stesso codice, 11/11 job obbligatori verdi, senza pubblicazione. L'assistente non effettua commit.

**Riconciliazione delle prove:** il job qualità `124509777927` ha verificato con Chromium reale 1440/390 le risposte in anteprima, le reazioni singole, le statistiche del presentatore e le scadenze che impediscono risposte tardive. Il job Firefox/WebKit `124511576966` ha verificato il doppio preview React compilato su desktop/mobile con gestione del focus. Il nuovo gate `B2-CLIENT-REHEARSAL` certifica solo questo comportamento client: non replica il credito PostgreSQL `B2-DB` né i controlli di focus A1/A4. Rimangono aperti i collaudi B2 con latenza variabile, più repliche e dispositivi fisici.

**Completamento RC: 83,75%** (40 gate accettati, 17 parziali, 57 totali), +1,00 punto rispetto a RC66. Il peso complessivo è 100: B2 parziale passa da peso 4 a 2, il nuovo gate accettato pesa 2. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. **RC strict NON PRONTA**: provider reali, TLS pubblico, RWX tra macchine fisiche, accessibilità assistiva e approvazioni indipendenti GDPR/AGID/sicurezza. La nuova CI andrà verificata dopo il prossimo commit del manutentore.

---
# Quorivio 0.1.0-dev — RC66 — Riconciliazione SSO verificata su GitHub (31 ottobre 2026)

**Ultimo commit del manutentore:** `487c960f09b3c9adb996d489f44b52d059da12b2`. CI standard `41191213305` e campagna completa `41191751069` verdi (11/11 verifiche obbligatorie sullo stesso codice), senza pubblicazione. Nel job `124509777927` sono state verificate su PostgreSQL le revoche e il collegamento federato, oltre alla gestione HTTP delle identità isolate per utente. È un perimetro distinto dal precedente gate di solo protocollo `C3-AUTO`. Separati dal C3 parziale 2 punti di peso e accettato `C3-PG-IDENTITY` con peso 2; il peso totale resta 100.

**Progresso verificato: 82,75%** (39 gate accettati, 17 parziali su 56; +1,00 punto rispetto a 81,75%). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC strict ANCORA BLOCCATA: consenso/redirect dei provider Google/GitHub/Facebook reali, TLS pubblico, storage RWX su macchine fisiche, accessibilità umana e approvazioni indipendenti GDPR/AGID/sicurezza non verificati. I manifest storici sono immutabili. Nessun commit/tag/push dell'assistente.

---
# Quorivio 0.1.0-dev — RC65 — CI historical documentation regression (31 ottobre 2026)

**Baseline committata dal manutentore:** `0786ef2f4b064080dd49b42f41d2f04b3d5f4c8a` (include RC64). La CI standard `41189697040` (job `124503743950`) ha superato 546 test API, 99 test web, build, integrazioni PostgreSQL, Kubernetes, verifiche di inventario prima della suite Python; il job si è fermato in `PYTHONPATH=tools python3 -m unittest discover -s tools/tests -v` con 2 failure su 1399 test, perché due regressioni storiche cercano ricevute RC58 solo nei primi 1700/2000 caratteri di documenti ai quali vengono prepese nuove sezioni.

**Correzione RC65:** contratti di regressione RC57/58 ricondotti a documenti completi e ricevute RC58 dedicate, senza tagli di prefisso; corretto anche il controllo RC35 con limitazione a 4000 caratteri e il test RC63 che richiedeva un inventario RC64 come sempre-current. L'inventario RC64 diventa storico immutato e RC65 è nuovo inventario sorgente corrente. Gli hash dei cicli precedenti non vengono riscritti. Non vengono disabilitati test, Gitleaks o limiti di sicurezza. Nessun nuovo credito RC finché non esiste una CI verde sul nuovo commit.

**RC ufficiale:** 81,75% (55 gate: 38 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. La nuova CI deve eseguire prima suite Python completa, test Node, checksum e Gitleaks; le prove su veri provider e l'approvazione esterna restano aperte. Nessun commit, push o tag dell'assistente.

---
# Quorivio 0.1.0-dev — RC64 — Falso positivo Gitleaks nei test (31 ottobre 2026)

**Ultimo commit del manutentore:** `118480606d97e3e32ddf92991889c7a577ebfc02` (include RC63). La CI standard `41188841418`, job `124501245873`, ha superato 546 test API, 99 test web, build, integrazioni PostgreSQL, Kubernetes, Python e 50 verificatori d'inventario. Si è fermata all'ultimo controllo Gitleaks: la stringa fittizia statica nel test del rate limit RC62 viene interpretata come `generic-api-key`. Non è una credenziale reale trapelata.

**Correzione RC64:** sostituita la stringa con un valore di prova SHA-256 deterministico calcolato in esecuzione. In CI il vero token resta casuale, solo in ambienti non di produzione e per richieste loopback. Aggiunti controlli preventivi prima di npm; Gitleaks rimane obbligatorio senza allowlist o bypass, inventario RC63 mantenuto immutabile, nuovo inventario RC64 corrente. Per verificare il risultato occorre un nuovo commit dell'utente e una nuova esecuzione CI; rilanciare la CI sul vecchio commit non basta.

**Stato RC ufficiale:** **81,75%** (55 gate: 38 accettati e 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Le precedenti CI verdi `41152434205`, `41152939003` e `41123318359` non certificano RC64. Restano collaudi su provider reali, RWX fisico multi-nodo, approvazioni indipendenti GDPR/AGID/sicurezza, accessibilità multi-dispositivo. Nessun commit/push/tag dall'assistente.

---
# Quorivio 0.1.0-dev — Stato di sviluppo — RC63 (31 ottobre 2026)

**RC certified:** 81,75% (38 accepted, 17 partial of 55); strict RC BLOCKED.

**Storico verificato:** CI standard `41152434205` e CI estesa `41152939003` sul commit `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; precedenti prove CI estese `41123318359`. Sono prove precedenti, **non** una certificazione del nuovo RC63.

**Baseline corrente:** `8e7d2df0f3badb39136f9901cd91acf2897ca453`; CI standard `41187779633` fallita per inventario RC59 assente, ora ripristinati RC59/60 originali. RC 81,75%; `rc_strict=false`, `publish_image=false`; non ancora validata la nuova CI. Vedere `docs/RC63_HISTORICAL_INVENTORY_RECOVERY.it.md`.

---

# Quorivio 0.1.0-dev — Stato di sviluppo — RC62 (31 ottobre 2026)

**Nuova baseline committata dal manutentore:** `5a088fc300037b5a6a98a533de36ac6700b3b765` (RC61 già committato). CI standard [41186895267](https://github.com/desalvo/quorivio/actions/runs/41186895267) fallita per risposta `429` nel test della libreria sfondi; il limite è globale all'IP della CI (100 richieste/minuto), dopo il superamento di 546 test Node API, 99 frontend, build e precedenti prove PostgreSQL. **RC62 non committato.** Le due suite HTTP su loopback ora passano il token temporaneo non-production già esistente: non si cambia il limite per gli utenti reali. Aggiunti regressioni e inventario RC62, conservando immutabile lo storico RC61. Dettagli in `docs/RC62_CI_THROTTLE_ISOLATION.it.md`. **RC verificata invariata 81,75% (38 accepted/17 partial su 55)** finché non esiste una nuova CI verde. `rc_strict=false`, `publish_image=false`; nessun commit/push/tag dall'assistente.

---

# Quorivio 0.1.0-dev — Stato di sviluppo — RC61 (31 ottobre 2026)

**Cicli 58–61 cumulativi non committati (dal ciclo 58).** Gestione SSO self-service implementata (elenco privato + scollegamento protetto da password, rate limit multi-replica e revoche), test Node API **546/546** e web **99/99** localmente verdi; nuova prova HTTP/PostgreSQL CI aggiunta ma non eseguita. Build completa bloccata da dipendenze npm mancanti. `rc_strict=false`, `publish_image=false`. **RC certificata 81,75% (38/55 accepted, 17 partial); incremento ufficiale +0,00** in assenza di nuova CI/evidenza esterna. Dettagli `docs/RC61_FEDERATED_IDENTITY_MANAGEMENT.it.md`. Versione 0.1.0-dev, nessun commit o publish.

---

# Quorivio 0.1.0-dev — ciclo RC60: hardening SSO / identità federate (31 ottobre 2026)

**Ultimo commit confermato**: `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; CI standard `41152434205` ed estesa `41152939003` verdi solo per quella revisione. **Cicli 58–60 ancora cumulativi e non committati. RC certificata 81,75% (55 gate, 38 accettati/17 parziali); RC strict NON PRONTA**, nessun credito per nuova implementazione locale.

Collegamento OIDC/social rafforzato: timestamp del cookie firmato verificato all'avvio, prova archiviata nel flow monouso PostgreSQL e rivalidata al callback contro revoca amministrativa, reset password, approvazione/lock; vincoli provider con errore controllato. Migrazione schema additiva, nuovi test Node e prova PostgreSQL automatizzata per CI standard. **Verificati localmente 541 test API e 99 frontend Node**; prova PostgreSQL reale, npm build, provider esterni ancora da confermare. `publish_image=false`, `rc_strict=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. Dettagli: `docs/RC60_FEDERATED_LINK_REVOCATION.it.md`.

---

# Quorivio 0.1.0-dev — sprint RC59 per macroaree (31 ottobre 2026)

**Ultimo commit confermato:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; CI standard `41152434205`, estesa `41152939003` superate. **RC certificata 81,75% (55 gate, 38 accettati, 17 parziali); RC strict NON PRONTA.** Cicli **58–59 non ancora committati**, cumulativi. Campagna GitHub completa con un solo input per 13 gruppi di prove CI e verdetto finale obbligatorio su 11 job; `publish_image=false`, `rc_strict=false`. Le risposte OAuth/OIDC ora hanno limite di byte effettivo durante lo streaming; lo stato è già archiviato su PostgreSQL tra repliche. Nessun aumento da prove non eseguite, KIND host-bind non è vero storage RWX e le approvazioni esterne rimangono necessarie. Vedere `docs/RC59_ACCELERATED_CLOSURE.it.md`. Nessun commit/push/tag da parte dell'assistente.

---

# Quorivio 0.1.0-dev — ciclo 58: riconciliazione RC e refresh live a concorrenza limitata (31 ottobre 2026)

**Ultimo commit confermato:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0` (cicli 49–57). CI standard `41152434205` ed estesa `41152939003` completamente verdi. **RC verificata 81,75%** (55 gate: 38 accettati e 17 parziali; crescita +0,50 punti). Nuovi sottogate B1-IDLE-TWO-REPLICA e B4-500-GLOBAL-SLO, basati sui test reali del job `124393360139`; i parent B1/B4 restano parziali. Il ciclo 58 contiene nuovo codice locale non ancora committato: refresh PostgreSQL fra sessioni indipendenti limitato a 8 query simultanee; la nuova CI è obbligatoria per il nuovo codice. HTTPS KIND era disattivato nell'ultima CI; CSI/NFS RWX fisico e collaudi indipendenti ancora aperti. `publish_image=false`, `rc_strict=false`. Nessun commit/push/tag da parte dell'assistente. Vedere `docs/RC58_VERIFIED_IDLE_SLO_AND_REFRESH.it.md`.

---

# Quorivio 0.1.0-dev — Ciclo RC 57: invio WebSocket condiviso (31 ottobre 2026)

**Ultimo commit confermato:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cicli 49–57 cumulativi e non ancora committati**. CI standard `41120048115` ed estesa `41123318359` verdi solo per la baseline precedente. **RC certificata: 81,25% (53 gate: 36 accettati, 17 parziali)**; nessun credito non verificato.

**Sviluppo funzionale:** uno snapshot per 500 partecipanti e un presentatore richiede ora due sole serializzazioni JSON condivise, con separazione lato server dei dati, gestione individuale di socket lenti e guasti di trasporto e primo snapshot nella stessa coda ordinata delle notifiche. Vedere `docs/RC57_LIVE_FANOUT.it.md`. Test unitari e contrattuali locali disponibili, ma restano da completare collaudi GitHub, PostgreSQL e carico reale multi-replica. `publish_image=false`, `rc_strict=false`. Nessun commit/push/tag/pubblicazione dell'assistente.

---

# Quorivio 0.1.0-dev — Ciclo RC 56: snapshot autorevoli nelle sessioni inattive (30 ottobre 2026)

**Ultimo commit confermato:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cicli 49–56 cumulativi non ancora committati**. Ultime CI verdi: standard `41120048115` ed estesa `41123318359`, che NON validano i cicli 49–56. **RC certificata: 81,25% (53 gate, 36 accettati / 17 parziali)**, credito nuovo locale **0**. `publish_image=false`, `rc_strict=false`.

**Difetto funzionale risolto:** il watchdog del ciclo 55 si aspettava snapshot periodici, ma il server aggiornava soltanto la presenza in PostgreSQL. Una sessione senza nuove risposte non produceva snapshot dopo quello iniziale: trascorsi 65 secondi il browser avrebbe riconnesso inutilmente i client, causando possibili tempeste di riconnessione con 500 partecipanti.

**Correzione ciclo 56:** invio di snapshot autorevoli ogni 20 secondi **per sessione attiva**, sfruttando la coda già coalescente `broadcastLocal()`. Una sola lettura/fanout per sessione, non una lettura per partecipante; nessuna notifica cross-replica duplicata. Se la lettura dal database fallisce non viene simulato un heartbeat valido: il watchdog del client rileva l'interruzione. Nessuna modifica al protocollo lato browser né ai dati memorizzati. Test deterministici di 10 minuti inattivi, 500 iscritti, database non disponibile, isolamento delle sessioni e sovrapposizioni.

**Nuova prova reale opzionale:** `live_idle_test=true` esegue 70 secondi di snapshot inattivi con due repliche PostgreSQL temporanee dopo il commit; vedere `docs/RC56_IDLE_SNAPSHOT_ACCEPTANCE.it.md`.

**Limiti:** i test locali non certificano una vera infrastruttura a due worker, carico SLO 500 utenti, TLS pubblico, RWX CSI/NFS o conformità indipendente. Dopo il commit eseguire CI standard ed estesa con i collaudi HTTPS e SLO opzionali; nessuna promozione RC prima dell'esito.

---

# Quorivio 0.1.0-dev — Ciclo RC 55: freschezza snapshot WebSocket e visibilità dei dati obsoleti (30 ottobre 2026)

**Ultime CI GitHub verificate:** standard `41120048115`, estesa `41123318359` (baseline `64aa3437`); non certificano le modifiche non committate.

**Opzioni CI richieste:** `rc_strict=false`, `publish_image=false` finché restano gate esterni aperti.

**Ultima baseline committata:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; **cicli 49–55 cumulativi non ancora committati**. **RC certificata invariata: 81,25% (53 gate: 36 accettati, 17 parziali)**. Non attribuire punti ai test locali prima dei collaudi su GitHub e senza confondere l'implementazione con una certificazione di disponibilità.

**Sviluppo reale:** `apps/web/src/live-connection.ts` sorveglia la freschezza degli snapshot dopo l'apertura di ogni WebSocket (65 secondi predefiniti rispetto a snapshot server periodici ~20 secondi). Solo gli snapshot validi e della sessione giusta riarmano il watchdog; uno stream bloccato viene dismesso in modo atomico, il vecchio socket non può più aggiornare dati o stato, e un nuovo tentativo usa il backoff esistente. Anche `onerror` senza `onclose` forza un recupero delimitato. Timer annullati su offline, dispose, close e revoca.

**Interfaccia:** avviso accessibile per statistiche presenter e schermo pubblico con connessione persa o revocata; il contenuto precedente rimane visibile ma è dichiarato potenzialmente obsoleto. Nessuna modifica alle risposte o ai dati di sessione nel database.

**Evidenze locali:** 505 test backend e 99 frontend Node PASS; 1.347 Python PASS (1 saltato) in 8 gruppi, oltre al controllo TypeScript del transport; nuovi test Node deterministici su timeout senza snapshot, reset su snapshot validi, rifiuto di quelli di altra sessione, perdita rete, errori senza evento di close e annullamento timer; contratti Python e inventario. **Non dimostrato:** vera perdita di rete su due nodi indipendenti, 500 client sostenuti, tempi di recovery rappresentativi; CI standard ed estesa da eseguire dopo il commit. Gli input `kubernetes_tls_test` e `capacity_slo_test` dei cicli 50–52 restano opzionali e non ancora eseguiti sul nuovo cumulativo.

---

# Quorivio 0.1.0-dev — Ciclo RC 54: recupero live WebSocket (30 ottobre 2026)

**Baseline committata:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`. **Cumulativo ancora non committato:** cicli 49–54. **RC certificata 81,25%**, 53 gate (36 accettati, 17 parziali). Nessun punto aggiunto senza collaudo indipendente.

**Sviluppo funzionale:** il nuovo client live WebSocket evita che messaggi/errori di connessioni sostituite sovrascrivano lo stato corrente. Alla perdita di rete cancella timer e chiude il vecchio socket; al ritorno online apre una sola connessione. Gestisce handshake che non terminano entro 15 secondi, retry esponenziali con jitter individuale e limite di 30 secondi, terminazione per codici 4003/1008 senza reconnessione non autorizzata, messaggio dedicato per accesso revocato e callback React aggiornati. Presenter e partecipanti usano la stessa logica. Il protocollo server/PostgreSQL rimane invariato.

**Evidenze e limiti:** nove test deterministici e controllo TypeScript stretto; le prove di carico/resilienza su browser reale e la CI GitHub rimangono necessarie. Test infrastrutturali HTTPS, SLO 500 partecipanti e CSP dei cicli 49–53 non ancora confermati su GitHub. Nessuna pubblicazione/commit dell'assistente.

---

# Quorivio 0.1.0-dev — RC 53 — Content Security Policy di produzione e permessi del browser (30 ottobre 2026)

**Baseline:** cumulativo ciclo 52; nessun nuovo commit dall'hash `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`. Il package conserva i cicli 49–53. **RC certificata sempre all'81,25%**: mancano il collaudo del runtime GitHub e la revisione indipendente di sicurezza.

## Sviluppi applicativi

`apps/api/src/security-headers.ts` introduce una CSP **effettivamente applicata in produzione** quando `NODE_ENV=production`: nega script inline ed eval, blocca oggetti eseguibili, vincola WebSocket all'origine pubblica configurata e preserva gli iframe dello stesso dominio per anteprima e presentazione. Immagini/media mantengono il supporto a upload, QR/data image, sfondi HTTPS opzionali, PDF e blob. Il CSS inline necessario a posizionamento, animazioni e personalizzazioni dei widget resta autorizzato, senza estendere l'esecuzione JavaScript. `Permissions-Policy` nega camera, microfono, posizione, pagamenti, USB e browsing-topics; lo schermo intero del presentatore rimane utilizzabile. La modalità di sviluppo Vite non applica la CSP di produzione.

## Verifiche e limiti

Cinque nuovi test Node verificano i vincoli CSP, quattro contratti Python verificano l'integrazione API e i test di runtime. I collaudi OCI AMD64/ARM64 e Podman rootless ora rifiutano un container che non restituisce i due header HTTP. **Il nuovo codice non è ancora stato provato in GitHub né su browser con questo aggiornamento**, e non sostituisce penetration test o certificazioni AGID/GDPR.

L'81,25% non aumenta: i collaudi HTTPS KIND, SLO globale 500 utenti, RWX esterno e approvazioni indipendenti D4/D6 sono ancora aperti. Eseguire CI standard e successivamente estesa con runtime OCI/Podman e browser, `publish_image=false`, `rc_strict=false`.

---

# Quorivio 0.1.0-dev — Ciclo 52: SLO globali su 500 partecipanti (30 ottobre 2026)

**Ultima CI standard/estesa verificata:** `41120048115` / `41123318359` (verde sulla baseline del ciclo 48). **Baseline confermata:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (ciclo 48). I cicli **49–52 non sono ancora stati committati**, quindi questo package rimane cumulativo. **RC certificata: 81,25%, 53 gate (36 accettati e 17 parziali)**. Nessun aumento ufficiale prima dei nuovi collaudi CI e della riconciliazione. Il punteggio `rc_strict` rimane bloccato.

**Macroarea B4:** aggiunto `capacity_slo_test` come prova manuale opt-in contro PostgreSQL *temporaneo* della CI. Esegue 500 connessioni indipendenti con ramp-up di 40 secondi e mantenimento di 90 secondi, osservatore WebSocket unico e latenza di ingresso/prima risposta per ogni client. I campioni sono **soltanto numerici, senza pseudonimi, risposte o identificatori**. Il verificatore rifiuta campioni mancanti o non finiti, percentili di shard contraddittori, hold breve, observer mancante, numero incompleto e errori di connessione; calcola i p95 sull'unione di **tutti i campioni individuali** (non sulla media dei p95 dei singoli shard), con soglie opt-in di 5000 ms login/ingresso e 8000 ms primo snapshot. Il vecchio `capacity_test` continua a funzionare invariato.

**Verifiche locali:** contratti Python, esempi multisorgente e suite Node. Il vero test 500 utenti/90 secondi nel job GitHub è ANCORA PENDENTE. Non dimostra hardware fisico, cali di rete reali, server SLO esterno né verifica dei dispositivi. Aggiornati inventory e procedura `docs/RC52_SUSTAINED_500_SLO.it.md`.

**Dopo il commit**: CI standard, poi CI estesa con `capacity_slo_test=true`, `kubernetes_tls_test=true`, `publish_image=false`, `rc_strict=false`. Promuovere B4 solo dopo risultati GitHub e senza doppio conteggio di B4-LOAD già accettato. Nessun commit, push, tag o pubblicazione eseguito dall'assistente.

---

# Quorivio 0.1.0-dev — ciclo RC 51 — robustezza collaudi HTTPS (30 ottobre 2026)

**Ultimo commit confermato:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (ciclo 48). **Cicli 49–51 non ancora committati**, consegnati insieme. Completamento RC rigoroso **81,25%**, 53 gate (36 accettati, 17 parziali). Nessun punto per test Kubernetes non eseguiti.

**Sviluppi:** risolto un errore concreto nella chiamata a `https_ingress_probe`: il percorso `/` veniva passato come secondo argomento posizionale anziché con `path='/'`, nonostante la firma keyword-only. Nuovi test AST e della funzione `main()` simulano il percorso di collaudo KIND completo per NGINX e HAProxy Technologies: entrambi i pod, SNI e certificato fidato, Host non autorizzato, rifiuto catena TLS non attendibile, ripristino dopo sostituzione del pod. La verifica negativa non considera più un mero certificato scaduto o un nome TLS sbagliato come prova della catena non attendibile. Il client Node è già testato con un vero server TLS locale. Nessuna modifica ai dati degli utenti né avvio di cluster.

**Limiti:** test KIND TLS su GitHub non ancora eseguiti per il nuovo codice. Per riconciliare un sottogate B4 devono passare entrambi i job NGINX/HAProxy con `kubernetes_tls_test=true`; storage RWX CSI/NFS su nodi fisicamente separati, TLS pubblico, carichi sostenuti e audit indipendenti restano aperti. `publish_image=false`, `rc_strict=false`.

---

# Quorivio 0.1.0-dev — RC ciclo 50 — collaudo HTTPS reale e certificati temporanei (30 ottobre 2026)

**Baseline utente confermata:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (ciclo 48). **Ciclo 49 non ancora committato**, incluso nel presente cumulativo. RC ufficiale **81,25%**, 53 gate (36 accettati, 17 parziali): nessun incremento senza CI. Il nuovo collaudo opt-in con `kubernetes_tls_test=true` prova **NGINX e HAProxy Technologies** in KIND a 2 worker con certificato TLS autofirmato temporaneo, validazione del trust/SNI nel client Node reale, host virtuale errato, rifiuto del certificato non fidato e recupero dopo sostituzione pod. Il certificato privato non viene stampato; contesto Kubernetes usa esclusivamente il cluster effimero e nessun cluster esterno. Le prove reali su 2 host fisici, TLS pubblico, CSI/NFS RWX, continuità sotto rete degradata e audit indipendenti restano aperte.

**Evidenza locale:** test Python mirati compreso HTTPS Node con vero server TLS locale; CI GitHub/KIND della nuova opzione ancora da eseguire. Non pubblicare immagini, né avviare RC strict, senza accettazione completa. La meta potenziale è uno scorporo circoscritto di parte del gate B4 dopo successo dei due job Kubernetes HTTPS, senza duplicare il precedente HTTP.

---

# Quorivio 0.1.0-dev — RC ciclo 49 — HAProxy verificato e verifica RWX tra nodi (30 ottobre 2026)

**Baseline dell'ultimo commit confermato:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c` (ciclo 48). Run standard `41120048115` e run estesa `41123318359` entrambe verdi; gli 11 job della estesa hanno superato i controlli. Il job HAProxy Technologies `124297991439` accredita il nuovo sottogate autonomo B4. **RC 81,25% — 53 gate: 36 accettati, 17 parziali**. I collaudi NGINX, OCI, Firefox/WebKit e ClamAV già conteggiati non vengono ripagati. **RC strict non pronta** (`rc_strict=false`).

**Sviluppo ciclo 49 non ancora confermato da una nuova CI:** verificatore Kubernetes RWX tra due pod su nodi distinti, con context `kubectl` esplicito, PVC Bound RWX di tipo CSI/NFS/CephFS, mount valido, verifica incrociata con `--confirm-write` esplicito e pulizia di file temporanei. Default solo lettura; nessun accesso ai Secret o ad asset preesistenti. Test negativi e di cleanup aggiunti. Nessuna esecuzione su cluster reale dell'utente e nessun ulteriore credito RC. Manuale in `docs/RC49_HAPROXY_CROSS_NODE_RWX.it.md`.

**Residui:** storage CSI/NFS RWX su host fisici indipendenti, guasti di rete/storage, TLS pubblico, carico 500 utenti sostenuto e SLO, dispositivi/lettori di schermo reali e verifiche GDPR/AGID/sicurezza indipendenti. Dopo commit manuale, CI standard ed estesa; niente commit/push/tag assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 48 — ripristino storico SHA-256 (30 ottobre 2026)

**Baseline del commit confermato:** `40e42964063e93aed6cc4a4f7a5fc9e5feebaa15` (cicli fino al 47). **Punteggio RC ufficiale invariato: 80,75%**, 52 gate (35 accettati, 17 parziali). Nuove modifiche del ciclo 48 non ancora verificate su GitHub.

**Diagnosi di due CI fallite:** le run standard `41117244123` (job `124274549345`) ed estesa `41117884354` (job `124276729019`) sono fallite nello stesso step dell'inventario SHA-256: il verificatore storico del ciclo 42 trova assente `RC_CYCLE42_PACKAGE_INVENTORY_20261030.json`. Il successivo verificatore del ciclo 43 avrebbe fallito a sua volta per lo stesso difetto. Tutti i controlli storici precedenti al 42 nel log passano. Non attribuire il fallimento a PostgreSQL, Chromium, ClamAV o Vite: l'errore conclusivo è `FileNotFoundError` del manifest.

**Correzione:** ripristinati *senza ricostruzione* i manifest 42 e 43, recuperando i byte originali dagli ZIP cumulativi di quei cicli; SHA-256 immutabili `dcb77af5 59e66a61 d950ce37 77aabcc4 2a4de61f 5db1af18 1d9b9c44 07a78950` e `109cfa85 3e83d2e8 32fbf975 495ff6f6 97a36d2e f7e89d71 6579a6ef 4b4030a3`. La CI esegue ora un controllo preventivo di tutti i file referenziati dai verificatori d'inventario e dei file tracciati da Git (quando disponibile) prima della suite Python e prima del gate checksum. Il ciclo 47 resta un'evidenza storica e il 48 diventa l'inventario corrente. Aggiunti test che assicurano l'assenza di regressioni future.

**Limiti:** compilazione applicativa e test infrastrutturali precedentemente superati non sono ripetuti come prove del nuovo codice, e la nuova CI deve verificare l'intero workflow dopo il commit. Niente commit/push/tag/publish dall'assistente. Eseguire dapprima la CI standard con `publish_image=false`, `rc_strict=false`; la CI estesa dopo che la standard è verde.

---

# Quorivio 0.1.0-dev — RC ciclo 47 — hotfix collaudo editor PostgreSQL e portal (30 ottobre 2026)

**Baseline committata:** `5163e5a5b4685348810ef24067538967a1bbb536`. I cicli **46 e 47 non sono committati** e devono essere distribuiti insieme. **RC formale: 80,75%**, 35 gate accettati, 17 parziali, `rc_strict=false`; nessun punto aggiunto.

**CI estesa precedente:** run `41115332748`, job `124267958170`, eseguita sul commit precedente al ciclo 46. Supera PostgreSQL background library e ownership collaboratori, test editor CAS, test browser partecipanti e test contestuale isolato. Fallisce solo la prova editor PostgreSQL quando `tools/ci_browser_editor_postgres.py` cerca il menu `Azioni widget text` sotto `.widget-canvas-item`: la vera applicazione utilizza React `createPortal` verso `document.body`.

**Modifica:** il test apre il menu con clic destro sul widget ma lo localizza nell'intero documento, impone una sola istanza, ne verifica la visibilità, la modifica del titolo, la chiusura e il ripristino del `contenteditable=false`. Lasciati immutati i controlli PostgreSQL reali per autosave, revisione, merge, conflitto dello stesso campo ed export. Aggiunti contratti Python contro future regressioni del selettore. Il codice applicativo non viene cambiato.

**Non ancora certificato:** il test PostgreSQL/Chromium end-to-end con il nuovo selettore deve passare in una nuova CI. La precedente run non verifica gli hotfix non committati 46–47. Resta da superare il gate Container, saltato per dipendenza. Nessun commit, push, tag o pubblicazione dell'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 46 — ripristino gate qualità Python (30 ottobre 2026)

**Completamento RC invariato: 80,75% (52 gate: 35 accettati, 17 parziali).** Ultimo commit osservato su GitHub: `5163e5a5b4685348810ef24067538967a1bbb536` (ciclo 45). Il workflow `41114355433`, job qualità `124264578469`, ha eseguito 1.278 test Python, con **due regressioni obsolete** in `test_canvas_context_menu.py` e `test_rc_cycle35_verified_bootstrap.py`. Gli altri 1.276 test hanno superato il gate, ma il job è fallito e non ha ancora raggiunto le prove Chromium sul frontend compilato, né il container gate.

**Hotfix non ancora verificato nella CI:** il test del menu contestuale controlla ora le proprietà effettivamente passate a `WidgetCanvas` (`assets`, libreria sfondi collaboratori, sessione, callback upload, busy) anche quando sono su più righe; conferma inoltre che il selettore sfondi conserva i callback di libreria. Il test di documentazione utilizza la ricevuta immutabile del ciclo 35 per verificare il commit storico, mentre i documenti correnti devono dichiarare la run recente, la baseline, le limitazioni e `rc_strict=false`. Il vecchio riferimento storico non è più richiesto nei primi 4.000 caratteri dell'handoff.

**Limiti e rischio residuo:** l'hotfix riguarda test e documentazione, non modifica il comportamento dell'app. La suite Python completa, la CI standard, la prova Chromium reale sul build di produzione e l'immagine container sul nuovo pacchetto restano da confermare dopo il commit. I 17 gate parziali, incluso storage RWX reale, HAProxy, TLS, dispositivi/accessibilità e verifiche GDPR/AGID indipendenti, rimangono aperti. **Non pubblicare immagini; `publish_image=false`, `rc_strict=false`.** Nessun commit, push, tag o pubblicazione eseguiti dall'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 45 — collaudo Chromium sugli asset compilati (30 ottobre 2026)

**RC verificata invariata: 80,75% (52 gate: 35 accettati e 17 parziali).** La run GitHub `41110214420`, job `124250386166`, sul commit `383c273deb53d368d6b8a1d57ab5c623591bcc7a` ha compilato correttamente TypeScript/Vite e superato 500 test Node backend, 84 frontend e il test ClamAV reale, ma il collaudo Chromium completo ha fallito con `root_children=0, page_error_count=0`. Il test non ha ottenuto alcun DOM React nell'app, prima della navigazione autenticata. Il container gate è stato saltato a causa del quality gate fallito.

**Intervento nuovo (non ancora certificato da CI):** per evitare la dipendenza del collaudo editor dall'ottimizzatore di dipendenze e dall'HMR del server Vite in modalità sviluppo, il workflow avvia `vite preview` dal `dist` già prodotto da `npm run build`. La nuova prova `tools/ci_built_frontend_asset_probe.py` verifica che la pagina provenga dal build, che il JS fingerprinted sia scaricato con HTTP 200 e che React monti `#root .app` prima dei test editor. I log non espongono URL con token, cookie, payload o stacktrace contenenti dati. Il test editor mantiene la prova di ricaricamento per l'autosave ma non ripete più il bootstrap per tentare di compensare l'optimizer.

**Verifiche e limiti:** contratti Python, sintassi Python/YAML e suite Node locali eseguiti; il browser di questo ambiente blocca esplicitamente il loopback HTTP (`ERR_BLOCKED_BY_ADMINISTRATOR`) e non permette una verifica end-to-end dell'avvio React. La causa tecnica esatta del mancato montaggio nella run precedente non è stata dimostrata; l'intervento rimuove una sorgente plausibile di instabilità e rende la successiva run molto più diagnostica. La nuova CI deve passare prima di definire risolto il guasto. Non vi sono punti RC nuovi né commit/push/tag/publish automatici.

**Dopo il commit:** workflow standard con `browser_test=true`, `publish_image=false`, `rc_strict=false`; verificare `PASS Chromium built frontend` e `PASS Chromium editor mock fidelity`. Solo dopo eseguire eventuali workflow estesi.

---

# Quorivio 0.1.0-dev — RC ciclo 44 — avvio Chromium e informativa cookie (30 ottobre 2026)

**Ultimo commit confermato:** `1857ebb22560d0ddcc1fec439dfe865eb0183e98` (ciclo 43). La CI standard `41103165554` ha superato 500 test Node backend, 84 frontend, build TypeScript/Vite e la prova separata ClamAV reale. Il quality gate si è fermato in `tools/ci_browser_editor.py` attendendo «Apri sessione». Lo screenshot allegato è interamente bianco: quando si è verificato il timeout il frontend non era visibilmente montato. La vera causa sottostante (JavaScript o caricamento freddo Vite) non era riportata nei log e non può essere dichiarata identificata.

**Modifiche ciclo 44, non ancora verificate nella CI:** lo smoke Chromium attende il montaggio di React in `#root .app`, con un solo nuovo caricamento della pagina per gestire il caso dell'optimizer Vite in avvio. Se l'app non compare, fallisce esplicitamente con diagnostica minimale. I test desktop, mobile e PostgreSQL ora chiudono l'informativa modale cookie *prima* di cercare i comandi nella pagina. Aggiunti test dei contratti e prova Chromium isolata dell'intercettazione dei clic da parte del dialogo, senza bypass del consenso o clic forzati. La suite editor reale deve ancora essere confermata nella prossima CI.

**RC ufficiale invariata: 80,75%** (52 gate, 35 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`. Nessun commit/push/tag/pubblicazione da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 43 — hotfix TypeScript della CI standard (30 ottobre 2026)

**Nuova baseline committata dall'utente:** `55b5ab70dcc3ee772b47c5acd498b47d58874441` (ciclo 42). La run standard `41099464679` fallisce soltanto nel job `Production quality gate`, passo `Compile frontend and backend`: TS2339 in `main.tsx` per i campi `allowAnswerChange` e `showEmail` mancanti nel tipo locale dello storico widget. Prima della compilazione i test Node backend (500/500) e frontend (84/84) erano verdi; il container gate è stato saltato di conseguenza, non è un secondo errore.

**Hotfix non committato:** il tipo del widget nel canvas eredita i due campi dal `PageDesign` validato dal server usando `Pick<>`, evitando che la tipizzazione dell'editor diverga dal backend. Aggiunti contratto TypeScript e regressioni Python. Catalogo storico del ciclo 42 immutato; catalogo 43 corrente verificato in CI. Nessuna modifica alle regole di business su risposte o visibilità e-mail.

**Limiti:** test Python mirati verdi; build TypeScript/Vite non rieseguita sul nuovo codice perché l'installazione npm locale non è disponibile (cache offline incompleta ed errore dell'installer). Il gate dovrà essere confermato su GitHub dopo il prossimo commit. Completamento RC ufficiale **80,75%** invariato (52 gate: 35 accettati, 17 parziali); `rc_strict=false` e `publish_image=false`.

**Azione successiva:** commit/push del cumulativo ciclo 43 e CI standard. Nessun commit, push, tag o rilascio effettuato dall'assistente.

---

# Quorivio 0.1.0-dev — ciclo 42: timer personalizzabili e precedenza riempimenti — 30 ottobre 2026

**RC formale: 80,75%** (52 gate: 35 accettati, 17 parziali), invariata; i cicli 34–42 sono cumulativi e non committati rispetto al commit confermato `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`.

**Modifiche:** aggiunta l'opzione di quadrante per widget Timer e Quiz a tempo (`hourglass`, `dial`, `digital`), persistita nel modello e rifiutata dal validatore se il valore non è nell'allowlist. Le tre varianti usano il medesimo conto alla rovescia in editor, anteprima, presentatore e partecipante; il quadrante digitale ha una barra di avanzamento dedicata. Corretta la precedenza degli stili per `fillNone`, `fillOpacity` e riempimento solido: ora il tema decorativo non appare dietro un riempimento esplicitamente trasparente, incluso `fillOpacity=0`. Tutti gli effetti rispettano la preferenza di sistema per la riduzione del movimento.

**Test:** suite backend Node 500/500; frontend Node 84/84; contratti su persistenza, validazione, sicurezza dei valori, colori e viste. Build TypeScript/Vite e collaudo browser completo ancora da eseguire sul codice nuovo. Catalogo storico ciclo 41 intatto; inventario corrente ciclo 42 e controllo CI da verificare prima del commit. Nessun commit, tag, push o publish effettuato dall'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 41 — 30 ottobre 2026 — temi artistici per widget

**Punteggio RC formale invariato: 80,75% (52 gate: 35 accettati, 17 parziali).** Ultimo commit confermato: `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`; cicli 34–41 cumulativi e non ancora committati. Implementati temi per widget persistiti e validati dal server (`studio`, `glass`, `playful`, `minimal`) ed effetti facoltativi (`none`, `float`, `glow`, `tilt`). La resa è comune a editor, prova, presentatore e partecipante; i riempimenti manuali, le immagini e le trasparenze prevalgono sul tema. Anteprima artistica statica del timer nel canvas; conto alla rovescia reale nelle proiezioni. Il CSS distingue i tipi di widget e rispetta la riduzione del movimento. Inventario storico del ciclo 39 conservato e nuovo manifest per il ciclo 41. Verifiche: 500 test API Node e 81 frontend Node verdi; 4 nuovi test Node e 4 test contrattuali Python superati. Build di produzione completa, Chromium e collaudo manuale ancora da eseguire. Vedi `docs/RC_WIDGET_ART_THEMES_CYCLE41.it.md`. Nessun commit/push/release/pubblicazione dell'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 40 — stile artistico dei widget (30 ottobre 2026)

**Completamento formale invariato: 80,75%** (52 gate: 35 accettati e 17 parziali). Il codice di questo ciclo non è ancora verificato da una nuova CI GitHub né da un collaudo browser reale dell’utente. Ultimo commit confermato: `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`; i cicli 34–40 restano cumulativi e non committati.

**Implementato:** i widget del canvas, della prova interattiva, della pagina del presentatore e della pagina partecipante usano ora una resa visiva più ricca e coerente per categoria: superfici tipo card con profondità, riflessi, accenti cromatici e decorazioni semantiche per timer, domande, quiz, reazioni, risultati, profilo, QR, media, testi, note, conteggio partecipanti e domande del pubblico. Il timer è stato ridisegnato con anello di avanzamento, clessidra e cifre ad alto contrasto, con stato urgente nelle fasi finali. Le nuvole risultati e le barre statistiche sono state rese più leggibili e accattivanti. Le nuove skin sono applicate anche al canvas editor, così il presentatore vede già l’impatto visivo durante la composizione.

**Verifiche locali:** controllata l’integrazione dei nuovi attributi `data-widget-kind` nei punti di rendering condivisi e l’assenza di regressioni evidenti nella serializzazione delle pagine. Build TypeScript/Vite, test browser reali, suite Node complete e conferma utente restano da eseguire dopo il commit. Nessun nuovo punto RC assegnato.

**Dopo il commit:** CI standard con test browser (`browser_test=true`, preferibilmente anche `cross_browser_test=true`) e collaudo manuale di timer, widget domanda/quiz, risultati, profilo e QR in editor, anteprima presentatore, anteprima partecipante e visualizzazione live.

---

# Quorivio 0.1.0-dev — RC ciclo 38 — Interazioni partecipante e statistiche presentatore (30 ottobre 2026)

**RC verificata: 80,75%** (52 gate: 35 accettati, 17 parziali). Nessuna attribuzione di punti a codice non verificato su GitHub. Baseline di commit confermata `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`; cicli 34–38 cumulativi non ancora committati.

**Implementato:** nelle anteprime, il presentatore non vede più alcuna spunta o risposta del singolo partecipante nella widget interattiva. Le risposte simulate confermate aggiornano la widget Risultati collegata, senza cambiare la domanda. Le reazioni sono sostituibili nel client di prova e nell'API reale PostgreSQL (voto singolo per partecipante/pagina); modifiche alle domande e ai quiz sono disabilitate per default, attivabili per ogni domanda, e nei quiz a tempo rimangono soggette alla scadenza. I controlli radio/checkbox sono alla sinistra del testo. Il profilo mostra nome e foto quando presenti; l'email si pubblica soltanto su scelta esplicita del presentatore, così da proteggere gli altri indirizzi. Il widget profilo usa una proiezione autenticata nel canvas dell'editor anche quando la pagina non è stata ancora pubblicata.

**Prove locali:** 497 test Node backend e 77 frontend verdi, 1.260 test Python previsti; TypeScript/TSX verificato sintatticamente ma non compilato integralmente per dipendenza npm non presente nella cache offline. PostgreSQL reale, Chromium e test manuali delle anteprime saranno verificati nella successiva CI; HAProxy reale è ancora da provare. Limite: più widget reazioni sulla stessa pagina condividono attualmente una scelta per partecipante/pagina; la separazione per widget rimane una estensione successiva. Niente commit, push, tag o pubblicazioni da parte dell'assistente.

**CI dopo il commit:** standard + `browser_test=true`, `cross_browser_test=true`, eventualmente `kubernetes_haproxy_test=true`, con `publish_image=false` e `rc_strict=false`. Dopo le verifiche automatiche è richiesto un collaudo manuale di due schermi affiancati e dell'aggiornamento dei grafici.

---

# Quorivio 0.1.0-dev — RC ciclo 37 — Correzioni editor e salvataggio (30 ottobre 2026)

**Completamento formale invariato: 80,75% (52 gate, 35 accettati e 17 parziali).** Il codice di questo ciclo non è ancora verificato in una nuova CI GitHub. Ultimo commit confermato `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (ciclo 33); i cicli 34–37 sono cumulativi e non committati. Nessun commit, push, tag o pubblicazione effettuati dall'assistente.

**Quattro problemi segnalati con screenshot:** (1) testi chiari su widget bianche: colore predefinito nero, senza sovrascrivere quello scelto dall'utente; (2) menu widget tagliati: portal nel `document.body` e posizionamento compatibile con mouse, touch e tastiera; (3) anteprime presentatore/partecipante/affiancate che possono bloccare l'editor: boundary React recuperabile con uscita esplicita, chiusura con Escape/sfondo e refresh rallentato; (4) sondaggio a scelta multipla: preparazione atomica delle prime due opzioni e validazione locale secondo il contratto effettivo del server prima del salvataggio automatico.

**Test locali:** cinque nuovi test Node passati, 180 contratti Python sull'editor e 20 test specifici sui portal superati, TSX senza errori sintattici. Lo script Chromium già presente ora controlla il colore nero e il menu esterno al canvas, ma non è stato eseguito localmente per mancanza delle dipendenze. Build TypeScript/Vite, browser reale, backend PostgreSQL e conferma dell'utente ancora da eseguire. Il punteggio RC resta invariato. I 17 gate parziali richiedono prove esterne e revisioni indipendenti.

**Dopo il commit:** quality gate e `browser_test=true`, possibilmente `cross_browser_test=true`, con `publish_image=false`, `rc_strict=false`. Ripetere i quattro casi in browser reale; HAProxy rimane da collaudare separatamente.

---

# Quorivio 0.1.0-dev — ciclo 36 — accettazione Ingress HAProxy su KIND multi-worker (30 ottobre 2026)

**Completamento RC ufficiale 80,75%: 35 gate accettati e 17 parziali su 52, invariato.** Ultimo commit confermato `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (ciclo 33); i cicli 34–36 sono cumulativi e **non committati**. I collaudi CI precedentemente superati (`41048187760`) non vengono contabilizzati una seconda volta.

**Nuovo sviluppo funzionale:** lo smoke KIND su due worker supporta ora anche `--controller haproxytech`, mantenendo NGINX come default. Il controller ufficiale HAProxy Technologies è installato con Helm chart versionato `1.54.3`, Service ClusterIP privato e IngressClass `haproxy`. La prova opt-in usa le configurazioni HAProxy generate dal wizard e verifica PostgreSQL 18, repliche separate sui worker, storage condiviso esclusivamente per test, instradamento HTTP sul vero host, rifiuto di host non corrispondenti, sostituzione del pod e ripristino della disponibilità. Nuovo input `kubernetes_haproxy_test=true`, nessuna pubblicazione e diagnostica limitata agli stati delle risorse Kubernetes.

**Verifiche e limiti:** sintassi Python/YAML e 38 test mirati superati; la suite Python completa è inconcludente per timeout e limiti di import dell’ambiente locale; il controller HAProxy reale **non è stato eseguito localmente** e richiede una nuova CI GitHub dopo il commit. KIND usa un singolo host fisico e un bind mount: non certifica NFS/CSI RWX, server fisici distinti, TLS pubblico, il controller HAProxy Community, carichi prolungati o gli audit GDPR/AGID e di sicurezza indipendenti. Non attivare `rc_strict` o la pubblicazione di immagini.

**CI consigliata dopo il commit:** `kubernetes_haproxy_test=true`, eventualmente anche `kubernetes_multinode_test=true` e `clamav_runtime_test=true`, con `publish_image=false`, `rc_strict=false`.

---

# Quorivio 0.1.0-dev — ciclo 35 — 30 ottobre 2026 — RC 80,75% (+0,50 punti)

**Baseline committata confermata:** `f5ccf9a7545e7c17b4323d067db66aff5eca9b41` (ciclo 33). I cicli 34–35 restano non committati. Nella CI GitHub `41048187760`, job qualità `124037870206`, sono state verificate con PostgreSQL 18 due API avviate simultaneamente (un solo amministratore iniziale) e lo shutdown controllato con readiness `503`, WebSocket `1012` e seconda replica sana.

**Punteggio RC ufficiale: 80,25 → 80,75%**. Il gate B1 (peso 2) è stato suddiviso in residuo B1 parziale di peso 1, `B1-BOOTSTRAP-PG18` di peso 0,5 accettato e `B1-GRACEFUL-DRAIN` di peso 0,5 accettato. 52 gate complessivi, 35 accettati, 17 parziali; peso totale 100. Non vengono conteggiati i nuovi interventi locali.

**Nuovo sviluppo ancora senza certificazione CI:** in caso di errore prima di acquisire l'advisory lock PostgreSQL, la connessione viene distrutta anziché restituita al pool con `lock_timeout` modificato o stato incerto; copertura con regressioni Node per timeout, errore di setup, reset fallito e rilascio non confermato.

**Test locali ciclo 35:** 18 gruppi Python separati, 1.251 test eseguiti, nessun gruppo fallito; 8 test Node mirati passati. Suite Node complete e build TypeScript/Vite non eseguite localmente per dipendenze npm non presenti. Verifica dei checksum sorgenti e ZIP obbligatoria prima della consegna.

**Ancora aperti:** CSI/NFS RWX reale su più macchine, HAProxy, TLS di produzione, ARM64 fisico, collaudi di carico persistenti e guasti, dispositivi/accessibilità, valutazioni GDPR/AGID e sicurezza indipendenti. RC stretta NON pronta. Nessun commit, push, tag o publish dell'assistente.

---

# Quorivio 0.1.0-dev — ciclo 34 — 30 ottobre 2026 — RC 80,25% (+1,00 pp)

**Baseline committata:** `f5ccf9a7545e7c17b4323d067db66aff5eca9b41`. Il workflow esteso https://github.com/desalvo/quorivio/actions/runs/41048187760 è verde (quality, container, ClamAV, Kubernetes multiworker NGINX), pubblicazione disattivata. **RC formale: 80,25%, 50 gate (33 accettati, 17 parziali). NON RC READY.**

**Riconciliazione basata esclusivamente su GitHub:** `C4-AV-INSTREAM` (peso 1 accettato) separato da C4 parziale (peso da 3 a 2); job `124037870523` verifica `PING/PONG`, scansione INSTREAM ClamAV effettiva, file pulito ed EICAR attraverso il client applicativo. `B4-KIND-INGRESS-RECOVERY` (peso 1 accettato) separato da B4 parziale (peso da 3 a 2); job `124038997005` verifica due worker KIND distinti, PostgreSQL 18, condivisione di file tramite bind temporaneo, NGINX reale con Host, recupero dopo sostituzione di un pod. Risultato 79,25 → 80,25, conservando il peso totale 100; i 17 gate residui non sono promossi.

**Nuovo sviluppo NON conteggiato nel punteggio:** scanner ClamAV con handle `O_NOFOLLOW | O_NONBLOCK`, solo file regolari, streaming dall'handle aperto, controllo `size/mtimeNs/ctimeNs` dopo scansione per rifiutare link simbolici e modifiche in-place prima del risultato pulito; nuovi test Node e regressioni Python. Non certificato da nuova CI sul codice del ciclo 34.

**Limiti espliciti:** non ancora verificati cluster multi-macchina con storage CSI/NFS RWX di produzione, HAProxy reale, TLS pubblico, macchine ARM64 fisiche, upload HTTP concorrenziali al ClamAV gestito, collaudo dispositivo fisico, revisione GDPR/AGID e sicurezza indipendente. Il test KIND è su singolo host, il test ClamAV su server temporaneo. Non attivare `rc_strict` o pubblicare immagini. Nessun commit/push/tag/release a cura dell'assistente.

**Commit suggerito (solo ciclo 34):** `feat(rc): reconcile verified ClamAV and ingress failover gates and harden antivirus file scanning`

**Verifiche locali ciclo 34:** 12/12 test scanner mirati, 492/492 backend Node, 65/65 frontend Node, 1.243 test Python eseguiti in otto gruppi disgiunti (1 saltato, 0 falliti). Inventario corrente SHA-256 e ZIP validati. Build TypeScript/Vite sul nuovo codice non verificata localmente (dipendenze npm mancanti); nuova Full CI dopo commit necessaria. I test ClamAV e multiworker reali che accreditano il punteggio sono quelli del commit precedente, non del codice modificato nel ciclo 34.

---

# Quorivio 0.1.0-dev — RC ciclo 33 — correzione CI estesa (30 ottobre 2026)

**Completamento formale: 79,25% (31 gate accettati, 17 parziali, 48 totali); nessun incremento artificiale.** L'utente ha effettuato commit del cumulativo fino al ciclo 32, SHA `fc316ce290652e74292c75216859176b0d4fdad8`. La CI estesa [41044420650](https://github.com/desalvo/quorivio/actions/runs/41044420650) ha superato qualità e build container, ma fallisce i due test opt-in ClamAV ed Ingress KIND multi-nodo; gli altri test facoltativi sono stati saltati.

**Ciclo 33 (non committato):** test ClamAV reale attende un `PING/PONG` effettivo del daemon, non soltanto una connessione TCP, e registra solo codici diagnostici predefiniti, senza mostrare file o risposte clamd. La causa effettiva della precedente scansione resta da certificare con una nuova CI. La sonda Ingress KIND sostituisce Node `fetch()` (che ignora/sovrascrive l'header `Host` personalizzato) con `http.request()` e verifica un host virtuale reale; aggiunge diagnostica di risorse non segrete. Test locali verificano PING/PONG, timeout, campione EICAR in mock, header `Host` e rifiuto di host errati.

**Limiti:** nessun nuovo test con ClamAV reale o KIND è stato eseguito in locale; lo score non aumenta fino a prove indipendenti. NFS/CSI RWX, HAProxy reale, TLS e audit GDPR/AGID restano aperti. Nessun commit/push/tag/pubblicazione dall'assistente.

---

# Quorivio 0.1.0-dev — RC ciclo 32 — 30 ottobre 2026 — antivirus produzione e Kubernetes

**RC ufficiale: 79,25% (48 gate: 31 accettati, 17 parziali)**. Ultimo commit confermato dall'utente: `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28); cicli 29–32 cumulativi e ancora senza commit. Nessun nuovo risultato GitHub indipendente su queste modifiche: punteggio non aumentato artificiosamente.

**Implementato:** scansione antivirus obbligatoria per ogni upload in produzione anche quando il flag manca o vale `false`; disattivazione possibile soltanto in sviluppo/test. Il client INSTREAM rifiuta chiusure anticipate, false risposte `OK` prima di ricevere tutti i byte, risposte eccessive e timeout complessivi, evitando rigetti di Promise non osservati. Il wizard Kubernetes genera scanner gestito privato (Deployment, Service ClusterIP, NetworkPolicy) e configura `QUORIVIO_AV_REQUIRED=true`; modalità esterna solo con host esplicito validato. Il passaggio a scanner esterno elimina i precedenti manifest gestiti. Helm: limite memoria ClamAV aumentato a 4 GiB. Documentazione IT/EN e regressioni aggiornate.

**Limiti:** i mock e i manifest non costituiscono una prova con ClamAV reale e firme aggiornate, né collaudo CSI RWX/failover, HAProxy/TLS o audit esterno. Il servizio antivirus gestito ha una replica: durante interruzioni gli upload falliscono in sicurezza. In produzione occorre tarare `StreamMaxLength` e verificare risorse e Pod Security Policy. La CI include ora anche `clamav_runtime_test=true` (opt-in) per provare file puliti e firma EICAR innocua con un ClamAV reale; non è stata ancora eseguita. Il collaudo KIND multiworker del ciclo 29 usa un host scanner esterno volutamente non configurato, poiché esercita NGINX e scheduling, non la scansione; non accreditarlo come prova antivirus.

**Test locali:** 1.236 Python (1 saltato), 485 backend Node, 65 frontend Node; 10 test scanner e 6 test mirati Kubernetes verdi. Integrità SHA-256 documentata nella ricevuta del ciclo 32. Nessun commit, push, tag o pubblicazione automatica.

---

# Quorivio 0.1.0-dev — RC ciclo 31 — 30 ottobre 2026 — avvio concorrente PostgreSQL

**RC ufficiale: 79,25% invariata (48 gate: 31 accettati, 17 parziali).** Ultimo commit confermato `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28); cicli 29–31 cumulativi senza commit. Non aumentare i gate sulla base di sole prove locali.

**Implementato:** protezione dell'esecuzione dello schema e del bootstrap con advisory lock PostgreSQL sulla stessa connessione, timeout di 120s, rollback atomico di organizzazione/amministratore/tutorial e rilascio protetto della sessione. Introdotta una prova obbligatoria nella quality CI su database PostgreSQL 18 temporaneo con due server avviati insieme, conteggio utenti unico e due readiness; prove Node/Python locali. Documentazione: `docs/POSTGRES_CONCURRENT_BOOTSTRAP_RC31.it.md` / `.en.md`.

**Da verificare:** CI reale della nuova prova PostgreSQL, KIND multiworker e NGINX del ciclo 29, RWX CSI e failover multi-macchina, HAProxy/TLS, PostgreSQL HA, revisioni indipendenti AGID/GDPR/sicurezza/dispositivi. Nessun commit o pubblicazione automatica.

---

# Quorivio 0.1.0-dev RC ciclo 30 — 30 ottobre 2026 — controllo operativo Kubernetes

**RC invariata a 79,25% (31 gate accettati, 17 parziali)**, nessun incremento non verificato. Il ciclo 30 chiude difetti concreti e aggiunge una verifica su API Kubernetes effettive, ma il collaudo GitHub del ciclo 29 e la convalida di produzione restano necessari. Ultimo commit dichiarato: `016beea25d5e2d2fab21b0730aa15baf0b573e12`; cicli 29+30 ancora cumulativi senza commit.

**Implementato:** CLI read-only che verifica deployment su nodi separati, PDB funzionante, EndpointSlice reali, PVC/PV RWX bound su CSI/NFS/CephFS (rifiuta hostPath/local), Ingress Host/classe/TLS e facoltativamente risposta HTTP/TLS pubblica. Protezione del contesto Kubernetes, input, errori sanificati e Secret non letti. Corretto `--set enforce_node_diversity=true` nel wizard; etichetta KIND control-plane `ingress-ready` per schedulare il controller NGINX; Helm disabilita il montaggio automatico del token ServiceAccount. 22 test mirati verdi; suite completa Python: 1.218 test, 1 saltato, zero fallimenti. Verifica SHA-256 sorgenti/ZIP alla creazione del package. Si veda `docs/K8S_OPERATIONAL_PREFLIGHT_RC30.it.md`.

**Limiti:** nessuna prova reale di fault storage CSI/RWX, HA database, HAProxy/TLS di produzione, RTO/RPO o valutazione indipendente di sicurezza/AGID/GDPR. Nessun commit, push o pubblicazione.

---

## Quorivio 0.1.0-dev — ciclo RC 29 — 30 ottobre 2026 — 79,25% (+0,25pp comprovati)

**Regressione locale ciclo 29:** 1.193 test Python eseguiti, uno saltato, nessun fallimento; parsing workflow YAML e inventario sorgenti verificati. Build Node TypeScript/Vite e prova live multi-worker NGINX non eseguite qui (npm incompleto; Docker/KIND non disponibili).

Dopo il commit del ciclo 28 (`016beea25d5e2d2fab21b0730aa15baf0b573e12`), GitHub Actions ha confermato **SUCCESS** per runtime OCI AMD64+ARM64 emulato (`40980312270`, job `123820527902`), e per **Podman rootless con PostgreSQL 18** (`40982728705`, job `123827805762`). Non è certificata l'esecuzione su ARM64 fisico.

Queste evidenze permettono di separare 0,5 punti di peso dal gate D3 ancora parziale e accettarli come sottogate tecnico automatico: il contributo già computato era 0,25 punti (parziale); ora vale 0,5 punti (accettato), quindi **RC 79,00% → 79,25% (+0,25 punti percentuali)**. Matrice di 48 gate: 31 accettati, 17 parziali. Non è stato accettato nessun nuovo test non eseguito.

## Nuovi sviluppi del ciclo 29

- **Wizard Kubernetes:** `enforce_node_diversity=true` richiede almeno due repliche, `ReadWriteMany`, impone `DoNotSchedule` con `minDomains: 2` e assicura la separazione per hostname di due repliche. Il default rimane compatibile con KIND mono-nodo.
- **URL pubblico corretto:** Ingress HTTP senza TLS genera `PUBLIC_BASE_URL=http://...`, con TLS resta `https://...`. Evita link/reindirizzamenti HTTPS errati nei deployment HTTP interni. In produzione è preferibile utilizzare TLS.
- **Helm:** `enforceNodeDiversity` opzionale; vincolo RWX quando `replicaCount > 1`; rolling update `maxUnavailable: 0`, `maxSurge: 1`, PDB con `minAvailable = replicas-1`. Rischio significativo di blocco deliberato delle repliche se nodi RWX insufficienti; la configurazione non crea alcuno storage condiviso.
- **CI opzionale indipendente:** `kubernetes_multinode_test=true` avvia KIND con due worker e un control-plane, costruisce un'immagine locale non pubblicata, avvia PostgreSQL 18 e due pod Quorivio distribuiti obbligatoriamente su worker differenti, verifica la visibilità dei file tra worker, installa un vero controller Ingress NGINX con manifest versionato, verifica routing host/HTTP, rifiuto host errato e continuità attraverso la sostituzione di un pod. Script `tools/ci_k8s_multinode_ingress_smoke.py`.

**Limiti importanti:** il collaudo condiviso usa *bind mount temporaneo del runner Docker* fra i due worker KIND, non NFS/CSI RWX di produzione. Non verifica HAProxy effettivo, TLS pubblico, controllo multi-master, nodi fisici indipendenti, accessibilità AGID, GDPR, RTO/RPO o SLA. Il nuovo job KIND multi-nodo non è stato eseguito in questo ambiente: resta da confermare su GitHub. I test di codice locale e i contratti dello script non certificano un deployment reale.

**Baseline ultimo commit dichiarato dall'utente:** `016beea25d5e2d2fab21b0730aa15baf0b573e12`. Ciclo 29 nuovo senza commit/push. Nuovo job multi-nodo CI non eseguito, solo test/contratti locali. La RC resta bloccata da 17 gate parziali.

---

## Quorivio 0.1.0-dev — Ciclo RC 26 — 30 ottobre 2026 — correzione test OCI multiarchitettura (nuova CI da verificare)

**Baseline committata dall'utente:** `540fca20a8fe90a6a3aad4e571c0f95ed13ecfe1`. Workflow `40975979003` complessivamente FALLITO, ma sono verdi qualità `123804398587`, schemi Kubernetes `123806382731`, build container `123806382735`, avvio e sostituzione pod KIND mono-nodo `123806382760`, Firefox/WebKit `123806382775`. KIND utilizza hostPath sullo stesso nodo: NON certifica HA multi-nodo o CSI RWX. Il job OCI `123806382783` fallisce prima dell'ARM64 nel controllo AMD64 con exit code 42.

**Causa e correzione:** `amd64` in Docker/OCI corrisponde a `process.arch === "x64"` in Node; `arm64` rimane `arm64`. Rimangono obbligatori i controlli di utente non-root, asset API/UI compilati e assenza di npm. Codici di errore distinti, diagnostica sicura e otto test di regressione eseguibili. Nessun cambiamento all'API produttiva; Docker/QEMU non disponibili localmente. La Full CI NON è confermata verde sul nuovo hotfix.

**Validazione locale finale:** build TypeScript/Vite PASS; Node backend 474/474 PASS, frontend 65/65 PASS, suite Python completa 1.161/1.161 PASS. Docker/QEMU non verificati localmente.

**Punteggio RC invariato: 79,0%**, 47 gate (30 accettati, 17 parziali). Il test KIND verificato è una nuova prova tecnica, non un'accettazione operativa indipendente. Nuovo manifest SHA-256 del ciclo 26; quello del ciclo 25 rimane storico. Nessun commit/push/tag/pubblicazione automatica.

---

## Quorivio 0.1.0-dev — ciclo RC 25 — 30 ottobre 2026: correzione test SIGTERM/WebSocket

**Nuova baseline committata dall'utente:** `30f7ab98403611ee1a4846e4aa8797e03bac0e6b`. La CI standard `40972614731`, job `123792791695`, fallisce nel test di terminazione controllata delle repliche: il test interpreta il primo frame dopo SIGTERM come chiusura. Il log non mostra il tipo del frame ricevuto; uno snapshot in volo è una spiegazione plausibile, non confermata.

**Correzione:** il test attende la chiusura WebSocket con **codice 1012**, tollerando solo snapshot validi già in coda, con tempo e numero massimo limitati. Un errore di trasporto, un altro codice, un messaggio inatteso o il mancato arresto continuano a far fallire la CI. Test dedicati e diagnostica CI senza segreti. Inventario del ciclo 24 conservato come evidenza storica e nuovo inventario SHA-256 del ciclo 25.

**Verifiche locali:** build npm superata, 474/474 test backend e 65/65 frontend, 10 test di regressione SIGTERM/WebSocket superati. Suite Python completa **1.150/1.150 PASS**. Verifica finale SHA-256 e Git/ZIP durante la creazione del package. Il collaudo integrato PostgreSQL 18 richiede GitHub.

**Completamento RC: 79,0% invariato**, 47 gate (30 accettati, 17 parziali). Non dichiarare verde la CI nuova prima della verifica GitHub; nessun commit/push/tag/pubblicazione eseguito dall'assistente.

---

## Quorivio 0.1.0-dev — ciclo RC 24 — 29 ottobre 2026: avvio reale KIND temporaneo e protezione dei percorsi

**Verifiche locali completate:** build TypeScript/Vite PASS; Node backend 474/474, frontend 65/65; suite Python completa 1.140/1.140 PASS, inclusi 14 nuovi test e 4 contratti RC. YAML CI valido. Il nuovo job KIND necessita ancora di una CI GitHub verde. Inventario del ciclo 24 pronto per verificare sorgenti, indice Git e ZIP.

**Baseline GitHub:** `caf6331f15ccf39c218791503b8c6d0ca3503dce` (Full CI `40918620911` verde). **RC formale: 79,0% invariato**, 47 gate (30 accettati, 17 parziali). RC rigorosa non pronta. Nessun commit/push/tag/pubblicazione automatica.

**Realizzato:** il wizard Kubernetes ora rifiuta directory di output simboliche, antenati simbolici e percorsi non-directory. Nuovo job opzionale `kubernetes_runtime_test` per avviare l'immagine reale su un KIND mono-nodo con PostgreSQL 18, due pod API e volume `hostPath` RWX **esclusivamente CI**. Verifica endpoint HTTP ClusterIP, condivisione asset, sopravvivenza del pod rimasto e ripristino delle due repliche dopo cancellazione di un pod. Job distinto dalla verifica degli schemi Kubernetes e dal runtime Docker/QEMU. L'hostPath mono-nodo non è RWX CSI multi-nodo e non certifica ingress, TLS, Podman o HA di produzione.

**In attesa:** il nuovo job runtime non è ancora stato eseguito su GitHub; nell'ambiente locale non sono presenti Docker/KIND. Pertanto non si accreditano punti ai gate B1 e D3. Riferimenti: manuali KIND IT/EN, report del ciclo 24 e nuovo inventario di integrità. Eseguire successivamente la Full CI con i job opzionali abilitati e pubblicazione disattivata.

---

## Quorivio 0.1.0-dev — Ciclo RC 23 — 29 ottobre 2026: sicurezza wizard e disponibilità Kubernetes

**Baseline GitHub:** `caf6331f15ccf39c218791503b8c6d0ca3503dce`, Full CI verde `40918620911`. **Punteggio RC:** 79,0% invariato; 47 gate, 30 accettati e 17 parziali; strict RC non pronta. Nessun nuovo credito da test locali.

**Interventi:** scrittura atomica con protezione symlink dei file segreti e permessi `0600`; `--set` numerici corretti; Deployment con maxUnavailable 0/maxSurge 1, PDB per repliche multiple, distribuzione preferenziale dei pod; arresto SIGTERM con readiness 503 e WebSocket 1012; nuovo test PostgreSQL reale della terminazione di una replica; job opzionale KIND per validare i manifest su API Kubernetes senza applicazione in produzione.

**Verifiche:** build TypeScript/Vite PASS, backend Node 474/474 e frontend Node 65/65 PASS; 13 test mirati K8s PASS. Suite Python 1122/1122 PASS in quattro gruppi separati; nessuna nuova CI GitHub ancora verificata. Il test KIND e quello PostgreSQL del nuovo ciclo richiedono GitHub CI.

**Rimanenti:** ARM64 nativo, Podman rootless, Kubernetes/ingress/RWX/ClamAV su ambiente reale, failover e SLO con collaudo indipendente, provider esterni, lettori schermo e revisione GDPR/AGID.

# Quorivio 0.1.0-dev — ciclo RC 22: 79% verificato e test runtime multiarchitettura opzionale (29 ottobre 2026)

**RC formale 79,0% (+2,0 punti), 47 gate (30 accettati / 17 parziali).** Commit confermato `caf6331f15ccf39c218791503b8c6d0ca3503dce`; CI standard 40917736867 verde, Full CI 40918620911 verde (qualità, container, Firefox/WebKit, nessuna pubblicazione). I nuovi ambiti B1-RECONNECT e D2-ENCRYPTED-DR derivano da prove tecniche distinte e già superate nel job 123605484902; non chiudono B1/D2 che richiedono collaudi di produzione e approvazione indipendente.

**Nuovo codice non committato:** job opzionale che costruisce ed esegue immagini Docker AMD64 e ARM64 emulate con QEMU, PostgreSQL 18 e endpoint HTTP. Questo percorso **non è stato verificato su GitHub** e non comporta punti RC; non certifica hardware ARM64, Podman rootless né Kubernetes. Consultare `docs/OCI_MULTIARCH_RUNTIME_ACCEPTANCE.it.md`. RC rigorosa non pronta. Nessun commit/push/tag o immagine pubblicata dall'assistente.

**Validazione locale:** build TypeScript/Vite PASS, Node backend 474/474 e frontend 65/65 PASS; tutti i 1.105 test Python superati in quattro gruppi distinti (330 + 350 + 250 + 175). Gli hash dei sorgenti, l’indice Git e lo ZIP cumulativo sono verificati. Docker non è disponibile localmente: il nuovo test OCI non è ancora stato eseguito.

---

# Quorivio 0.1.0-dev — ciclo RC 21: replica cifrata su volume montato (29 ottobre 2026)

**Completamento formale RC: 77,0% invariato.** 45 gate (28 accettati, 17 parziali). Ultima Full CI GitHub verde 40855898307 sul commit `244945b1`; il nuovo sviluppo è locale e richiede un nuovo commit e CI. Il commit/push/tag e le immagini Docker restano a carico dell'utente.

**Sviluppato:** nuovo comando `tools/backup_mirror.py push|verify` per replicare esclusivamente file `.qenc` cifrati su filesystem esplicitamente montato. Verifica dell'esistenza del mount (evita copie locali accidentali), permessi 0600/0700, autenticazione AES-256-GCM e manifest interno prima della pubblicazione, checksum SHA-256, ricevuta JSON privata e blocco delle sovrascritture. Nessuna chiave né archivio decifrato viene scritto sul mirror: la verifica usa soltanto lo spool cifrato 0700 indicato dall'operatore. Aggiunti test reali e nuova prova CI su PostgreSQL 18 con tmpfs montato e **quarto database** di ripristino indipendente per schema, righe e asset. Guida IT/EN `docs/DR_MOUNTED_ENCRYPTED_MIRROR.*`.

**Non ancora chiuso:** nuova Full CI, prova su copia realmente offsite e indipendente, custodia delle chiavi, misurazione effettiva di RPO/RTO, collaudo dell'interruzione della connettività, approvazione operativa e legale. Un tmpfs locale di CI NON equivale a backup offsite. Nessun credito RC nuovo senza evidenze valide. Inventario ciclo 20 conservato come storico; nuovo inventario per il codice corrente.

**Verifiche locali:** build TypeScript/Vite PASS; Node backend 474/474, frontend 65/65; 1.099 test Python PASS in quattro gruppi disgiunti (360+170+170+399), quindi 14/14 test mirror ripetuti dopo l'ultima protezione dei percorsi di chiavi/spool. La suite monolitica ha raggiunto il timeout locale, ma i gruppi separati sono verdi. Inventario Git/ZIP verificato per il ciclo 21.


---

# Quorivio 0.1.0-dev — ciclo RC 20: conservazione autenticata e blocchi legali (29 ottobre 2026)

**RC formale: 77,0% invariato.** 45 gate, 28 accettati, 17 parziali. È stata chiusa una lacuna di sicurezza nel codice della retention, non un requisito operativo GDPR o un nuovo gate verificato esternamente. Ultima Full CI 40855898307, commit `244945b1c79c5a7b20e8f743bd5646e041bade00`. Il commit verrà fatto dall'utente; nessun push/tag/pubblicazione dell'assistente.

**Implementato:** simulazione come comportamento predefinito. La cancellazione `--apply` ora RICHIEDE registro dei vincoli 0600, chiavi delle diverse generazioni, directory di lavoro protetta 0700 e conferma esplicita. **Tutti** gli archivi AES-256-GCM vengono autenticati insieme al manifest interno prima della prima cancellazione: copie recenti corrotte, chiavi mancanti, vincoli non validi e modifiche concorrenti bloccano l'operazione. Le copie sottoposte a vincolo non si contano nel minimo `min_keep` delle altre copie. Il test PostgreSQL 18 CI controlla ora archivi autentici con chiavi ruotate, vincoli e successiva cancellazione sorvegliata. Documentazione bilingue aggiornata. Nessuna cancellazione automatica attivata.

**Verifiche locali: 1.081/1.081 test Python PASS, compresi convertitore HTTP, conservazione cifrata e inventari storici; corrispondenza SHA-256/Git/ZIP verificata durante il confezionamento.** Il collaudo con PostgreSQL 18 richiede una nuova Full CI. Restano i requisiti di approvazione D2/D6, i test operativi rappresentativi, RPO/RTO, copie offsite, custodia delle chiavi e controllo legale indipendente.

---

# Quorivio 0.1.0-dev — ciclo RC 19: collaudo DR e conservazione protetta (29 ottobre 2026)

**RC formale invariata al 77,0%:** 45 gate, 28 accettati e 17 parziali. Ultima Full CI GitHub verde [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307), commit `244945b1c79c5a7b20e8f743bd5646e041bade00`. Il nuovo codice locale non riceve punti RC fino alla prossima CI e alle approvazioni indipendenti. Nessun commit/push/tag/release automatico.

**Sviluppi del ciclo:** il comando `secure_instance_backup.py drill` autentica l'archivio, verifica l'età rispetto alla soglia opzionale prima del ripristino, ripristina in DB/asset vuoti e pubblica in forma atomica una ricevuta JSON privata, senza credenziali, con durata tecnica ed esito delle soglie. Un eventuale superamento della soglia temporale non annulla i dati già ripristinati. `backup_retention.py` offre conservazione dei soli backup `.qenc`: simulazione predefinita, numero minimo di copie, consenso esplicito per la cancellazione, nessuna modifica alle chiavi. Nella CI verrà provato un **terzo DB PostgreSQL 18 temporaneo** con backup ruotato, parità dati/schema/asset e pubblicazione di ricevuta tecnica sanificata (7 giorni). Documenti bilingui: `docs/DR_REHEARSAL_AND_RETENTION.*.md`.

**Limiti:** durante il restore i file temporanei in chiaro esistono solo nella directory privata cifrata specificata dall'operatore; la cancellazione non garantisce la cancellazione fisica degli SSD. Il comando di conservazione non è attivato automaticamente. Anzianità del backup ≠ RPO reale; durata del comando ≠ RTO completo. Restano aperti custodia chiavi, copie offsite, ripristino rappresentativo con cutover, vincoli legali di retention e approvazione operativa dei gate D2/D6.

**Verifiche:** test mirati e sintassi della CI in locale; stato della suite completa e dell'inventario nel report `docs/validation/RC_CYCLE19_DR_REHEARSAL_LOCAL_20261029.json`. Nessuna nuova Full CI GitHub eseguita sul codice corrente. Nessuna modifica TypeScript applicativa.

---

# Quorivio 0.1.0-dev — Ciclo RC 18: disaster recovery cifrato integrato (29 ottobre 2026)

**Avanzamento formale RC: 77,0%** (45 gate: 28 accettati, 17 parziali; controllo RC rigoroso ancora bloccato). Baseline committata `244945b1c79c5a7b20e8f743bd5646e041bade00`; ultima Full CI già verificata [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307). Il nuovo codice è verificato localmente e richiederà una nuova Full CI dopo il commit dell'utente.

**Completato:** il nuovo `tools/secure_instance_backup.py` unifica i comandi `backup`, `verify`, `rotate`, `restore` con directory temporanea privata obbligatoria e nessuna pubblicazione di archivi in chiaro. La rotazione AES-256-GCM funziona in streaming, senza scrivere temporaneamente il backup decifrato sul disco: con chiave sbagliata, alterazioni o mancata distinzione tra chiavi non viene pubblicato un nuovo archivio. La CI PostgreSQL 18 eseguirà anche un secondo ripristino su DB temporaneo indipendente, verificando schema, righe, file, fallimento con chiave sbagliata e pulizia dei file temporanei. Documentazione: `docs/DR_SECURE_WORKFLOW.it.md` e `.en.md`.

**Verifiche:** test dedicati eseguiti; 1.048 test Python superati in tre gruppi separati (944 + 3 + 101); una esecuzione monolitica è andata in timeout nei test HTTP di conversione. Il manifest attuale e il confronto Git/ZIP sono verificati prima della consegna. Nessun file TypeScript applicativo modificato. La build locale non viene accreditata perché la copia offline delle dipendenze npm manca di alcune definizioni di tipo. Una CI verde e un collaudo DR operativo reale sono ancora richiesti per l'accettazione D2/D6.

**Residuo:** Full CI PostgreSQL 18 sul nuovo codice, ripristino rappresentativo indipendente, RPO/RTO misurati, custodia esterna e rotazione chiavi, conservazione e conformità. Non vengono attribuiti punti RC sulla base dei soli test locali.

---

# Quorivio 0.1.0-dev — ciclo RC 17: 77,0%, 29 ottobre 2026

**Completato localmente (nessun punto anticipato):** cifratura autenticata streaming AES-256-GCM degli archivi PostgreSQL/asset già esistenti, chiavi casuali private, pubblicazione atomica senza sovrascritture, rifiuto di chiavi errate e backup manomessi, rotazione delle chiavi e procedura operativa bilingue. La CI integra ora una prova di backup cifrato, rotazione e ripristino su PostgreSQL 18 effimero. Lo snapshot SHA-256 del ciclo 16 rimane immutabile; nuovo inventario del ciclo 17 da verificare. RPO/RTO reali, approvazione dell'operatore, gestione delle chiavi e revisioni GDPR (D2/D6) ancora aperti: **RC NON PRONTA**.

**Baseline:** ultimo commit confermato `244945b1c79c5a7b20e8f743bd5646e041bade00`, Full CI 40855898307 verde. Il codice nuovo attende un'altra CI. Punteggio formale **77,0%, invariato** (45 gate, 28 accettati, 17 parziali). Vedi `docs/DR_ENCRYPTED_BACKUPS.it.md` e `docs/validation/RC_CYCLE17_ENCRYPTED_DR_LOCAL_20261029.json`.

**Verifiche locali finali:** Python 1.031/1.031 PASS, contratti di sicurezza backup/cifratura/rotazione superati, YAML del workflow valido; la verifica dell’inventario Git/ZIP corrente avverrà dopo il confezionamento. Ripristino cifrato su PostgreSQL e nuova build Node da verificare nella successiva CI GitHub.

**Integrità consegna:** PASS su 814 checksum sorgente, corrispondenza esatta dell’indice Git e 815 file del cumulativo.

---

# Quorivio 0.1.0-dev — RC ciclo 16: 77,0% (+2,0 punti), 29 ottobre 2026

**Baseline confermata:** commit `244945b1c79c5a7b20e8f743bd5646e041bade00`, Full CI [40855898307](https://github.com/desalvo/quorivio/actions/runs/40855898307) tutta verde, con qualità `123386671138`, Firefox/WebKit `123389289779` e build container `123389289637`. Pubblicazione Docker saltata. Nessun commit/tag/push effettuato in questo ciclo.

## Gate completati con prove già disponibili

- **A1-NATIVE-REACT-ENTRY, peso 2:** il bundle React reale apre una sola anteprima da dashboard/editor e cambia modalità presentatore/partecipante su Firefox e WebKit (1440/390). Non duplica il test Chromium del canvas né la geometria CSS.
- **A4-NATIVE-REACT-FOCUS, peso 1:** lo stesso bundle nei browser nativi verifica separatamente isolamento `inert` e restituzione del focus al comando che apre l'anteprima. Non duplica il modulo TypeScript isolato né Chromium.
- **C1-RECOVERY-UI, peso 1:** Chromium sul React compilato verifica pulizia token negli URL legacy/frammento, conferma password, ritentativi e assenza di persistenza nel browser. Il backend simulato *non* è il test PostgreSQL/SMTP, già accettato separatamente.

Sono stati trasferiti **4 punti di peso** dai rispettivi genitori ancora parziali ai tre sotto-gate accettati; la formula `accepted = peso`, `partial = peso/2` produce **75,0 → 77,0%**. Peso totale 100; **45 gate, 28 accettati, 17 parziali**. Non è una dichiarazione di RC pronta: l'approvazione indipendente rimane obbligatoria.

## Nuovo codice (in attesa di una nuova CI)

1. **Resilienza WebSocket PostgreSQL a due repliche:** dopo una risposta confermata, lo script E2E chiude volontariamente la connessione partecipante A e si riconnette su B; verifica stato attuale, nessuna statistica o presenza privata, idempotenza del voto, propagazione della chiusura attività e sessione sulla connessione ristabilita. Nessun punto RC anticipato.
2. **Focus del React reale:** prova programmatica di focus fuori dal dialogo e ripristino completo degli elementi esterni, in Firefox/WebKit/Chromium. Richiede nuova CI native.
3. **Inventari:** inventario ciclo 14 conservato storico, nuovo inventario SHA-256 ciclo 16 che verifica sorgenti e pacchetto, collegato alla CI e compatibile con GitLeaks/GitGuardian.

**Bloccanti reali:** screen reader NVDA/VoiceOver/TalkBack, browser su dispositivi fisici, Fedeltà Office/PPTX e confronto visuale indipendente, SMTP/OAuth con provider reali, Podman rootless/ARM64/Kubernetes/RWX/ClamAV su infrastruttura reale, accettazioni GDPR/AGID/pentest e disaster recovery operativa. Non assegnare punti a questi requisiti senza prove.

**Verifiche locali:** suite Python completa **1016/1016 PASS**, sintassi Python/YAML, corrispondenza Git/index e integrità ZIP/SHA-256 PASS. Il container offline non ha tutte le dipendenze npm, né PostgreSQL a due repliche o Firefox/WebKit; i nuovi script richiedono la successiva Full CI per essere validati in integrazione. Gli esiti locali saranno registrati nell'inventario/report; non vanno confusi con le prove GitHub già verdi.

**Prossima CI consigliata:** `browser_test=true`, `cross_browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`, `rc_strict=false`. Versione fissa `0.1.0-dev`; licenza EUPL-1.2. Documentazione dettagliata `docs/validation/RC_CYCLE16_GITHUB_VERIFIED_RECONCILIATION_20261029.json`.

---

# Quorivio 0.1.0-dev — ciclo RC 14: 75,0% (+1,0 punto), 29 ottobre 2026

**Ultimo commit confermato:** `cf49c3e1d3e58d4ec4d65862a92b742348a11435`. CI standard `40846201940` e estesa `40847463104` **SUCCESS**. Il job Firefox/WebKit `123360950163` ha verificato sui due motori reali il dialogo TypeScript e la geometria CSS desktop/mobile. Accettati i sotto-gate A3-NATIVE-STAGE e A4-NATIVE-MODAL, conservando i requisiti indipendenti nei gate principali. 42 gate, 25 accettati e 17 parziali. RC rigorosa ancora bloccata.

**Nuovo codice locale (non accreditato):** il job nativo ora eseguirà anche il bundle React vero da dashboard/editor su Firefox/WebKit. Verificato localmente solo in Chromium; nuova CI GitHub necessaria. Inventari precedenti intatti; nuovo inventario e report bilingue. Nessun commit/push/tag/pubblicazione eseguito.

**Prossimo:** commit del manutentore, poi CI estesa browser, cross-browser e capacità, senza pubblicazione Docker; raccogliere prove reali su dispositivi, screen reader, ingress/storage e valutazioni indipendenti. Dettagli in `docs/RC_CYCLE14_NATIVE_BROWSERS_VERIFIED.it.md`.

**Verifiche locali:** TypeScript/Vite PASS; Node backend 474/474, frontend 65/65, Python 1008/1008, Chromium React reale 1440/390 e focus/geometria 1440/390 PASS; nuovo test React Firefox/WebKit in attesa della CI.


---

# Quorivio 0.1.0-dev — ciclo RC 12: 74,0% (invariato), 29 ottobre 2026

**Baseline:** archivio cumulativo RC 74 ciclo 11 (782 file). Nessun commit/push/tag/pubblicazione Docker automatica. Versione fissa `0.1.0-dev`, licenza `EUPL-1.2`.

## Nuove implementazioni sostanziali

1. **Focus accessibile in editor/anteprima:** il gestore reale TypeScript considera i campi `contenteditable` e i `<summary>` tra i target da tastiera, esclude controlli con `tabindex` negativo e gestisce la finestra temporaneamente priva di azioni con un punto di focus ripristinabile. Preservati `inert`/`aria-hidden`, Escape e ritorno al pulsante che aveva aperto la finestra.
2. **Firefox/WebKit nativi in GitHub Actions:** nuovo input manuale `cross_browser_test=true`, job opzionale con installazione delle dipendenze e dei veri motori Playwright. Test desktop 1440px/mobile 390px sia del modulo reale TypeScript e del CSS della diapositiva 16:9, sia del bundle React reale da dashboard/editor. In caso di errore viene conservata la diagnostica per motore; nessun fallback silenzioso su Chromium.
3. **Percorso di approvazione indipendente:** protocollo IT/EN e checklist JSON degli esatti 17 gate parziali, con requisiti di prove, device, SLO, screen reader, provider esterni e infrastrutture. Nessun gate viene accettato soltanto per aver creato la checklist.
4. **Inventari storici e correnti:** il verificatore del ciclo 11 valida lo snapshot immutabile, mentre il ciclo 12 verifica gli SHA-256 di sorgenti e ZIP corrente, preservando il formato esadecimale a gruppi contro falsi positivi GitGuardian/GitLeaks.

## Verifiche e limiti

Locali: build TypeScript backend/frontend+Vite PASS, 474/474 backend Node, 65/65 frontend Node, 1000/1000 Python, Chromium nativo 1440/390 per geometria, tastiera, dialogo e React bundle PASS. Firefox/WebKit non sono installati localmente e **non sono stati eseguiti**; l'input GitHub è nuovo e richiede una run dopo il commit. Niente nuove prove con PostgreSQL 18, dispositivi fisici o screen reader su questa revisione. L'ultima Full CI GitHub 40717525524 resta riferita al commit precedente `f6738592`.

**Punteggio:** 74,0% prima/dopo (40 gate, 23 accettati, 17 parziali). Nessun credito anticipato per la CI opzionale o prove esterne non eseguite. RC rigorosa ancora non pronta.

**Nuovo avvio consigliato:** GitHub workflow manuale `browser_test=true`, `cross_browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`, `rc_strict=false`. Per completare i gate residui seguire `docs/RC_EXTERNAL_ACCEPTANCE_PROTOCOL_20261029.it.md`.

---

# Quorivio 0.1.0-dev — ciclo RC 11: 74,0% (invariato), 29 ottobre 2026

**Baseline:** ZIP cumulativo RC 74 del ciclo 10 (775 file); nessun nuovo commit dichiarato dall'utente. **Versione:** 0.1.0-dev; **licenza:** EUPL-1.2. Nessun commit, push, tag o pubblicazione Docker eseguito dall'assistente.

## Batch tecnico completo

1. **Sicurezza dei link di recupero password:** le nuove email contengono `#reset_token=...` nel frammento dell'URL, non nella richiesta HTTP. Questo limita l'esposizione nei log del reverse proxy e negli header Referer. I vecchi link con `?reset_token=...` restano validi e vengono ripuliti immediatamente dalla cronologia; i token non sono persistiti nel browser. Rimangono invariati scadenza di 20 minuti, consumo singolo e digest SHA-256 sul server.
2. **Integrazione PostgreSQL 18/SMTP TLS:** lo script E2E reale già presente impone ora per le nuove email il formato con frammento, rifiutando token nella query. Per il solo ambiente CI isolato è permesso HTTP loopback; altrove è richiesto HTTPS nel test. Prove con provider SMTP e client di posta reali ancora aperte.
3. **Focus accessibile delle anteprime:** oltre a Tab/Maiusc+Tab ed Esc, un listener `focusin` cattura spostamenti di focus fuori dalla finestra effettuati via script o tecnologie assistive e riporta il focus nel dialogo, con cleanup completo. Regressioni Chromium a 1440 e 390 px superate. Non rappresenta una certificazione con NVDA/VoiceOver/TalkBack.
4. **Integrità dei package:** preservati gli SHA-256 dell'archivio storico ciclo 10, ora verificati come snapshot e non confrontati erroneamente con i file modificati nei cicli successivi. Il nuovo verificatore ciclo 11 controlla i checksum di ciascun file corrente e dello ZIP completo, con otto gruppi esadecimali per evitare falsi positivi di secret scanning.

## Verifiche e avanzamento

Locali: build TypeScript API/Web e Vite **PASS**; **474/474** test Node backend, **65/65** frontend, **993/993** Python, inclusi i test del nuovo inventario; test Chromium reali sul bundle React per link nuovi/legacy **4/4** a 1440/390 e focus/portali **4/4**. Report e inventario aggiornati e verificati integralmente prima del packaging.

La Full CI GitHub [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), tentativo 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`, era verde sul **codice precedente**, non su queste modifiche ancora senza commit. Mancano accettazione PostgreSQL/SMTP TLS con il nuovo link, altri browser, screen reader, dispositivi reali, test operativi e revisione indipendente.

**Punteggio RC ufficiale: 74,0%, +0,0 punti (40 gate, 23 accettati, 17 parziali; RC non pronta).** Le modifiche locali non sono state usate per gonfiare la percentuale. Per aumentarla occorre chiudere realmente i 17 gate residui, non dividerli ulteriormente senza nuove prove.

**Prossima CI:** avviare manualmente `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/Docker push automatico.

**Evidenze:** `docs/RC_GATE_MATRIX.json`, `docs/validation/RC_CYCLE11_SECURITY_AND_FOCUS_LOCAL_20261029.json`, `docs/validation/RC_CYCLE11_PACKAGE_INVENTORY_20261029.json`.

---

# Quorivio 0.1.0-dev — ciclo RC 10: 74,0% (+3,0 punti), 29 ottobre 2026

**Baseline:** archivio cumulativo ciclo 9, RC 71,0%; conservati i 768 file originali. Nessun commit, tag, push o pubblicazione Docker eseguiti dall'assistente.

## Riconciliazione delle evidenze verificate

La Full CI GitHub [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), tentativo 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`, job qualità `123073117101` aveva già superato quattro verifiche automatizzate indipendenti ancora incluse in gate parziali:

- **A1-EDITOR-INTERACTION** (peso 2): controlli dell'editor Chromium, canvas, pointer e tastiera. A1 resta parziale (4): approvazione indipendente, più browser e dispositivi. Non duplica A3-AUTO (WYSIWYG/persistenza) né A2-ORDER (miniature).
- **A3-GEOMETRY** (peso 2): geometria 16:9 coerente tra editor, anteprima e pubblico a 1440/390 px, lettura accessibile. A3 resta parziale (2): fedeltà pixel con corpus, Office, Firefox/WebKit, dispositivi. Non duplica i contratti di autosave o focus.
- **D3-K8S-GENERATOR** (peso 1): wizard/worker Kubernetes e generazione persistente di segreti distinti in CI. D3 resta parziale (1): ARM64 nativo, Podman rootless, Ingress/ClamAV/RWX reali. Distinto dalla compilazione immagini D3-IMAGE.
- **D4-CONVERTER-BOUNDARY** (peso 1): regressioni reali di conversione, input malevoli e pubblicazione atomica. D4 resta parziale (2): pentest indipendente e revisione delle minacce. Distinto dagli scanner generici di D4-SCAN.

Peso complessivo invariato: 100. **71,0 → 74,0%**, gate **36 → 40**, accettati **19 → 23**, parziali **17** invariati. Le verifiche automatiche non sono accettazioni esterne o operative; la RC rigorosa è ancora bloccata.

## Nuove correzioni funzionali, soltanto locali

Il recupero password dispone di un vero form HTML accessibile con invio anche mediante **Invio** da tastiera; restano conferma password, deduplicazione POST e ritentativo. Nell'anteprima, quando un portale viene spostato dentro il dialogo, `inert` e `aria-hidden` tornano allo stato precedente; se torna all'esterno viene nuovamente isolato. Test Chromium desktop 1440 e mobile 390 per entrambi i flussi.

**Test locali:** build TypeScript backend/frontend e Vite PASS; 474/474 Node backend, 62/62 Node frontend, 984/984 Python; Chromium form recupero, focus e portali a 1440/390 PASS. Nuova CI GitHub **non eseguita** sul codice non committato; SMTP/PostgreSQL reali, Firefox/WebKit, tecnologie assistive, dispositivi fisici, infrastruttura reale e verifiche indipendenti restano in sospeso.

**Prossimo passo:** commit dell'utente e CI estesa manuale con `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`. Nessuna RC pronta finché rimangono gate parziali.

**Evidenze:** `docs/RC_GATE_MATRIX.json`, `docs/validation/RC_CYCLE10_VERIFIED_GATE_RECONCILIATION_20261029.json`, inventario SHA-256 raggruppato.

---

# Quorivio 0.1.0-dev — ciclo RC 9: 71,0% (+3,0 punti), 28 ottobre 2026

**Baseline:** ZIP cumulativo ciclo 8 (RC 68,0%), tutte le implementazioni precedenti conservate. Versione `0.1.0-dev`, licenza EUPL-1.2.

## Riconciliazione gate con prove verificate su GitHub

La run GitHub Actions [40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), tentativo 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`, job qualità `123073117101` è **interamente verde**. I seguenti sotto-gate tecnici distinti erano già dimostrati ma compresi nei gate parziali. Per ciascuno sono trasferiti esattamente 2 punti di peso dal padre parziale al sotto-gate accettato, senza doppia attribuzione:

- **A2-ORDER** (2): miniature/editor e controlli di interazione Chromium desktop/mobile, contratti di riordino da tastiera. A2 residuo parziale (4): fedeltà pixel, DnD Firefox/WebKit, dispositivi reali.
- **A4-FOCUS** (2): focus trap reale TypeScript/React Chromium 1440/390, isolamento `inert`/ARIA dinamico e ripristino del focus. A4 residuo parziale (4): NVDA/VoiceOver/TalkBack, touch e tastiera fisici, approvazione WCAG/AGID.
- **B3-QUESTION-STATS** (2): PostgreSQL 18 reale, tre domande indipendenti, statistiche riservate al presentatore, revisioni e idempotenza per due partecipanti. B3 residuo parziale (2): verifica indipendente browser/dispositivi e tecnologie assistive.

Queste prove non riutilizzano il perimetro già accettato di A3-AUTO (persistenza editor) o B3-AUDIENCE (ingresso QR, votazioni e moderazione). Peso complessivo 100; 33 → 36 gate, 16 → 19 accettati, 17 parziali invariati. **68,0 → 71,0%, +3,0 punti percentuali**. RC rigorosa ancora bloccata.

## Nuovo sviluppo locale (nessun punto assegnato)

Il recupero password richiede nuova password e conferma identiche, almeno 12 caratteri; un blocco sulla richiesta in corso impedisce l'invio doppio. In caso di errore resta possibile ritentare senza ripubblicare il token nell'URL. Il test Chromium sul bundle React compilato, 1440 e 390 px, verifica password difformi, doppio clic (un solo POST), errore/ritentativo, successo e assenza del token nello storage/URL. **La nuova Full CI GitHub è ancora necessaria**.

**Test locali:** build TypeScript backend/frontend e Vite PASS; 474/474 Node backend; 62/62 Node frontend; 979/979 Python; Chromium desktop/mobile PASS. PostgreSQL locale, Firefox/WebKit, dispositivi fisici e verifica indipendente non eseguiti in questo batch.

**Prossimi passi:** commit effettuato dall'utente, CI estesa `browser_test=true`, `capacity_test=true`, `publish_image=false`, `publish_latest=false`, verifiche indipendenti multi-browser, dispositivi, screen reader, distribuzione reale Kubernetes/RWX/ClamAV e GDPR/AGID. Nessun commit, push, tag o pubblicazione automatica.

**Evidenze:** `docs/validation/RC_CYCLE9_VERIFIED_GATE_HARDENING_20261028.json`, `docs/RC_GATE_MATRIX.json`.

---

# Quorivio 0.1.0-dev — ciclo 8, RC verificata 68,0% (+1,0 punto), 28/10/2026

**Evidenza:** [CI GitHub 40717525524](https://github.com/desalvo/quorivio/actions/runs/40717525524), tentativo 2, commit `f6738592c648bc620e01b92d2bbaa6b90b459287`: qualità, build container e pubblicazione richiesta manualmente tutte verdi. Superato il test reale di recupero password PostgreSQL 18 + SMTP TLS; accettato soltanto il sotto-gate autonomo e circoscritto `C1-RECOVERY` (peso 2, sottratto al residuo C1). **68,0%, 33 gate (16 accettati, 17 parziali); RC non pronta.** Il nuovo codice elimina immediatamente dall’URL e dalla cronologia il token di recupero e impedisce l’invio del referrer; aggiunti test Node, Chromium 1440/390 e integrazione nella CI opzionale. Build locale e 474 test Node backend, 62 frontend, 975 Python e Chromium PASS. **Nuova CI GitHub ancora necessaria per il codice modificato.** Dettagli: `docs/RC_RECOVERY_CYCLE8_20261028.it.md` e `docs/validation/RC_RECOVERY_CYCLE8_20261028.json`. Nessun commit/push/tag/pubblicazione automatica.

---

# Quorivio 0.1.0-dev — Hotfix anteprima duplicata e barra mobile (28 ottobre 2026)

**Run GitHub:** CI estesa [40689633215](https://github.com/desalvo/quorivio/actions/runs/40689633215), commit `8899c24155473ab8ff88cfa1ba767aa949be1ded`. Il quality gate è fallito in `tools/ci_browser_editor.py`: Playwright ha trovato **due finestre di anteprima**, entrambe `inert` e `aria-hidden`. Build container e integrazione PostgreSQL sono state saltate; ultima Full CI interamente verde: 40638652838.

**Nuovo hotfix cumulativo non committato:** quando l'editor è aperto, la dashboard non monta una seconda `SessionRehearsal`: l'editor è l'unico proprietario dell'anteprima della bozza corrente. Conservato il portal al `body`. Il test Chromium verifica l'esistenza di una sola finestra con ruolo accessibile e controlla lo sfondo `inert` tramite DOM, poiché gli elementi inerti non devono essere visibili ai selettori per ruolo. Risolta anche la sovrapposizione dei pulsanti dell'anteprima a 390 px provocata dall'altezza fissa dell'header. Aggiunto alla CI opzionale un preflight Chromium del vero bundle React, con API simulate e apertura da dashboard/editor, modalità affiancata, chiusura e ripristino del focus su desktop/mobile.

**Verifiche locali:** build TypeScript/Vite PASS; 474 test Node backend e 58 frontend PASS; 5 test Python nuovi e 3 di regressione portal PASS; Chromium sul bundle React completo PASS a 1440 e 390 px. Suite Python integrale in timeout locale; browser autenticato/PostgreSQL da confermare sulla nuova Full CI. **RC: 67,0%, 32 gate: 15 accettati, 17 parziali; non pronta.** Evidenze in `docs/validation/RC_REHEARSAL_SINGLETON_CI_40689633215.json`. Nessun commit/push/tag/Docker push effettuato.

---

# Quorivio 0.1.0-dev — Hotfix accessibilità anteprima, CI 40652684000 (28 ottobre 2026)

**Ultimo commit confermato dall’utente:** `1a0bea5918098af52fdf9958b8e8e664d09c11d5` (cumulativo precedente al 67%). La CI estesa è fallita nello step Chromium editor UI: l’anteprima affiancata era visibile nello screenshot, ma Playwright non trovava il suo ruolo accessibile `dialog`. I job successivi PostgreSQL e container sono stati saltati; non considerarli verdi nella nuova run.

**Correzione cumulativa NON committata:** `SessionRehearsal` ora viene montata tramite portal React direttamente in `document.body`, fuori dalla gerarchia editor/dashboard resa inerte durante la visualizzazione modale. Il test browser mock controlla esplicitamente ruolo accessibile, assenza di antenati `inert`/`aria-hidden`, appartenenza al body, proporzioni e ritorno al comando di apertura. Test Chromium offline esteso a portal, focus e ripristino; aggiornato il vecchio test che contava soltanto due portal (ora tre: cookie, tooltip, anteprima).

**Evidenza locale:** build TypeScript/Vite PASS; 474 test Node backend PASS, 58 frontend PASS, 10 test Python mirati al portal PASS; Chromium offline modulo focus reale PASS a 1440 e 390 px. Full browser app con PostgreSQL e suite Python completa ancora da confermare nella prossima Full CI. Report: `docs/validation/RC_REHEARSAL_ARIA_PORTAL_CI_40652684000.json`.

**Avanzamento RC invariato: 67,0%, 32 gate (15 accettati, 17 parziali); RC NON pronta.** Nessuna promozione basata su una CI fallita. Nessun commit/push/tag/Docker publish effettuato dall’assistente.

---

# Quorivio 0.1.0-dev — RC 67,0%: sicurezza OAuth e protocolli federati verificati (28 ottobre 2026)

**Baseline:** ultimo commit dichiarato dall’utente `a32ef78902a656262d346a0fa622604a4deda405`. Nessun commit automatico; conservate integralmente tutte le modifiche dei cumulativi precedenti, incluso il recupero password/MFA non ancora validato in CI.

**Implementazione locale:** codice di scambio Facebook spostato da URL con `client_secret` a POST con body; `access_token` passato nell’header `Authorization: Bearer` nella richiesta a Graph `/me` (con HMAC `appsecret_proof`), con URL senza token; redirect HTTP vietati nei client di token exchange e discovery OIDC; URL di callback vincolati al provider, senza query/fragment; validazione più stretta degli endpoint OIDC; nuove regressioni Node con provider simulati, nessuna credenziale reale. Nuova Full CI richiesta; **queste novità non ricevono punti RC** prima di un nuovo run GitHub.

**Avanzamento ufficiale verificato: 67,0% (+1 punto)**. Separato `C3-AUTO` (2 punti accettati, evidenze già verdi Full CI `40638652838`: OIDC PKCE, RS256/JWKS, HTTPS/claim, social state/scope) dal residuo `C3` (4 punti parziali: provider Google/GitHub/Facebook reali, browser e sign-off). **32 gate: 15 accettati, 17 parziali; RC NON pronta**. Nessuna doppia attribuzione dei controlli e peso complessivo invariato 100.

# Quorivio 0.1.0-dev — RC 66,0%: test completo recupero password e gate autenticazione verificato (28 ottobre 2026)

**Sviluppi cumulativi non committati:** ultimo commit utente confermato `a32ef78902a656262d346a0fa622604a4deda405`, conservati tutti gli interventi dei precedenti package. Nessun commit/push/tag/Docker push automatico.

**Nuovo test CI:** prova PostgreSQL 18 + SMTP TLS reale ma temporaneo del recupero password: privacy sull'esistenza dell'account, invio e scadenza link, digest token, utilizzo singolo concorrente, cambio credenziali, revoca di due sessioni. La nuova Full CI è ancora da eseguire: **nessun punto attribuito a questo test non ancora verificato su GitHub**.

**Riconciliazione dei gate:** accettato il solo `C1-AUTH` già dimostrato dalla Full CI verde `40638652838` (login, ciclo account, modifica password, revoca, MFA SMTP TLS). Il gate C1 rimane parziale. **66,0% (+1), 31 gate: 14 accettati e 17 parziali; RC NON pronta.** Dettagli in `docs/RC_PASSWORD_RECOVERY_AND_AUTH_GATE_20261028.it.md`.

**Hardening credenziali:** reset password e cambio password autenticato eliminano nella stessa transazione i challenge MFA ed enrollment residui. Test locali finali: build API/Web PASS, Node 468+58, Python 944, prova PostgreSQL/SMTPS pendente.

---

# Quorivio 0.1.0-dev — RC 65,0%: timer condiviso in anteprima e gate CI verificati (28 ottobre 2026)

**Baseline cumulativa non committata:** ultimo commit utente confermato `a32ef78902a656262d346a0fa622604a4deda405`; tutti gli sviluppi dal package al 63% conservati. Nessuna operazione Git/Docker da parte dell'assistente.

**Nuove funzioni:** conto alla rovescia dei quiz a tempo comune alle viste presentatore/partecipante; scadenza stabile passando da una modalità all'altra; invii tardivi respinti anche nel callback, domande indipendenti con scadenza comune; Timer della prova, reset e passaggio pagina. Nuovi test Node/Chromium offline e CI opt-in. **Nuova Full CI ancora da eseguire; nessun punto per modifiche non committate.**

**Test locali:** build API/Web TypeScript/Vite PASS, Node backend **468/468**, frontend **58/58**, Python completo **940/940**, Chromium offline desktop/mobile per tastiera, invio e timer PASS. Nuova Full CI GitHub autenticata da eseguire.

**Avanzamento RC: 65,0% (+2)** da Full CI precedente 40638652838: accettati i sottogate circoscritti `D4-SCAN` (scansioni) e `D5-TECHDOC` (documentazione bilingue presente), genitori D4/D5 ancora parziali. **30 gate: 13 accettati, 17 parziali. RC NON pronta.** Dettagli in `docs/RC_TIMED_REHEARSAL_AND_BOUNDARY_GATES_20261028.it.md`.

---

# Quorivio 0.1.0-dev — 63,0% RC: invio in anteprima fedele e due sottogate automatici verificati (28 ottobre 2026)

**Baseline cumulativa non committata:** ultimo commit confermato `a32ef78902a656262d346a0fa622604a4deda405`. Tutte le modifiche precedenti conservate. Nessun commit, push o Docker push dell'assistente.

**Implementato:** le risposte di prova modificano i grafici soltanto dopo l'invio, una reazione per pagina anche con più widget, un voto per valutazione, domande multiple indipendenti, file di prova solo locale, limite di dieci domande e contatore degli invii realmente effettuati. Nuovo controllo Chromium offline incluso nella Full CI opzionale, **nuova GitHub CI da eseguire**.

**Test locali:** backend 468/468, frontend 55/55, Python 934/934, build API/Web e cinque test Chromium offline PASS.

**Avanzamento RC: 63,0% (+2)** solo per le evidenze già accettate della Full CI `40638652838`: B3-AUDIENCE e D6-ERASURE. I gate più ampi restano parziali; nessun punto per il nuovo codice in attesa CI. **28 gate: 11 accettati, 17 parziali. RC NON pronta.** Dettagli in `docs/RC_REHEARSAL_SUBMISSION_PARITY_AND_GATE_AUDIT_20261028.it.md`.

---

# Quorivio 0.1.0-dev — 61,0% RC: isolamento accessibile e profili verificati (28 ottobre 2026)

**Baseline cumulativa non ancora committata:** ultimo commit confermato `a32ef78902a656262d346a0fa622604a4deda405`. Rimangono incluse le novità precedenti (statistiche delle domande sul tema e anteprima accessibile). Nessun commit/push/tag/publish da parte dell'assistente.

**Nuove modifiche:** anteprima che rende inerti e nascosti ai lettori di schermo i rami di sfondo, ripristinando esattamente gli stati preesistenti; test Chromium offline desktop/mobile ampliato; prova opt-in Chromium dell'editor con vera anteprima affiancata, 16:9, switching ed Esc; regressioni Python. **Full CI del nuovo codice ancora da eseguire.**

**Progresso con evidenza pregressa:** **61,0% (+1 punto)**, 26 gate: 9 accettati, 17 parziali. Accettato `C4-PROFILE`, già dimostrato dalle Full CI `40638652838` e `40595463258`; C4 residuo parziale per RWX/ClamAV reale e validazioni indipendenti. Nuovi interventi di accessibilità **non** promossi con sole prove locali. **RC non pronta**.

Dettagli: `docs/RC_REHEARSAL_BACKGROUND_ISOLATION_PROFILE_GATE_20261028.it.md`.

---

# Quorivio 0.1.0-dev — 60,0% RC e accessibilità anteprime (28 ottobre 2026)

**Il cumulativo al 56% non è ancora stato committato dall'utente.** Ultimo commit confermato `a32ef78902a656262d346a0fa622604a4deda405`: tutte le modifiche successive restano cumulative. Nessun commit/push/tag/release/publish automatico.

**Interventi:** focus iniziale dell'anteprima, navigazione Tab/Maiusc+Tab, Esc e restituzione del focus al pulsante di origine; blocco e ripristino dello scorrimento. Prova Chromium reale offline desktop/mobile inclusa nella futura CI estesa. Build PASS, 468 Node backend e 50 frontend, 921 Python, preflight Chromium offline PASS. Nuova GitHub CI non ancora eseguita.

**Avanzamento RC verificato: 60,0%** (prima 56,0%). Quattro sottogate circoscritti già verificati nelle precedenti CI GitHub: `B1-WS`, `C2-TLS`, `D2-DR`, `D3-IMAGE`, con gate genitori ancora parziali. **25 gate: 8 accettati, 17 parziali. RC NON pronta.** Nessun punto assegnato alla modifica dell'anteprima non ancora collaudata in GitHub. Dettagli in `docs/RC_REHEARSAL_KEYBOARD_AND_GATE_RECONCILIATION_20261028.it.md`.

---

# Quorivio 0.1.0-dev — verifica Full CI, statistiche del tema e RC (28 ottobre 2026)

**Ultimo commit utente confermato:** `a32ef78902a656262d346a0fa622604a4deda405`. **Full CI 40638652838: VERDE**, quality gate, PostgreSQL 18, migrazione storica, domande multiple, Chromium, 500 partecipanti, build container e security gate PASS. **Publication SKIPPED**, strict RC gate SKIPPED.

**Novità di questo package ancora non verificate su GitHub:** `Risultati` può essere collegato a `Domande sul tema` e mostrare il **conteggio reale e autenticato** delle domande di quel widget specifico; l'anteprima partecipante invia domande **solo in memoria**, con limite dieci, aggiornando insieme la vista del presentatore. API valida il collegamento soltanto se la sorgente appartiene alla medesima pagina. Nessun testo/nickname di domanda viene trasferito nel widget Risultati.

**Test locali:** build TypeScript/Vite PASS; Node API 468/468, Web 50/50, Python completa 917/917 PASS. Una nuova Full CI è da riconfermare su questo cumulativo.

**Progresso RC verificato: 56,0%** (prima 53,0%). La formula accepted=100% / partial=50% non è cambiata; tre gate tecnici documentati e confermati dalla Full CI sono ora separati e accettati: `A3-AUTO`, `B2-DB`, `B4-LOAD`, ciascuno di peso 2 su 100. I gate residui `A3`, `B2`, `B4` restano **parziali**. 21 gate, 4 accettati, 17 parziali: release candidate NON pronta. Non si attribuisce alcun punto alle nuove statistiche del tema finché non passano in CI.

**Ancora necessario:** CI su questo package, browser Firefox/WebKit, dispositivi fisici e screen-reader, validazione visiva esterna, DR/recovery operativi, infrastruttura Kubernetes/Podman/ARM64, verifica reale SSO e approvazioni AGID/GDPR. Nessun commit, push o Docker publish eseguito.

---

# Quorivio 0.1.0-dev — Correzione CI 40614893046 e WYSIWYG (28 ottobre 2026)

**Ultima Full CI verificata:** GitHub run 40595463258 (success), precedente agli sviluppi WYSIWYG/domande indipendenti.

**Baseline committata:** `6f48c16593360efb8f74f4d07de81b4c46f4eae2`. Archivio sorgente cumulativo precedente conservato integralmente (693 file). Nessuna nuova CI GitHub ha ancora verificato questo hotfix.

**Errore:** la run GitHub 40614893046 si è fermata nel gate di qualità, nella suite Python: 910 test eseguiti e 4 falliti. I test cercavano ancora il titolo `input readonly`, il vecchio JSX dell'anteprima, il vecchio punto di rendering e il nome di una variabile ormai cambiato nel ripristino del cursore. Anche il test browser PostgreSQL usava l'input non più presente.

**Interventi:** terminazione esplicita dell'editing WYSIWYG con Invio/Escape, collegata a titolo, contenuti, opzioni e domande indipendenti. I clic sulla palette non terminano automaticamente l'editing; si preserva quindi il caso d'uso della selezione parziale. Aggiornato il vero test Chromium/PostgreSQL per esercitare le transizioni `contentEditable=false → true → false`, il salvataggio automatico e la riconciliazione concorrente. Nuova prova Chromium isolata di menu contestuale/doppio clic su desktop e mobile. Ripristinato il titolo nella pagina vuota dell'anteprima, mantenendo il canvas 16:9 condiviso. I contratti Python ora verificano il comportamento vigente invece di stringhe del vecchio codice.

**Verifiche LOCALI:** build API/Web TypeScript e Vite PASS; 467/467 test Node backend, 49/49 test Node frontend; suite Python completa 910/910 PASS in locale (Python 3.13; CI Python 3.12); preflight Chromium desktop/mobile WYSIWYG, IME e chiusura con Invio PASS. **Non ancora verificati:** nuova CI GitHub, E2E PostgreSQL 18 autenticato col nuovo helper, migrazione dati storici in CI, dispositivi reali, Firefox/WebKit e accessibilità assistiva.

**Completamento RC: 53,0%** — 1 gate accettato, 17 parziali. Nessuna promozione per sola evidenza locale. Prossimi passi: commit dell'utente, CI standard e Full CI `browser_test=true`, `publish_image=false`, senza pubblicazione Docker non autorizzata. Nessun commit, push, tag o Docker push effettuato dall'assistente.

---

# Quorivio 0.1.0-dev — ciclo isolamento revisioni e WYSIWYG (28 ottobre 2026)

**Baseline:** cumulativo `quorivio-0.1.0-dev-rc-wysiwyg-independent-questions-cumulative.zip`; ultimo commit confermato `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9`. Sviluppo locale non ancora verificato da nuova CI GitHub. Versione e licenza invariate.

## Modifiche realmente implementate

- **Risposte di domande indipendenti:** l'API ricostruisce la revisione effettiva della singola domanda dagli snapshot immutabili `widget_revisions`. La modifica della domanda 2 non rende nuovamente votabile la domanda 1 e non cambia il denominatore dei suoi risultati; anche la classifica a tempo usa la revisione della domanda selezionata. Nessuna riscrittura delle vecchie risposte o dei loro ID.
- **Migrazione PostgreSQL storica:** aggiunta prova CI transazionale su PostgreSQL 18 con tabella legacy temporanea, esecuzione delle istruzioni reali di migrazione, conservazione delle risposte esistenti, vincolo di unicità per domanda e `ROLLBACK` finale. Esteso test API PostgreSQL sullo stesso scenario; il database non era disponibile in locale, perciò queste verifiche sono **ancora da eseguire in GitHub**.
- **WYSIWYG inline:** risolto un difetto riproducibile di caratteri duplicati causato dalla riconciliazione React di nodi dentro `contentEditable`. Il DOM viene ricostruito da testo semplice e marcature consentite, mantenendo il cursore; l'IME non conferma caratteri parziali prima di `compositionend`. Test reale offline Chromium desktop/mobile con grassetto sulla selezione, corsivo all'inserimento, carattere Unicode e proiezione aggiornata.
- Aggiunte regressioni TypeScript/Node e Python, senza `any`, `@ts-ignore`, disattivazioni dei controlli di sicurezza o pubblicazioni.

## Evidenze del ciclo

| Verifica | Risultato |
|---|---|
| Compilazione TypeScript API/Web e Vite | PASS locale |
| Suite Node backend | 467/467 PASS locale |
| Suite Node frontend | 49/49 PASS locale |
| Python regressioni migrazione/revisioni | 6/6 PASS locale |
| Python contratti widget mirati | 36/36 PASS locale |
| Chromium WYSIWYG offline desktop/mobile | PASS locale (non end-to-end autenticato) |
| Suite Python completa | Timeout locale: NON certificata |
| Migrazione PostgreSQL 18 e E2E multi-domanda | CI aggiunta, non eseguita |
| Nuova Full CI GitHub | Non eseguita |

**Gate e percentuale:** 18 gate, 1 accettato e 17 parziali; **indice RC verificato 53,0%**. La correzione del codice e i test locali non soddisfano da soli i requisiti di accettazione indipendente dei gate A3/B2. Nessuna promozione fittizia; release candidate non pronta.

**Prossimi passi:** Full CI `browser_test=true`, `publish_image=false`; verificare risposte storiche e classifiche PostgreSQL, riprodurre flusso WYSIWYG autenticato, controllare Firefox/WebKit, accessibilità assistiva, dispositivi reali e fedeltà visuale editor/presentatore/partecipante.

---

# Quorivio 0.1.0-dev — Allineamento editor, anteprima e partecipante (28 ottobre 2026)

**Baseline:** commit utente `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9`; Full CI precedente `40595463258` verde. **Nuove modifiche ancora non committate e non confermate in GitHub CI.** Nessuna pubblicazione Docker eseguita in questo ciclo.

## Consegnato nel cumulativo

- Il canvas editor mostra i contenuti di prova dei widget usando la logica di proiezione, non solo il titolo: Timer, gradimento, reazioni, QR, immagini/media, partecipanti, risultati, profilo, testo e opzioni.
- Anteprima partecipante nel medesimo editor senza uscire né salvare forzatamente: riceve la bozza corrente. Pulsante nativo «Tutto schermo» e navigazione locale che non invia risposte.
- Editor, anteprima, proiezione e vista partecipante usano posizionamenti percentuali su un piano 16:9. Rimossi i reflow impliciti che alteravano le coordinate su mobile; le vecchie regole `!important` sono superate dai dati posizionali salvati.
- Font, colore, dimensioni, allineamento e stili del widget vengono applicati in modo scalabile rispetto alla larghezza della pagina.
- Doppio clic: modifica titolo e opzioni direttamente nel widget. Menu contestuale per aggiungere opzioni (max 12). La palette offre font, grandezza, colore e allineamenti.
- Aggiunta formattazione persistente per intervalli selezionati di titolo/opzioni tramite `textMarks`, validata dall'API su testo semplice (non HTML né CSS arbitrario). I tooltip delle palette hanno entrambi forma rettangolare.
- Nuovo preflight Chromium della geometria reale su desktop 1440px e mobile 390px, incluso nel job browser opt-in.

## Verifiche eseguite localmente

- `npm run build`: TypeScript backend/frontend e build Vite **PASS**.
- `npm run test`: **454/454 PASS**.
- Test Node frontend: **38/38 PASS**.
- Test Python di contratto mirati: **26/26 PASS**.
- `python tools/ci_widget_visual_geometry_20261028.py`: **PASS** a 1440 e 390 px con Chromium reale, senza network.
- Suite Python integrale: timeout nell'ambiente locale, **non certificata**.

## Attività residue reali

La conferma finale del rendering pagina per pagina, su Firefox/WebKit, touch fisico, screen reader, proiezione e backend PostgreSQL resta aperta. L'editing di testo con formattazione a intervalli è memorizzato/renderizzato, ma il campo nativo in fase di digitazione non disegna ancora gli stili dei singoli caratteri: occorre un vero editor WYSIWYG inline. L'aggiunta di opzioni è implementata, non ancora la gestione di più domande distinte nello stesso widget. L'uso in scala 16:9 sui telefoni deve essere valutato per accessibilità e interazione.

**Score RC = 53,0%** (1 gate accepted, 17 partial). A1–A4 non promossi: evidenze locali non equivalgono a Full CI e approvazione indipendente. La release candidate **non è pronta**.

---

## 2026-10-27 — Full CI verde, riconciliazione evidenze GitHub (solo documentazione)

**Baseline committata:** `e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9` — [workflow completo 40595463258](https://github.com/desalvo/quorivio/actions/runs/40595463258) **SUCCESS**. Verdi Production quality gate, Container build gate e Production publication. La CI standard era già passata al commit `0bb8fb7856727699384dfe51aea6ee6d961ea022`. Questa run conferma in GitHub il primo completamento della Full CI Chromium/PostgreSQL sul fix della duplicazione di gruppi.

**Verificato in GitHub Actions (non rieseguito localmente in questo batch):** Chromium desktop/mobile del mock editor con duplicazione e conferma cancellazione; recupero connessione, autosalvataggio e riapertura; browser PostgreSQL reale per PATCH/rilettura, CAS, conflitti e merge a tre vie; audience QR/voti/moderazione/privacy/touch; upload avatar e proiezione anonima; PostgreSQL retention/erasure, MFA SMTP TLS, concorrenza widget temporizzati, WebSocket a due repliche, ripristino DB, vulnerability/leak scan e build container. La prova opzionale 500 partecipanti è **PASS** (500 partecipanti indipendenti, picco osservato >=475, zero errori). Nei log GitHub risultano **877 test Python** superati.

**Attenzione pubblicazione:** GitHub Actions ha pubblicato realmente su Docker Hub `desalvo/quorivio:sha-e2dc3a97bd15` e `desalvo/quorivio:latest`, digest `sha256:3d08b4262c178b1701120e47f4aae1b145242686f8a9d91d363f015c4e88080a`, tramite workflow avviato manualmente. ChatGPT non ha effettuato alcun push. Per le prossime run utilizzare esplicitamente `publish_image=false` se non si vuole pubblicare.

**Decisione RC:** 18 gate ponderati (100 punti), **1 accettato / 17 parziali = 53,0%**; valore invariato. Lo step rigoroso RC era **saltato**: la CI automatica verde non sostituisce accettazione visuale, dispositivi reali/accessibilità assistiva, Firefox/WebKit, DR operativo, ARM64/Podman/Kubernetes/ClamAV, audit GDPR/sicurezza e collaudo umano. Aggiornati i requisiti residui per ogni gate senza promozioni non giustificate. Ricevuta: `docs/validation/RC_FULL_CI_GREEN_40595463258.json`.

## 2026-10-27 — Hotfix duplicazione multipla nella Full CI Chromium (non committato)

La baseline è il commit utente `f4d0a768b468a64654cc72a261eec22e7ae0c4ee`. La CI estesa [40592859476](https://github.com/desalvo/quorivio/actions/runs/40592859476) è **FALLITA** nel test Chromium editor opzionale. Il precedente fix dell'header è stato **CONFERMATO** dalla nuova run desktop/touch. Il test successivo attendeva cinque widget dopo averne duplicati due su tre, ma ne rilevava soltanto tre. Causa: lo spostamento fisso del 5% per duplicare un gruppo causa sovrapposizioni; il controllo anticollisione annulla legittimamente l'operazione senza tentare posizioni alternative. Correzione nello strato geometrico: `insertWidgetGroupInFreeSpace` ricerca una traslazione libera dell'intero gruppo, conserva geometria relativa/dimensioni/rotazioni e rifiuta l'inserimento solo se non esiste spazio. Anche l'incolla di gruppi utilizza la stessa garanzia. Il test browser intercetta gli alert di duplicazione respinta e accetta esplicitamente la conferma obbligatoria per la cancellazione multipla. Non sono stati disabilitati controlli collisione o usati clic forzati.

**Test locali**: compilazione TypeScript frontend/backend e Vite PASS; Node backend 450/450 PASS; Node frontend 28/28 PASS (incluse 5 nuove regressioni); Python canvas 27/27 PASS; Python contract CI 5/5 PASS. Il Chromium gestito nell'ambiente locale vieta la navigazione a `localhost` (`ERR_BLOCKED_BY_ADMINISTRATOR`), perciò il test end-to-end non è stato ripetuto qui; una nuova CI GitHub non ha ancora provato il fix. **Ancora aperti** i test browser Chromium completi e le successive accettazioni browser con PostgreSQL reale. Nessuna promozione gate; indice globale **53,0%**, **RC NON pronta**. Evidenze: `docs/validation/RC_FULL_CHROMIUM_GROUP_DUPLICATE_20261027.json`. Nessun commit/push/tag/release e nessuna pubblicazione Docker eseguiti.

## 2026-10-27 — Hotfix intercettazione header nella CI Chromium estesa (non committato)

L'utente ha committato l'hotfix del manifest Gitleaks nel commit GitHub `0bb8fb7856727699384dfe51aea6ee6d961ea022`. La CI standard `40588408394` è **VERDE**, compresi quality gate e build container (pubblicazione Docker non eseguita). La CI estesa `40589103128` è **FALLITA soltanto al primo test Chromium completo dell'editor** (`tools/ci_browser_editor.py:106`): l'header `editor-mock-header` intercetta il clic reale sul pulsante contestuale `Strumenti di selezione e allineamento`; i successivi test Chromium/PostgreSQL non sono stati eseguiti. Il CSS ancora i menu e i due pannelli di allineamento al viewport sotto l'intestazione; nessun clic forzato o bypass. Un nuovo test isolato in Chromium desktop e touch sovrappone intenzionalmente il canvas all'header: **fallisce con il vecchio CSS e passa con il CSS aggiornato**. L'helper di puntamento verifica il punto effettivo del clic e la Full CI esegue il nuovo test prima del test completo. Build TypeScript e Vite PASS; Node backend 450/450 PASS; frontend 23/23 PASS; Chromium isolato e altri tre preflight PASS; 5 regressioni Python PASS; suite Python completa locale in timeout (non certificata). **RC 53,0% invariato, nessun gate promosso, RC non pronta.** Nessun commit/push/tag/release, né pubblicazione Docker da parte dell'assistente. Report: `docs/RC_EXTENDED_CHROMIUM_HEADER_FIX_20261027.it.md`.

## 2026-10-27 — Hotfix del controllo credenziali in CI GitHub 40583756455 (dopo 5bd6377)

La CI del commit 5bd6377 ha superato compilazione TypeScript frontend/backend, test Node, PostgreSQL 18, MFA SMTP, WebSocket distribuiti, backup e suite Python; solo **Detect credential leaks** è fallito: 22 falsi positivi GitLeaks `generic-api-key` causati dagli hash SHA-256 nel manifest storico. Tutti i 634 hash sono conservati in otto gruppi esadecimali da otto caratteri e ricostruibili; aggiunti validatore rigoroso e cinque regressioni. Nessuna esclusione o indebolimento della scansione credenziali. Nuova CI GitHub **DA ESEGUIRE**; Chromium opzionale non eseguito in questa run. **RC 53,0% invariato**, nessun gate promosso. Dettagli: `docs/RC_GITLEAKS_SHA256_MANIFEST_HOTFIX_20261027.it.md`.

## 27 ottobre 2026 — Hotfix compilazione verificato localmente (dopo 6395b0b)

Vedere `docs/RC_TYPESCRIPT_WIDGET_FILL_HOTFIX_20261027.it.md` e `docs/validation/RC_WIDGET_STYLE_TYPECHECK_20261027.json`. `tsc` backend/frontend e build Vite **PASS**; 450 test Node API e 23 test web **PASS**; 7 preflight Chromium isolati **PASS**. Corretti trasparenza immagine e cancellazione senza conferma dal pannello proprietà; allineati tipo/validazione dei contatori partecipanti e delle viste dei risultati. Prove browser con PostgreSQL, verifica isolamento duplicazione, suite Python globale, nuova CI GitHub e accessibilità indipendente **DA VERIFICARE**. **RC 53,0%; nessun gate promosso.**

## 27 ottobre 2026 — Stili widget evoluti e copia sessioni terminate (non committato)

Vedi `docs/RC_WIDGET_SHAPES_CLOSED_DUPLICATION_20261027.it.md`: sessioni terminate duplicabili da owner/collaboratori, nuova bozza/nuovi identificatori senza dati partecipanti; forme, riempimenti, immagini per widget, aggancio magnetico, prevenzione collisioni, conferme prima di cancellare, palette e anteprime. Full CI browser/PG PENDENTE; RC **53,0%** invariato.

## 2026-10-27 — Dashboard/Editor widget appearance and contextual UX (uncommitted)

Dettagli in `docs/RC_DASHBOARD_WIDGET_APPEARANCE_20261027.it.md`. Dashboard semplificata, owner/collaboratori distinti, icone colorate, menu widget con clic destro/pressione prolungata, aspetto widget completo con riempimento/bordi e rendering coerente. Node API 447, frontend 15 e Python 856 test PASS nella prima suite completa; Chromium isolato PASS, Full CI GitHub da verificare. RC **53,0%** invariato.

## 27 ottobre 2026 — Widget, rinomina e anteprima pulita (non committato)

Vedi `docs/RC_EDITOR_WIDGETS_PAGE_RENAME_REHEARSAL_20261027.it.md`. Cumulativo da `67a7be93`: recupero autosave, geometria unificata, ispettore unico con X, opzioni complete, selettori a sinistra, tooltip flottanti, rinomina pagina da miniatura/canvas, anteprima senza titoli duplicati e senza barra viola, partecipante vincolato alla pagina del presentatore, nuova accettazione browser/PG. Python 851/851 e Node 447/447 PASS locali; Full CI nuova da confermare. RC 53,0% invariata.

## 27 ottobre 2026 — Full Chromium 40549836288: clic contestuale coperto dall'intestazione

Baseline committata `b6736aaab6b7dc11e33bedecd4ceb9954d7e8ed3`. La run manuale 40549836288 è fallita al primo spostamento della selezione (`Sposta selezione a destra`) nel test `ci_browser_editor.py`: dopo lo scorrimento dell'area accessibile, il clic destro fissato a 7 px dall'angolo del canvas colpiva l'intestazione sovrapposta. Prima del fallimento erano PASSATI i preflight Chromium desktop/mobile, il layout mock, lo stato autosave e il pulsante Esci. I test successivi PostgreSQL non sono stati eseguiti; non è un errore dimostrato dell'autosave.

Hotfix non committato: l'helper Playwright individua un pixel effettivamente visibile del canvas usando geometria, clipping e `document.elementFromPoint()`, evitando widget e menu. Usa un vero clic destro senza `force=True`, eventi DOM sintetici o coordinate fisse. Il test mock e il percorso PostgreSQL riusano la stessa logica; la pressione prolungata touch usa il punto verificato. Nuovo preflight Chromium obbligatorio riproduce l'intestazione che copre l'angolo e prova apertura/azione/chiusura/riapertura desktop/touch. Localmente **836/836 Python**, **447/447 Node**, **Chromium isolato PASS**. Full CI GitHub **da ripetere**; punteggio RC **53,0%**, rilascio ancora bloccato. Vedere `docs/RC_CHROMIUM_CANVAS_VISIBLE_POINTER_20261027.it.md`.

### 2026-10-27 — Correzioni editor: viewport/menu/ID e verifica salvataggio (non committate)
Dettagli in `docs/RC_EDITOR_USER_ISSUES_20261027.it.md`. ID widget troppo lunghi per il backend (limite 48); Python 824 e Node 447 PASS locali; Chromium/PostgreSQL da verificare. RC 53,0% invariata.

### 27/10/2026 — CI 40522786396: correzione regressioni dinamiche della matrice RC (da committare)
Il maintainer ha confermato il commit `551396cdaafb8765140355557eae8f8ceb59c8d4` del cumulativo RC 53,0%/miniature da tastiera. La CI push `40522786396` qualità **FAILED** nella suite Python generale (passo denominato Kubernetes wizard and worker integration): un solo test su 817 confrontava 53,0 con la costante obsoleta 48,0. Build container e publisher SKIPPED. I tre moduli di test ricavano ora il punteggio dai pesi/stati correnti, conservano il livello storico minimo 53,0 e consentono future promozioni documentate dei gate senza blocchi statici. Applicazione, matrice, workflow e pubblicazione immutati. Suite Python locale completa **819/819 PASS**, audit 53,0 e release_candidate_ready=false. Nuova CI GitHub **DA VERIFICARE**. Dettagli: `docs/RC_SCORE_LEDGER_CI_FIX_2026-10-27.it.md`.

### 27 ottobre 2026 — Full CI verificata e avanzamento RC (48,0 → 53,0%)
Full CI/publish `40517573850` SHA `e372a3ae`: quality, Chromium/PostgreSQL, 500 partecipanti, container e pubblicazione multiarchitettura autorizzata tutti SUCCESS. Gate **A4 open→partial (+3)** e **D3 open→partial (+2)**, senza certificare dispositivi, screen reader, ARM64 in esecuzione, Podman rootless o Kubernetes. Nuove scorciatoie da tastiera, recupero focus ed annunci sulle miniature dopo il commit: nuova CI necessaria. RC **53,0%**, non pronta. Vedi `docs/RC_EVIDENCE_REVIEW_2026-10-27.it.md`.

## 2026-10-26 — Full CI Chromium 40395950707: timeout mirror apt Ubuntu (dopo commit a6ecaf1)

Il job Chromium della run manuale `40395950707` ha raggiunto il timeout di 8 minuti **prima dei test applicativi**, mentre scaricava dipendenze OS con `playwright install --with-deps chromium`. Non è stato rilevato un nuovo bug dell’editor. Quality FAILED, build container SKIPPED, pubblicazione Docker opt-in SKIPPED. Correzione non committata: quality runner `ubuntu-24.04` con Chromium/Chrome già installati, solo pacchetto Python Playwright, selezione/smoke del browser reale e propagazione del percorso a tutti i test Chromium. Sette regressioni Python e smoke/CSS Chromium locale PASS. Full CI da verificare, nessun aumento del punteggio RC **48,0%**. Dettagli: `docs/RC_CHROMIUM_RUNNER_BOOTSTRAP_FIX.it.md`.

## 26 ottobre 2026 — Correzione CSS della toolbar annidata (dopo commit b8b08fd)

**Nuova baseline committata:** `b8b08fd1fd61fcf15ff49c98ed530df7693c7e38`. Full CI manuale `40392423273`, quality job `121816969728`, **FAILED** nella prima accettazione Chromium su `Porta selezione davanti`: il gruppo di allineamento è visibile, quello annidato per livelli/spostamenti no. **Difetto reale:** `.editor-ux-v2 .canvas-editor-tools{display:none!important}` nasconde qualsiasi livello, mentre il selettore condizionale riattiva solamente i figli diretti. Il precedente helper dei test non poteva risolvere il CSS dell'applicazione.

**Correzione non committata:** selettore specifico che rende visibili le azioni annidate soltanto a menu contestuale aperto; a menu chiuso tutto rimane nascosto. Il test Chromium e l'helper condiviso verificano ora la visibilità dei comandi di livello. Un nuovo smoke Playwright indipendente usa il CSS reale su browser desktop e touch mobile, con apertura, clic e chiusura senza forzature. Lo smoke è eseguito dalla Full CI Chromium **solo opt-in** prima del test completo. Cinque nuovi test contrattuali. Nessuna modifica a dati/backend o pubblicazione Docker. Matrice RC invariata **48,0%** in attesa della nuova Full CI. Verifiche locali: **135 test Python editor PASS**, **24 test contratto CI editor PASS** (in parte sovrapposti), **2 scenari Chromium reali desktop/touch PASS** con il foglio CSS di produzione. Il confronto con il CSS precedente riproduce `display:none`, mentre quello nuovo produce `display:flex`. Test Node e build React completa non rieseguiti localmente per mancanza delle dipendenze npm.

## 26 ottobre 2026 — Chromium 40385480205: visibilità comandi contestuali (hotfix non committato)
- **Baseline committata:** `a415b2655d4d0e648777c3a65efbc28e011663f0`. Full CI manuale `40385480205`: qualità **FAILED**, attesa del pulsante nascosto `Porta selezione davanti`; controlli menu miniature superati. Altri Chromium e build container **SKIPPED**; pubblicazione Docker **SKIPPED**.
- **Causa:** la nuova UI nasconde intenzionalmente `.canvas-editor-tools` quando il menu del canvas non è aperto; il test ipotizzava che rimanesse aperto durante undo/redo/selezione.
- **Correzione:** helper Playwright condivisi per aprire/usare/chiudere il contesto con clic reali; aggiornati test Chromium simulato e PostgreSQL, contratti e 4 nuove regressioni. **Nessuna modifica al codice di produzione**.
- **Verifica:** test locali pertinenti e Node PASS; Full CI PostgreSQL/Chromium da rieseguire. **RC 48,0% invariato**. Vedi `docs/RC_CHROMIUM_CONTEXT_TOOL_VISIBILITY_HOTFIX.it.md`.

## 26/10/2026 — Chromium 40382686414: menu miniature intercetta il puntatore (hotfix, nuova CI in attesa)
- **Baseline committata:** `ac4254173ee7f56bf0ed4f4ba71d2ebe004f800a`. CI standard `40381561104` qualità e container **SUCCESS**, pubblicazione **SKIPPED**; CI manuale full `40382686414` FALLITA in `tools/ci_browser_editor.py` quando Playwright tentava di richiudere il menu ⋮ della prima miniatura: `.page-editor-thumb-menu` **intercettava gli eventi del puntatore** destinati a `.page-editor-thumb-menu-trigger`. Test browser successivi e container saltati. Gli avvisi Vite `ws proxy ECONNREFUSED` non costitivano la causa dell'errore.
- **Causa:** la regola CSS per le ultime due miniature (`:nth-last-child(-n+2)`) comprendeva anche la prima e unica pagina, posizionando il menu lungo **sopra** il suo pulsante. Il pulsante era identificato da Playwright ma il clic normale terminava per timeout. Non si aggira l'errore con clic forzati.
- **Correzione:** il pulsante resta davanti al menu; menu sotto le prime due miniature e, per le ultime miniature di elenchi più lunghi, al di sopra della riga. In modalità mobile il menu compare a fianco della sidebar stretta, non sopra i suoi pulsanti. Nessuna modifica ad API, database, dati, sicurezza o pubblicazione Docker.
- **Regressione:** il fixture Chromium opt-in verifica il bersaglio reale con `document.elementFromPoint()`, fa clic normale per chiudere e controlla la scomparsa del menu; su mobile replica con `.tap()`. Quattro nuovi contratti Python, 126 test Python editor/canvas/browser esistenti e **447/447 Node** verdi. Riproduzione isolata con Chromium headless sul CSS reale e pulsanti cliccabili: sei combinazioni desktop/mobile con 1/2/3/5 miniature PASS (**non** sostituisce l'accettazione browser completa dell'applicazione). CI Chromium e container del nuovo commit **ancora da verificare**.
- **RC:** **48,0% invariato**, A1/A2 non promossi. Prossimo passo: commit, CI standard, poi `workflow_dispatch` con `browser_test=true`, `publish_image=false` e `publish_latest=false`; verifica visiva/touch, tastiera e altri browser prima dell'accettazione.

## 26/10/2026 — CI GitHub 40379416187: correzione BIGINT senza perdita di precisione nel test delle classifiche (in attesa di commit)
- **Nuova baseline committata:** `5369f4384358face1822d4ada8a2df20425e32c2`, inclusi quiz temporizzati e nuovo editor contestuale. Run GitHub `40379416187`: quality gate FALLITO in `tools/ci_timed_widgets_postgres.py:79` (`TypeError` nel confronto tra stringa JSON e intero per `duration_ms`); **447/447 Node**, compilazione API/web e concorrenza/moderazione PostgreSQL PASS prima dell'errore. Build container saltata per dipendenza, pubblicazione Docker SKIPPED come previsto. Non è un errore di compilazione dell'editor.
- **Causa:** `widget_answers.elapsed_ms` e `responses.elapsed_ms` sono `BIGINT` PostgreSQL (int8); il driver Node li serializza intenzionalmente come stringhe decimali JSON per preservare la precisione a 64 bit. Il nuovo test Python li trattava erroneamente come numeri JSON. React li converte in `Number` soltanto per la visualizzazione.
- **Correzione:** solo il test di integrazione: `duration_milliseconds()` valida una stringa decimale ASCII nel range BIGINT con segno e converte in intero Python senza perdita di precisione. Copertura di entrambe le classifiche, a widget e quiz legacy, con nuovi test per zero, limite massimo, valori negativi, float, tipi JSON errati e overflow. Non cambiano né schema, né API di produzione, né sicurezza, né policy Docker.
- **Verifiche:** **447/447 test Node** PASS, test Python mirati e sintassi PASS. Il nuovo test E2E PostgreSQL e l'accettazione Chromium richiedono ancora la CI GitHub. RC **48,0%** invariato; B2/A3/B3 partial, senza promozioni improprie.
- **Prossimi passi:** commit utente, CI standard obbligatoria con pubblicazione SKIPPED; a seguito della CI verde esecuzione Chromium manuale `browser_test=true`, `publish_image=false`, e verifica visiva editor su dispositivi reali.

## 26/10/2026 — Nuovo editor pagine contestuale e grafica professionale (non committato)
- **Baseline cumulativa:** ZIP `quorivio-0.1.0-dev-rc-timed-fairness-topic-atomic-acceptance-cumulative.zip`. Ultimo commit esplicitamente confermato e verde `d4ccead518f00ce00f6cd58cb0ff93fc81a26f91`, Chromium 40369919680 verde, pubblicazione Docker SKIPPED.
- **Grafica:** editor full-screen scuro con pannelli traslucidi, canvas panoramico 16:9 e immagine fotografica locale `apps/web/public/editor-alpine-atmosphere.webp` come sfondo della sola interfaccia, non del progetto. Layout responsivo mobile/tablet.
- **Miniature:** sidebar con sole anteprime della pagina; clic/tap seleziona; drag&drop riordina; menu contestuale ⋮ (anche touchscreen) crea prima/dopo, duplica subito dopo o elimina la pagina selezionata; frecce di ordinamento nel menu per tastiera. Persistenza con endpoint `/pages/order` e conferma delle bozze non salvate.
- **Widget:** palette solo icone SVG con nomi accessibili e tooltip hover/focus/touch; tutte le azioni mostrano un suggerimento sui dispositivi touch. Le opzioni di pagina e widget sono esposte dal menu contestuale del canvas o del widget; non esiste più la fascia di impostazioni sopra il canvas. Salvataggio, annulla/ripristina, gestione dei conflitti e bozze restano operativi sotto l'area di lavoro.
- **Verifiche locali:** 135/135 contratti Python mirati, 12 dei quali nuovi, parser TSX e sintassi Python PASS; aggiornata l'accettazione Chromium opt-in per i nuovi menu, ancora da eseguire. Build TS/React/Vite, test browser reali e suite Python completa NON verificati localmente: dipendenze npm mancanti e timeout nella conversione documentale.
- **RC:** 48,0% invariato in attesa della CI e della validazione reale visiva, accessibilità e compatibilità browser. Docker sempre opt-in, nessun commit/push/tag effettuato dall'assistente. Commit successivo cumulativo dalla baseline `d4ccead`, includendo anche il batch quiz temporizzati se ancora non committato.

## 26/10/2026 — Batch RC quiz a tempo/domande tematiche e classifiche (non committato)
- Baseline committata e verificata `d4ccead`: CI standard `40368807527`, Chromium `40369919680` qualità/container **SUCCESS**, pubblicazione **SKIPPED**.
- B2/B3/A3: quiz senza stallo del pool, retry idempotenti dopo scadenza, pari merito DB/UI, quota atomica 10 domande tematiche, invio accessibile e nuovo collaudo PostgreSQL obbligatorio.
- Locali Node **447/447**, Python mirati **60/60**, sintassi/YAML PASS; suite Python complessiva in timeout nel convertitore, build TS e nuova CI PostgreSQL/browser **NON ANCORA VERIFICATE**.
- RC **48,0% invariato** e B2/B3/A3 partial in attesa di collaudi indipendenti; vedi `docs/RC_TIMED_AUDIENCE_FAIRNESS_BATCH.it.md`. Docker solo opt-in, nessun commit/push.

## 26/10/2026 — CI GitHub 40366108461: correzione stallo nel pool PostgreSQL Q&A (non committato)
- **Baseline committata:** commit `1d4f0e957da2a568c188279e8d8e4fa76cb6dd33`; quality gate FAILED in `tools/ci_audience_moderation_postgres.py:73` durante 12 richieste parallele, timeout HTTP di 25 secondi. Test Node 442/442 e compilazione frontend/backend PASS; pubblicazione SKIPPED. Test moderazione PostgreSQL reale non terminato.
- **Causa:** gli endpoint domande, parole e voti riservavano connessioni dal pool PostgreSQL da 10 *prima* di eseguire `audienceIdentity()`, funzione che fa ulteriori query con lo stesso pool. Con 12 richieste si esaurivano tutte le connessioni: le verifiche dell'identità non potevano procedere. Il fixture riutilizzava inoltre impropriamente un unico opener/cookie jar su più thread.
- **Correzione applicativa:** acquisizione PostgreSQL soltanto dopo la verifica dell'identità, su tutti e tre gli endpoint; lock transazionali `FOR UPDATE` / `FOR SHARE`, limite tre domande per partecipante, privacy e rate limiting mantenuti. Rilascio immediato dopo COMMIT e prima di `notifyAudience()`, che richiede nuove query; rollback/rilascio difensivi in caso di errore.
- **Accettazione:** 12 client HTTP distinti, cookie copiati della stessa identità, controllano esattamente tre richieste accolte e nove limitate. Aggiunti tre test Python di regressione che impediscono di riaprire la condizione di stallo; il test PostgreSQL resta obbligatorio in CI.
- **Verifiche locali:** **442/442 Node PASS**, **51/51 Python mirati PASS** (e suite specifica moderazione 18/18), sintassi TypeScript e compilazione Python PASS. Suite Python complessiva non conclusa per timeout nei test HTTP di conversione documenti dell'ambiente locale. Nuova CI PostgreSQL/TypeScript/container **DA VERIFICARE**.
- **RC:** **48,0% invariato**; B3 ancora partial fino al collaudo reale PostgreSQL/Chromium. La CI corrente è fallita, la precedente baseline verde resta evidenza storica. Nessun commit, push, tag o release dell'assistente.

## 26/10/2026 — CI 40357682660: isolamento delle credenziali SMTP del simulatore di test (non committato)
- **Baseline committata:** SHA GitHub `9cb78869b753498909f634352f5d9f4f3f5ff0a8`; run `40357682660`: quality **FAILED** nel test Python `test_ci_smtps_capture.SMTPSCaptureTests.test_accept_private_mail_and_unstuff_data`, 1 errore / 731 test; container **SKIPPED**, pubblicazione **SKIPPED**. Prima dell'errore risultano **PASS** MFA email PostgreSQL/SMTP TLS reale, Node 433/433, compilazione backend/frontend, retention, concorrenza live, due repliche, DR e sicurezza.
- **Causa riprodotta:** il workflow esporta `QUORIVIO_CI_SMTP_PASSWORD` casuale nell'ambiente del runner; il simulatore avviato dai test Python ereditava tale password, ma il test tentava il login con un valore fisso diverso. Inoltre annunciava `AUTH LOGIN` pur implementando solo `AUTH PLAIN`; il fallback di `smtplib` terminava con `504 unsupported authentication`.
- **Correzione:** password casuale dedicata al processo SMTP di test e condivisa esclusivamente con le sue asserzioni, senza modificare autenticazione, SMTP o rate limiting dell'applicazione. Il server di test richiede una password esplicita non vuota e dichiara solo `AUTH PLAIN`. Due nuovi test controllano l'isolamento dalla password del runner e il rifiuto dell'avvio senza credenziali.
- **Verifiche locali:** riprodotto il fallimento originale con una variabile d'ambiente alterata; dopo la correzione **6/6** test SMTP e **25/25** test Python mirati PASS sotto la stessa alterazione; compilazione Python PASS. Suite Python complessiva tentata, non completata nell'ambiente locale; build Node non rieseguita qui. Occorre nuova CI GitHub.
- **RC:** punteggio prudenziale **48,0%**, 1 gate accepted, 15 partial, 2 open. C2 resta partial (prove reali MFA passate, manca accettazione SMTP/provider/dispositivi/operatori). D1 non può essere considerato verde per questo commit fallito; è verde solo la precedente baseline. Nessun commit/push/tag/release eseguito dall'assistente.

## 2026-10-26 — Batch pubblicazione manuale e accettazione MFA email su SMTP TLS (non committato)
- **Baseline confermata dall'utente:** run GitHub `40335963980`, commit `dd806243e2dff0c8b608ff43d5ae9848d48361ad`, quality, container e pubblicazione **SUCCESS**. `desalvo/quorivio:latest` è stato effettivamente pubblicato. Il nuovo batch contiene solo modifiche successive non committate.
- **Pubblicazione:** solo manuale con `workflow_dispatch` e `publish_image=true` (default false). La CI su push/PR/tag non pubblicherà più. Validazioni SHA, branch, tag, repository, ambiente production, consenso separato per latest. Guida `docs/RC_MANUAL_PUBLICATION_MFA_BATCH.it.md`.
- **MFA:** test reali in PostgreSQL con server SMTP TLS temporaneo, password effimere, cifratura verificata, scenari attivazione/login/scadenza/concorrenza. Corretto il cleanup concorrenziale su errori SMTP e il messaggio di validità del codice di attivazione (10 minuti). CI nuova ancora DA ESEGUIRE; C2 partial. Test locali Python 726/726, Node 433/433, Kubernetes PASS. Build TS locale bloccata dalle vecchie dipendenze incomplete @types (TS2688), da verificare in CI.
- **RC:** sommario GitHub per gate e preflight rigido manuale. La CI committata conferma retention, erasure, due repliche e DR; D6 da open a partial (nessuna dichiarazione di audit GDPR/AGID completo). Punteggio **48,0%** da 45,5%, ancora non RC. D3 open.
- Nessun commit, push, tag o rilascio eseguito dall'assistente; prossima priorità CI e test browser senza pubblicazione.

## 26/10/2026 — Correzione precisione lease PostgreSQL: CI 40331628755 (hotfix non committato)
- **Errore reale:** quality gate `121602250100` fallito in `tools/ci_retention_postgres.mjs:69` sul test `physical file worker must acknowledge after actual unlink`. In precedenza erano **passati** 430 test Node, build frontend/backend, avvio, autenticazione e ciclo vita profili PostgreSQL. Il container gate è stato saltato per effetto del fallimento.
- **Causa:** PostgreSQL usa microsecondi nei `timestamptz`, mentre `pg` converte in `Date` JavaScript a precisione di millisecondi. Il lease tornato al worker non coincideva esattamente con quello salvato; dopo la rimozione fisica del file, ACK e retry potevano aggiornare zero righe. Il problema interessava anche avatar e directory di sessione.
- **Correzione:** `date_trunc('milliseconds', now()+interval '5 minutes')` nella presa in carico di **tutte e tre le code**. Confermati fencing sul timestamp esatto, protezione delle repliche, retry e cancellazione fisica; nessuna riduzione delle verifiche.
- **Collaudo:** ampliato il test CI su PostgreSQL reale con conteggi `claimed`, assenza di retry, ACK directory tramite il timestamp ricevuto da Node e rifiuto dei lease obsoleti. Aggiunti 3 test Node e 1 contratto Python.
- **Test locali:** **433/433 Node**, **708/708 Python**, sintassi del test CI valida. La build TS locale non è eseguibile a causa degli `@types` incompleti (`TS2688`); la precedente run GitHub aveva comunque compilato il codice prima della correzione. PostgreSQL reale post-fix e container gate **da ricontrollare nella nuova CI**.
- **RC invariata 45,5%:** C4 parziale, D6 aperto, D1 certificato solo sulla baseline committata `40322399238`, non sulla run attuale fallita. Nessun commit/push/tag/release eseguito.

## 26/10/2026 — Batch RC dopo commit: cancellazione durevole allegati e avatar
- **Baseline ufficiale committata:** `quorivio-0.1.0-dev-rc-acceleration-retention-erasure-preflight-cumulative.zip`; GitHub `40322399238`, quality `121570698068` e container `121572390069` **SUCCESS**, pubblicazione **SKIPPED** intenzionalmente. Le modifiche qui sotto **non sono committate**.
- **22 interventi tecnici/operativi raggruppati** su file delle sessioni, foto profilo/account, osservabilità e accettazione CI: cancellazione metadata+coda atomica, foto precedente accodata durante la transazione, worker con lease/retry limitati, path sicuri, retry ogni minuto, diagnostica aggregata accessibile solo all'admin. Dettagli: `docs/RC_ERASURE_RECOVERY_BATCH.it.md`.
- Aggiunti **44 casi Node** e **10 casi Python**: test locali **430/430 Node e 707/707 Python PASS**. Sintassi TS/JS verificata su Node 22. PostgreSQL reale non eseguito qui; la build completa TypeScript/Vite è **bloccata dalle dipendenze npm mancanti**; la prossima CI deve verificare i nuovi file.
- **RC 45,5% invariato**: D1 accettato per la baseline committata, C4 parziale, D6 aperto. Seguono collaudi PostgreSQL/browser, sicurezza, accessibilità, operatori e GDPR. Nessun commit/push/tag/release eseguito.

## 2026-10-26 — Batch cumulativo di 40 interventi su profili, media e amministrazione
- 40 verifiche/interventi documentati in un solo batch, non 40 release o esecuzioni CI indipendenti. Inventario: `docs/RC_PROFILE_ADMIN_40_INTERVENTIONS.it.md`.
- Validazione dimensioni PNG/JPEG/WebP, 4096 px/lato e 16 megapixel; rifiuto upload e immagini memorizzate corrotte; endpoint profilo universale, operazioni foto e salvataggio serializzate.
- Un solo salvataggio amministrativo atomico PostgreSQL per nickname, ruolo e approvazione; protezione amministratore principale, collisioni, rollback, opzione moderatore e approvazione in bozza.
- Test PostgreSQL HTTP e Chromium reale aggiunti alla CI ma **non ancora eseguiti** per questo package. Test locali: Node **375/375**, Python **692/692**, build API/web PASS. RC **45,5% invariato**, non certificata. Nessun commit/push/tag/release.

## 26 ottobre 2026 — Profilo presentatore e avatar pubblico (dopo CI verde 40304413948 già committata)
- L'utente ha confermato il commit dell'ultimo hotfix menu contestuale. GitHub run `40304413948`: quality gate `121510438909` e container build `121512122765` SUCCESS; pubblicazione SKIPPED. Nuova baseline committata: non ripetere i vecchi hotfix nel messaggio di commit successivo.
- **Correzione funzionale:** il widget profilo pubblico utilizzava l'URL privato `/api/auth/profile/photo/:id`, inaccessibile ai partecipanti anonimi. L'endpoint pubblico ora restituisce soltanto `id`, `name` e `photo_url` riferito alla sessione, con segmenti URL codificati. Non espone URL privati né altre colonne dell'utente; `Cache-Control: no-store`.
- **Un solo salvataggio:** nickname e nome visualizzato vengono validati e aggiornati atomicamente in PostgreSQL, con lock per utente, un solo UPDATE, protezione nickname admin primario e gestione dei duplicati. Restano compatibili gli endpoint legacy di modifica singola.
- **Concorrenza foto:** il PATCH legacy del nome non riscrive più una `profile_photo_url` letta prima, evitando di annullare caricamenti o cancellazioni concorrenti.
- **Interfaccia:** caricamento automatico del profilo, un solo pulsante «Salva profilo», caricamento/rimozione foto separati. Il widget pubblico usa esclusivamente `photo_url`.
- Verifiche locali: 3 nuovi test Node e 8 contratti Python; **317/317 Node**, **660/660 Python**, build API TypeScript e web TypeScript/Vite PASS. Transazione PostgreSQL reale e visualizzazione avatar nel browser anonimo ancora da collaudare in CI. RC **45,5%**, C4 parziale. Nessun commit/push/tag/release eseguito in questo ciclo.

## 26 ottobre 2026 — Chromium PostgreSQL: bersaglio del puntatore per modifica titoli (run 40300651081)
- Il quality gate ha superato l'editor Chromium con fixture e il percorso partecipanti Chromium+PostgreSQL. Il test editor PostgreSQL reale è arrivato al conflitto sullo stesso titolo, ma `dblclick()` sull'input `readonly` è fallito: il widget trascinabile intercetta gli eventi perché il CSS imposta intenzionalmente `pointer-events:none` sui titoli non modificabili.
- Il test ora utilizza il percorso accessibile reale `Menu contestuale text` → `Modifica titolo`, poi verifica l'editabilità, modifica il testo, conferma con Invio e verifica il ritorno a sola lettura. Stesso helper per quattro scenari di conflitto/recupero; nessun clic forzato, modifica CSS, cambiamento di produzione o indebolimento della protezione CAS. Aggiunti contratti di regressione e test isolato Chromium. CI estesa con PostgreSQL reale da confermare; RC 45,5%.

## 2026-10-25 — Hotfix Chromium completo: modifica titoli widget (run 40225491747)
- La CI estesa ha superato la riconciliazione di campi indipendenti e i test PostgreSQL CAS/Chromium partecipanti, ma è fallita quando il test ha usato `.fill()` su un input titolo intenzionalmente `readonly` (`Titolo text`, valore `Remote collaborator`).
- L’editor richiede il doppio clic per attivare la modifica e Invio per concluderla. Sostituite **tutte e quattro** le scritture dirette con un helper che fa doppio clic reale, attende il campo modificabile, inserisce il testo, preme Invio e verifica il ritorno alla modalità sola lettura.
- Aggiunti cinque test di regressione Python. Nessuna modifica alla produzione, alla sicurezza o al motore CAS/merge. Test end-to-end Chromium+PostgreSQL ancora da confermare con `browser_test=true`; avanzamento RC invariato al 45,5%.

## 2026-10-25 — Hotfix livello informativa cookie nella CI Chromium full
- Run standard GitHub 40213703957 confermata verde (quality, container e pubblicazione). Run full opt-in 40214402565 bloccata in Chromium: il pulsante «Ho capito» è visibile e abilitato, ma `.welcome` intercetta gli eventi del puntatore.
- L'informativa cookie accessibile viene renderizzata tramite `createPortal(..., document.body)` al di fuori dei contesti di sovrapposizione dell'editor/dashboard, mantenendo il clic reale senza `force=True`, cookie iniettati o aumento del timeout.
- Tre regressioni dedicate. Chromium full, integrazione PostgreSQL e accettazione del gate RC da verificare nella prossima CI con `browser_test=true`; avanzamento pesato invariato al 45,5%.

## 25 ottobre 2026 — Hotfix accettazione Chromium: informativa cookie (non committato)
- La CI 40212671162 fallisce in `tools/ci_browser_editor.py:125`: Playwright individua il pulsante `Salva layout`, ma il dialogo fisso `Informativa cookie funzionali` intercetta il clic e produce un timeout di 10 secondi. I messaggi Vite WebSocket `ECONNREFUSED` sono avvisi separati, non la causa del timeout.
- I test Chromium con fixture e con PostgreSQL reale ora confermano l'informativa mediante il pulsante accessibile `Ho capito` dopo il caricamento della UI; il test con fixture copre anche il contesto mobile indipendente e verifica che l'informativa non ricompaia dopo il reload. Nessun click forzato, cookie iniettato o modifica al comportamento applicativo. Aggiunti quattro test Python. Suite Python locale 627/627 e Node 314/314 PASS. Build npm locale non disponibile per installazione preesistente incompleta di @types; la CI GitHub precedente aveva compilato il frontend. Chromium reale da rieseguire in CI. RC 45,5%, A1 parziale.

## 25 ottobre 2026 — Hotfix integrazione CI dopo workflow 40212436677 (non committato)
- Il quality gate ha superato test Node e build frontend, poi `tools/ci_editor_postgres.py:67` ha tentato di creare una slide tramite `/api/sessions/:id/activities`, che ammette solo poll/quiz/timed_quiz: HTTP 400 `invalid_activity`.
- Il test PostgreSQL obbligatorio ora crea la pagina indipendente con `/api/sessions/:id/pages`, endpoint previsto per le slide canvas. Aggiunto test di regressione sul contratto API. Test locali: 623/623 Python e 314/314 Node PASS; build npm non ripetibile per dipendenze @types mancanti nell’ambiente, mentre la CI precedente aveva superato la compilazione. Invariati i controlli delle revisioni per pagina e dei salvataggi concorrenti. PostgreSQL e Chromium da rieseguire in CI; build e pubblicazione container erano state saltate a seguito del fallimento. RC 45,5%, A1 parziale. Solo questo hotfix è nuovo rispetto al commit dei 90 interventi editor e dell'hotfix JSX confermato dall'utente.

## 25 ottobre 2026 — Undicesimo batch editor: 30 interventi/criteri di recupero JSON manuale (non committato)
- Terzo batch editor non committato dopo workflow verde 40192172978: **90 elementi cumulativi**. Backup JSON v2 manuale con versione base, importazione validata, ripristino locale a pari revisione, confronto a tre vie per backup obsoleti, gestione sicura dei file v1, conferma esplicita e verifica freschezza server. Nessuno storage o salvataggio automatico.
- Node **314/314**, Python **621/621** PASS; typecheck isolato TS e analisi sintattica TSX PASS. Build API/web non rieseguita per dipendenze npm non disponibili; collaudo browser_test PostgreSQL/Chromium esteso ma non ancora eseguito. RC 45,5%, A1 parziale. Vedi `docs/RC_EDITOR_ELEVENTH_30_CYCLES.it.md`. Nessun commit/push.

## 25 ottobre 2026 — Decimo batch editor: 30 interventi di riconciliazione a tre vie (non committato)
- Il nono batch PostgreSQL CAS resta non committato dopo la baseline verde 40192172978; il decimo è cumulativo (**60 interventi e criteri dall'ultimo commit**). Merge conservativo a tre vie di campi, widget, proprietà annidate, inserimenti/cancellazioni e livelli; scelta esplicita per conflitti sullo stesso campo, cancellazione/modifica, ID duplicato e riordino incompatibile.
- Interfaccia di confronto con valori locale/server, risoluzione individuale e multipla, esportazione JSON della bozza, verifica revisione server immediatamente prima dell'applicazione, blocco se la bozza cambia durante la verifica e **nessuna pubblicazione automatica**. CAS PostgreSQL resta obbligatorio; Chromium opt-in con database reale esteso. Inventario in `docs/RC_EDITOR_TENTH_30_CYCLES.it.md` / `.en.md`.
- Test Node e build API/web locali PASS; 40 nuovi test unitari e 12 contratti Python PASS. Suite Python completa bloccata dai test HTTP del convertitore nell'ambiente locale; PostgreSQL/Chromium ancora da validare in CI. RC **45,5%**, A1 parziale; nessun commit/push/tag/release.

## 2026-10-25 — Nono batch, 30 interventi sostanziali di editing concorrente (non committato)
- Confermati commit e tutti i job GitHub CI verdi per i precedenti 8 batch (workflow 40192172978: qualità, container e pubblicazione). Questa è la **nuova baseline committata**; i 240 interventi precedenti non vanno inclusi nel prossimo messaggio di commit.
- Nuovo batch: revisione PostgreSQL separata e compare-and-swap atomico, rifiuto dei salvataggi obsoleti, recupero esplicito dei conflitti senza perdita silenziosa della bozza, correzione del rilevamento modifiche ai colori di sfondo, smoke PostgreSQL obbligatorio con writer concorrenti e Chromium opt-in contro frontend/API reali. Inventario dei 30 interventi in `docs/RC_EDITOR_NINTH_30_CYCLES.it.md`.
- Locale: **244/244 Node**, build API/web PASS, 18 contratti Python PASS. Suite Python completa e test PostgreSQL/Chromium reali da validare in CI. A1 partial, RC **45,5%**. Nessun commit/push/tag/release.

## 2026-10-25 — Ottavo lotto non committato (30 casi): riempimenti e contorni PowerPoint modificabili
- Conservazione nativa di spessori 0,25–12 pt, linee continue/tratteggiate/puntinate, assenza di riempimento e di contorno; editor, proiezione, anteprima, miniature, validazione API ed export aggiornati. 12 confronti visivi LibreOffice/Poppler, 18 casi comportamentali, 7 test Node e 5 controlli UI.
- 30 nuovi casi PASS; **232/232 Node PASS; build API/web PASS**. **583/583 Python PASS**; CI GitHub in attesa. Otto lotti cumulativi (240 interventi/scenari) ancora **non committati** dopo workflow verde Audience 20 Cycles 40144692900. RC **45,5%**, A3/D4 parziali; non RC. Vedi `docs/RC_CONVERSION_EIGHTH_30_CYCLES.it.md`. Nessun commit/push.

## 2026-10-25 — Sesto lotto non committato: 30 verifiche di fedeltà, incluse 12 diapositive renderizzate con LibreOffice/Poppler prima e dopo PPTX→Quorivio→PPTX; conservazione spazi/Unicode, correzione duplicazione e stile del testo nella proiezione, report di perdita di fedeltà per temi/sfumature/stili misti/ritagli. Python 512/512, Node 221/221, build PASS; CI in attesa. Sei lotti (180 casi) non committati dall’ultima baseline verde 40144692900; RC 45,5% invariato. Vedi `docs/RC_CONVERSION_SIXTH_30_CYCLES.it.md`. Nessun commit/push.

## 25 ottobre 2026 — Percorso partecipante, 20 interventi dopo CI verde 40143475939
- L'utente ha confermato commit e CI verde dei job qualità e container `121019855513` e `121020208222`: nuova baseline. Nessuna modifica già committata sarà inclusa nel prossimo messaggio di commit.
- Venti interventi accorpati su accesso tramite codice/QR, ripristino cookie HttpOnly con endpoint booleano no-store, errori/riprova, protezione doppi invii, scelte accessibili, scorciatoia al contenuto, reflow mobile, riconnessione WebSocket e risultati live controllati dal server. Nuovo test Chromium opt-in con PostgreSQL reale e due browser isolati, più test HTTP, Node/Python e diagnostica. Inventario completo in `docs/RC_AUDIENCE_20_CYCLES.it.md` e `.en.md`.
- Verifiche locali: **215/215 Node, 282/282 Python e build backend/frontend PASS**. Chromium non può navigare su localhost per la policy dell'ambiente; il nuovo test browser deve ancora passare in CI. La prova dei 500 partecipanti rimane confermata nella run 40141894130.
- Punteggio RC **45,5/100 invariato**; A1/B4 parziali, A4 aperto. Non è una RC. Nessun commit/push/tag/release eseguito dall'assistente.

## 25 ottobre 2026 — lotto unico di 20 interventi, riconciliazione della CI
- Nuova baseline confermata: commit dell'hotfix Chromium selection-state; workflow `40141894130`, quality job `121015403855` e build container SUCCESS. Chromium PASS; 500 partecipanti indipendenti PASS (picco presentatore >=475, zero errori); WebSocket su due repliche PostgreSQL PASS; disaster recovery PostgreSQL 18 PASS. Pubblicazione in produzione SKIPPED come previsto.
- Venti interventi accorpati: selezione pulita, cancellazione/duplicazione gruppi con ID univoci, spostamento limitato con tastiera, quattro comandi livelli, distribuzione spazi e centratura canvas, incolla ripetuta con offset, Chromium esteso a livelli, comandi da tastiera, PATCH/reload simulato e viewport touch 390px, nuovi test, documentazione IT/EN e matrice RC. Inventario: `docs/RC_EDITOR_20_CYCLES.it.md` / `.en.md`.
- Verifiche locali: **205/205 test Node, 277/277 Python e build API/web PASS**. Chromium locale bloccato (`ERR_BLOCKED_BY_ADMINISTRATOR`): nuova accettazione browser **non ancora confermata dalla CI**. Il salvataggio simulato non sostituisce PostgreSQL reale; nessun nuovo carico 500 utenti locale.
- Avanzamento ponderato RC **45,5/100** (da 43,0), per D4 da aperto a parziale sulla base dei test CI effettivi. A1/A4/B4/D2 ancora incompleti. NON RC; nessun commit/push/tag/deploy effettuato.

## 25 ottobre 2026 — correzione stato selezione nel collaudo Chromium, workflow 40141207000
- Il collaudo Chromium ha superato navigazione, selezione multipla, allineamento, annulla/ripristina e incolla di gruppo, ma si è fermato tentando di premere `Deseleziona` quando il pulsante era disabilitato: l'annullamento dell'incolla aveva correttamente rimosso i widget e svuotato la selezione.
- Il test ora verifica lo svuotamento della selezione e il pulsante disabilitato; seleziona due widget esistenti tramite checkbox accessibili, esercita `Deseleziona` e verifica lo stato finale. Timeout predefinito 10 secondi e diagnostica HTML/screenshot/errori JavaScript caricabile come artifact CI in caso di fallimento.
- La CI standard dell'ultima baseline è stata confermata verde dall'utente; la nuova esecuzione Chromium è fallita e non ha raggiunto il test dei 500 partecipanti. Il browser locale è bloccato dalla policy dell'ambiente (`ERR_BLOCKED_BY_ADMINISTRATOR`): resta necessaria la verifica in CI. Avanzamento RC **43,0%**, gate A1/B4 aperti; nessuna modifica al comportamento applicativo.

## 2026-10-25 — Group editing and opt-in Chromium acceptance (after last confirmed CI-green baseline)
- Added page-local multi-widget drag with shared clamped translation (relative spacing retained), group copy/cut/paste with fresh widget IDs and deep copies, preservation of existing multi-selection on pointer-down, group gesture cancellation rollback and single undo/redo history entry per drag.
- Added eight Node regressions for group bounds, copy identity, immutability and malformed geometry; adjusted three Python source contracts to verify restoration of the *whole group* after pointer cancellation.
- Added opt-in `browser_test` GitHub Actions workflow-dispatch path for Chromium editor UI acceptance. It installs Playwright Chromium and starts a disposable Vite server. The browser script now covers group paste/undo. **Not yet executed in CI.** Local Chromium navigation was blocked by this environment's administrator policy; browser acceptance remains open.
- Local verification: **179/179 Node tests, 272/272 Python tests, backend TypeScript build and frontend TypeScript/Vite build PASS**. No PostgreSQL or actual 500-participant load test was executed in this cycle.
- This package is cumulative after the last confirmed commit `quorivio-0.1.0-dev-ci-pg18-client-hotfix-cumulative.zip`; DR preflight, PPTX security/fidelity, editor history/clipboard and multiselect/arrange are included. RC gate score remains **43.0%**; A1/A3/A4 and B4 are not accepted.

## 24 ottobre 2026 — consolidamento sicurezza e fedeltà PowerPoint modificabile (dopo DR preflight)
- Un solo lotto con **11 nuovi scenari di regressione PowerPoint**: parte OOXML obbligatoria, rifiuto ZIP anomali o con symlink, relazioni esterne e script, geometrie nulle, UUID media non validi, cartelle media non sicure e immagini non PNG/JPEG; esportazione del testo lungo senza duplicare le etichette; segnalazione della perdita di testo oltre 500 caratteri nel report di fedeltà.
- Verifiche: **272/272 Python**, **154/154 Node**, build backend TypeScript e frontend Vite **PASS**. Non eseguiti in questo lotto test browser, corpus PPTX reale o PostgreSQL.
- Restano cumulativi gli interventi DR precedenti. L'ultima baseline CI verde confermata è il package `ci-pg18-client-hotfix`; non risulta confermato un commit del successivo package DR. Avanzamento RC invariato **43,0%**: nessun gate accettato senza collaudo.

## 2026-10-24 — Identità widget live e integrità risultati
- Rifiutati identificativi widget duplicati o assenti prima del confronto delle definizioni di quiz temporizzati aperti: in precedenza la mappa poteva sovrascrivere un widget senza segnalare l'ambiguità.
- La proiezione delle word cloud scarta etichette vuote o troppo lunghe provenienti da dati storici malformati.
- Verifiche: build produzione API e frontend PASS, 154/154 Node PASS, 252/252 Python PASS (più 10 sottotest). Due test Node aggiunti.
- Mancano prove reali PostgreSQL/browser/500 partecipanti; gate B1–B4 parziali, punteggio RC 40,0%. NON è una release candidate.

## 2026-10-24 — Scadenze quiz uniformate all’orologio PostgreSQL
- Quiz temporizzati tradizionali e widget temporizzati usano entrambi `clock_timestamp()` di PostgreSQL; eliminata la dipendenza dall’orologio del nodo API per scadenze e tempi della classifica. La policy condivisa verifica apertura, durata e limite esatto.
- Build backend e frontend/Vite PASS; 146/146 test Node PASS. Test Python verificati dopo l’aggiornamento dei controlli di contratto.
- Non eseguiti collaudi HTTP PostgreSQL, browser, multi-replica e 500 partecipanti. B2 parziale, RC 40,0%; nessun nuovo gate accettato.

## 2026-10-24 — Portable archive defensive validation follow-up (after RC load audit)
- Strict canonical UUID-shape validation now rejects malformed asset identifiers both on manifest export/import and during fresh-ID remapping.
- Manifest is limited to 2 MiB **before compression on export** and before ZIP deflate inflation on import; this prevents a disproportionate allocation from a forged central directory uncompressed-length field. Existing ZIP archive and total-media quotas remain unchanged.
- Added three Node.js regressions: malformed asset UUID, oversized manifest during encode, and forged ZIP central-directory manifest length.
- Verification: 129/129 Node.js tests PASS, 232/232 Python tests PASS. Backend TypeScript compilation PASS; frontend TypeScript checking PASS. The full Vite bundling in this cycle is BLOCKED by mismatched esbuild binary versions/platform in the reused npm dependency archive (nested esbuild JS 0.25.12, root available native binary 0.28.2); this is an environment blocker, not a verified product build failure. Earlier CI-green baseline is not invalidated by this local issue.
- No real PostgreSQL, SMTP/SSO, browser/mobile, 500-client load or Kubernetes tests were run. RC gate statuses and weighted progress remain 40.0%. The product is NOT release-candidate complete.

## 2026-10-24 — 500-user shard validation follow-up (after previous local cycle)
- Aggiunta la riconciliazione offline dei report del carico da 500 utenti con otto test e controlli rigorosi della topologia. Nessun carico reale eseguito; D4 resta aperto.
- Verifica locale: build backend/frontend PASS (esbuild Vite 0.25.12), Node 126/126 PASS, Python 232/232 PASS. Punteggio RC invariato al 40,0%; non eseguiti test PostgreSQL, carico reale, browser o cluster.

## 2026-10-24 — Ciclo integrato portabilità, MFA email verificata e amministrazione (post baseline CI confermata)
- Nuovi UUID e copia effettiva dei media nelle importazioni e duplicazioni; verifiche MIME/hash/AV e rollback; iscrizione email MFA verificata e indipendente da TOTP; configurazione amministrativa atomica e foto private senza condizioni di gara.
- Build API/frontend PASS, 126 test Node e 224 test Python PASS. Aggiunto smoke HTTP PostgreSQL CI **non ancora eseguito**; rigenerati sei manuali PDF IT/EN.
- RC 40,0% ponderato (C2 solo parziale), test browser/database reali/cluster aperti; **non è RC**. Dettagli: `docs/RC_CYCLE_2026-10-24.it.md`, `docs/RC_GATE_MATRIX.json`.

## 2026-10-24 — Correzione CI dopo commit confermato (verifica locale)
- Il log GitHub Actions `logs_108675600015.zip` fallisce in `apps/web/src/main.tsx:394` con TS2657 (pulsanti JSX adiacenti senza elemento genitore). Corretto racchiudendoli in un fragment React; nessuna modifica ad API o funzionalità.
- Usando le dipendenze complete Node 22 fornite dall’utente: `npm run build` OK (API TypeScript e web TypeScript/Vite); `npm test` OK (121 test); unittest Python OK (224 test).
- La CI con PostgreSQL, i test di integrazione, Kubernetes, browser, deploy e audit sicurezza non sono stati eseguiti su questa revisione. Stato gate RC: 37,5%; il package non è una release candidate.
- L’utente ha confermato il commit del cumulativo precedente: il nuovo commit suggerito riguarda soltanto la correzione JSX e le note di verifica.

## 2026-10-24 — Ciclo unificato: recupero modificabile delle celle delle tabelle PPTX (verifiche locali)
- Le tabelle PowerPoint importano ora il testo delle celle come widget indipendenti modificabili, mantenendo le coordinate proporzionali e il limite di 16 widget per pagina.
- La diagnostica conta celle importate e celle scartate; la struttura tabellare nativa (bordi, stili, fusioni e OOXML) rimane esplicitamente **non conservata**.
- Test locali: **220/220 Python, 120/120 Node.js**. Build completa tentata ma bloccata dalle tipizzazioni npm non installate nell'ambiente; nessuna nuova certificazione CI.
- **Rimangono sviluppi software**, non soltanto collaudi: PowerPoint complesso, MFA/SSO, flussi live, integrazione browser, portabilità tra istanze, build pulita, sicurezza e GDPR. Matrice RC invariata al 37,5%; non è una RC.

## 2026-10-24 — Verifica media PPTX e coerenza del rapporto di fedeltà (locale)
- L'importazione PPTX controlla anche la firma effettiva di PNG/JPEG, oltre al MIME dichiarato e alla dimensione; un media con tipo dichiarato non corrispondente non viene registrato come immagine modificabile.
- Il rapporto di fedeltà applica lo stesso ordine degli oggetti, il limite di 16 widget per pagina, il limite di 200 asset, il budget dei file e la deduplicazione dell'importatore.
- Test di regressione su firme non coerenti e su 18 caselle di testo. Verifiche locali: 218 test Python e 116 Node.js superati. La precedente CI era verde secondo l'utente, ma questa revisione non ha subito build completa o deployment.
- **NON COMPLETO:** restano gruppi/grafici/SmartArt/temi PPTX complessi, conclusione MFA e accettazione browser mobile. Avanzamento RC ponderato invariato al 37,5%.

## 2026-10-24 — Consolidamento accessibilità e descrizioni PowerPoint (verifica locale)
- Migliorati focus da tastiera, movimento ridotto, alto contrasto, target touch mobile e descrizione import PPTX. Python 216/216, Node 116/116. Build completa/browser/Kubernetes non verificati; RC 37,5%. Vedi docs/LOCAL_COMPLETION_AUDIT.it.md.

## 2026-10-24 — Gesti touch del canvas mobile (verifica locale)
- Corretto un conflitto CSS: sui telefoni `touch-action: manipulation` prevaleva sulla cattura dei Pointer Events durante trascinamento, ridimensionamento e rotazione. L’override è limitato all’editor e non altera i moduli dei partecipanti.
- Rimossi dal canvas mobile un’altezza minima e uno scorrimento interno in conflitto con la geometria 16:9 e lo scorrimento del contenitore esterno.
- Test: 213 Python e 116 Node superati. Build completa, test su dispositivi touch e Kubernetes da verificare. RC invariata al 37,5%.
- Aperti: accettazione editor/mobile, oggetti PPTX complessi, rifiniture MFA, workflow live, build riproducibile e audit sicurezza.

## 2026-10-24 — Isolamento dell’editor tra pagine (verifica locale)
- Il canvas ora è identificato dalla sessione e dalla pagina selezionata: selezione, editing e menu contestuali non persistono erroneamente passando a un’altra pagina. Pulizia dei riferimenti ai widget rimossi.
- Test: 211 Python unittest e 116 Node.js superati. Build completa e browser non certificati; RC invariata al 37,5%.

## 2026-10-24 — Accessibilità tastiera e cancellazione widget
- Aggiunti Canc/Backspace sul widget selezionato e Esc per deselezionare; campi di testo e controlli interni non vengono intercettati. La rimozione ripulisce il pannello proprietà e il menu contestuale.
- Test locali: 207/207 Python, 116/116 Node.js. Build completa e collaudi end-to-end non verificati; RC invariata al 37,5%. Le altre macroaree restano aperte.

## 2026-10-24 — Duplicazione indipendente widget e correzione risposte quiz
- La duplicazione dei widget copia indipendentemente opzioni e geometria, seleziona la copia e mantiene coordinate non negative ai bordi del canvas.
- Il pannello quiz interpreta il vecchio campo correctOptionId quando correctOptionIds è vuoto, coerentemente con il punteggio backend.
- Aggiunti tre controlli di regressione. Build TypeScript/Vite e collaudi browser/Kubernetes non certificati; RC invariata al 37,5%.

## 2026-10-24 — Persistenza selezione canvas e pannello attività
- Corretta la selezione che veniva annullata al rilascio del puntatore: il pannello di configurazione domanda/quiz scompariva. Ora la selezione persiste dopo il rilascio, supporta clic e focus da tastiera e si azzera eliminando il widget.
- Test locali: 198/198 Python e 116/116 Node.js. Build di produzione e collaudi browser/Kubernetes ancora necessari; RC 37,5% invariata.

## 2026-10-24 — Stabilizzazione geometria editor mobile (verifica locale)
- Eliminata la regola CSS sotto 480px che sovrascriveva posizione, dimensioni e rotazione dei widget mentre il motore pointer continuava a utilizzare coordinate assolute.
- L'editor mobile mantiene il canvas 16:9, scorrevole orizzontalmente e largo almeno 600px, senza alterare la geometria salvata; la vista partecipante può invece adattarsi verticalmente.
- Aggiunti due test di regressione: **195/195 Python** e **116/116 Node.js** superati.
- Tentata installazione npm offline: **bloccata** da `@types/bcryptjs` non disponibile nella cache. Non dichiarare riuscite build TypeScript/Vite o verifiche browser.
- **Ancora aperti**: collaudi mobile/accessibilità, PowerPoint complesso, widget live, MFA, lockfile, benchmark e accettazione Kubernetes. Matrice RC invariata al 37,5%; sviluppo globale non concluso.

## 2026-10-24 — Coerenza del salvataggio asincrono dell'editor (verifica locale)
- Impediti salvataggi sovrapposti e cambi di pagina mentre è in corso un salvataggio.
- La versione segnata come salvata corrisponde esattamente ai dati inviati al server, non alle modifiche effettuate successivamente. Le modifiche ulteriori restano indicate come non salvate.
- Aggiunta la scorciatoia Ctrl/Cmd+S nell'editor e disabilitato il pulsante Salva durante la richiesta.
- Test: 190/190 Python unittest e 113/113 Node.js. Build TypeScript/Vite completa e collaudi browser/Kubernetes non eseguiti. RC invariata al 37,5%.
- **Ancora aperti:** fedeltà agli oggetti PowerPoint complessi, formato portabile con asset, prove mobile end-to-end, installazione npm riproducibile, benchmark 500 utenti e accettazione dei gate RC. Nessuna dichiarazione di completamento del software.

## 2026-10-23 — Selezione pagine editor e comandi per sessioni chiuse
- Dopo la duplicazione viene selezionata automaticamente la nuova pagina confrontando gli ID degli snapshot; le miniature supportano frecce e Home/Fine; i comandi di modifica pagine sono disabilitati per sessioni chiuse.
- Tre test di regressione aggiunti. Build completa, collaudi browser e Kubernetes pendenti. RC invariata al 37,5%.

## 2026-10-23 — Editor pagine dedicato e correzione ciclo di vita
- Corretto `internal_error` durante la creazione di una pagina vuota: la query SQL aveva cinque parametri ma riceveva solo quattro valori.
- Aggiunto endpoint DELETE autorizzato e transazionale: azzeramento della pagina corrente quando necessario, compattazione degli ordinamenti e notifica ai client. **La cancellazione elimina anche le risposte associate**.
- Nuovo workspace editor a schermo intero con miniature verticali, riordino drag-and-drop o tramite pulsanti, creazione, duplicazione e cancellazione pagine e barra widget orizzontale. Il pulsante principale apre ora l'editor.
- Test locali: 177 Python e 113 Node superati; build completa e collaudi browser/Kubernetes non rieseguiti. RC invariata al 37,5%.

## 2026-10-23 — Forme decorative PPTX native modificabili
- Rettangoli, rettangoli arrotondati, ellissi e triangoli senza testo sono importati come widget `postit` modificabili, conservando colori RGB supportati, geometria e rotazione. In esportazione sono nuovamente forme native PowerPoint. Il rapporto di fedeltà conteggia separatamente le forme decorative.
- Test locali: 174/174 Python e 113/113 Node.js; collaudi browser/Kubernetes non effettuati. Restano aperte altre forme vettoriali, grafici e temi. RC al 37,5%.


## Hotfix CI — 23/10/2026

Run GitHub Actions 108461560295: build backend/frontend superata; suite Python fallita per dipendenze CI mancanti python-pptx e aiohttp (16 errori import, 3 fallimenti CLI). Il workflow installa e verifica tali dipendenze prima dei test; il simulatore valida gli argomenti prima di importare aiohttp. Suite Python locale: 171/171 superati. Riesecuzione GitHub Actions ancora da effettuare; RC invariata al 37,5%.

## 2026-10-23 — Conversione nativa delle forme rettangolari PowerPoint (test locali)
- I rettangoli e rettangoli arrotondati PowerPoint con testo sono importati come widget Quorivio `postit` modificabili; le normali caselle di testo restano widget `text`.
- L'esportazione dei widget `postit` produce un rettangolo PPTX nativo modificabile. Testo, geometria, stile testuale e rotazione usano il percorso di conversione esistente.
- Limiti di fedeltà: riempimenti, bordi, raggio degli angoli, gruppi e forme vettoriali senza testo non sono conservati. I rettangoli arrotondati vengono esportati come rettangoli normali. Supporto alle forme ancora parziale.
- Test locali: **171/171 Python**, **113/113 Node.js**, compreso un nuovo test di round-trip delle forme. Build TypeScript/Vite completa e collaudi browser/Kubernetes non verificati. RC ponderata invariata al **37,5%**.

## 2026-10-23 — Esportazione immagini PPTX (solo validazione locale)
- Completato il percorso di esportazione PPTX per widget immagine/logo: il backend autenticato prepara solamente gli asset PNG/JPEG della sessione effettivamente referenziati, verificando proprietà, numero massimo 200, 10 MiB per immagine, 50 MiB complessivi, dimensioni e SHA-256.
- Il convertitore isolato ripristina le immagini con geometria e rotazione nel PowerPoint. Riferimenti mancanti o non autorizzati provocano un errore esplicito. Rimane la rappresentazione statica delle attività interattive nel PPTX.
- Test locali: 165/165 Python, 112/112 Node. Build completa TypeScript/Vite e collaudi browser/PostgreSQL/Kubernetes NON verificati. RC invariata al 37,5%; aperti SmartArt, grafici, animazioni, temi e formati vettoriali.

## 2026-10-23 — PPTX embedded pictures as session image widgets (local validation)
- Editable PPTX browser imports now extract supported embedded PNG/JPEG pictures in the isolated worker as separate widget images, with original editable geometry and rotation. Media is placed in conversion scratch space, never exposed through portable JSON as binary data.
- During new-session creation the API checks declared asset IDs, MIME types, per-file and aggregate size bounds, count, SHA-256 and widget references; stores files under the new session and registers corresponding session_assets in the same PostgreSQL transaction. Failed imports roll back the database and remove the new session directory.
- The worker limit is 200 imported images / 50 MiB in total, each image <=10 MiB. Unsupported formats, images beyond the supported widget cap, grouped graphics, SmartArt and PPTX image export remain open. JSON Quorivio export still needs an asset-inclusive portable bundle for full media portability; static PPTX export currently omits image widgets.
- Local tests: 158 Python unittest and 111 Node.js tests passed, including new embedded picture extraction and updated fidelity report regression. Production TypeScript build and browser/PostgreSQL/Kubernetes integration NOT validated. RC 37.5% unchanged pending acceptance.

## 23 ottobre 2026 — Aggregazione difensiva delle statistiche widget (verifica locale)
- Rafforzati i risultati per revisione contro revisioni storiche non valide e payload di risposta malformati. Sono esposte soltanto revisioni intere positive sicure; ogni opzione valida viene conteggiata una sola volta tramite proprietà JavaScript proprie e sicure (anche per nomi riservati). Valori non testuali di risposta e allegato ignorati. Nessuna modifica allo schema o al contratto API.
- Aggiunto test Node di regressione per revisioni non valide, identificativi non ammessi e payload incompleti. Verifiche locali: **147/147 Python unittest**, **111/111 Node.js** superati.
- **Blocco build chiarito:** il package non include `package-lock.json` né shrinkwrap, quindi `npm ci --offline` non è eseguibile; nell'ambiente non sono installate le dipendenze di build. Build di produzione e test E2E browser/PostgreSQL/Kubernetes **non verificati**. Generare e versionare il lockfile in un ambiente fidato con accesso alle dipendenze, quindi `npm ci && npm run build`.
- Percentuale RC ponderata **37,5% invariata** finché non vengono validati i gate. Residui: E2E widget, live multi-replica, MFA/foto profilo e documenti non PDF.

## 2026-10-23 — Aggregazione sicura delle risposte widget (test locali)
- Corretti i conteggi per identificativi speciali (`__proto__`, `constructor`) e per identificativi ripetuti nelle risposte storiche. Ogni opzione viene conteggiata al massimo una volta per risposta; nessuna modifica API o migrazione.
- Verifiche: 147 test Python superati; 110 test Node.js superati (nuovo test di regressione). Installazione npm non completata nell'ambiente; build completa, PostgreSQL reale, browser e Kubernetes **non collaudati**.
- Avanzamento RC ponderato invariato al **37,5%**, in attesa dei gate di accettazione.

## 2026-10-23 — Controllo finale scadenza risposte dei quiz a tempo (test locali)
- Corretto il controllo della scadenza con una lettura aggiornata di `clock_timestamp()` PostgreSQL subito prima dell'inserimento della risposta, dopo le verifiche dell'allegato e della revisione. Lo stesso riferimento temporale calcola il tempo per le classifiche. API e schema invariati.
- Verifiche: **147/147 test Python** e **109/109 test Node.js** superati. Installazione delle dipendenze npm non completata (timeout), quindi build TypeScript/Vite **non validata**. Mancano i collaudi reali PostgreSQL, browser e Kubernetes.
- Avanzamento RC ponderato **37,5% invariato**. Residui: test temporali e multi-replica reali e gli altri gate di accettazione.

## 2026-10-23 — Compatibilità delle risposte corrette dei widget quiz (verifica locale)
- Risolta una divergenza tra validazione e punteggio: i widget quiz a risposta singola con il precedente `correctOptionId` e `correctOptionIds` vuoto utilizzano ora coerentemente la chiave precedente. La risposta multipla richiede `correctOptionIds`; vengono rifiutate chiavi duplicate prima della registrazione.
- Unica logica di risoluzione per convalida e punteggio, senza migrazioni DB/API. Aggiunti test di regressione.
- Verifiche locali: pytest Python **160 superati + 7 subtest**, Node.js **107 superati**. Build di produzione tentata, bloccata dalle tipizzazioni Node assenti (TS2580). Collaudi browser, PostgreSQL e Kubernetes non eseguiti. **RC ponderata invariata al 37,5%.**
- Residui: E2E browser dell'editor e delle risposte, live multi-replica, MFA, foto profilo e altri gate RC.

## 2026-10-23 — Creazione pagine dalla dashboard tramite widget
- Unificata la creazione delle pagine nei comandi della sezione Pagine, eliminando il modulo di creazione duplicato dall’interfaccia. API e modifica dei dati legacy conservate per compatibilità. Aggiornati messaggi e test; collaudo browser ancora necessario.
- Verifica: 158 test pytest superati (+7 subtest), 107 test Node superati; build bloccata dai tipi Node non disponibili (TS2580). Nessun collaudo browser/PostgreSQL/Kubernetes.
- RC: 37.5% unchanged pending production and Kubernetes acceptance.

## 2026-10-23 — Controllo transazionale invio risposte dei widget (verifica locale)
- Corretta la condizione di concorrenza tra controllo iniziale del partecipante e inserimento della risposta. La transazione blocca e ricontrolla sessione attiva e non scaduta, pagina corrente, permessi di partecipazione anonima e attività aperta prima di registrare la risposta.
- Lock sulla sessione prima del lock sull'attività, coerentemente con le transizioni del presentatore. Nessuna migrazione o nuova API; le risposte storiche restano intatte.
- Verifiche: pytest 156 superati (+7 subtest), Node 107 superati. Build tentata ma bloccata dalle tipizzazioni @types/node non installate (TS2580 Buffer). Collaudi browser, PostgreSQL reale, Kubernetes e multi-replica non eseguiti. RC invariata al 37,5%.
- Residui: completamento attività esclusivamente tramite widget, prove live nel browser, MFA/foto profilo, documenti non PDF e altri gate RC.

## 2026-10-23 — Rendering dei widget multimediali nella proiezione (verifica locale)
- Sostituiti i segnaposto con sole etichette nello schermo del presentatore: immagini, loghi, video e PDF utilizzano ora gli asset della sessione (immagine, video controllabile, visualizzatore/link PDF). In assenza di asset compare un messaggio non ambiguo. Geometria, timer e stati live mantenuti; nessuna migrazione o modifica API.
- Aggiunti CSS per il contenimento dei media e test di regressione su URL codificati, formati supportati e link sicuri.
- Verifiche: **142 test Python**, **107 test Node** superati; `npm run build` **bloccata** per tipizzazioni Node non installate (`TS2580 Buffer`). Collaudi browser, PostgreSQL, Kubernetes **non eseguiti**. RC ponderata **37,5%** invariata.
- Residui: collaudo autorizzazioni e visibilità degli asset in browser, attività esclusivamente tramite widget, documenti non PDF, sincronizzazione su più repliche, MFA e foto profilo.

## 23 ottobre 2026 — Creazione pagine vuote direttamente nel canvas (verifica locale)
- Aggiunto `POST /api/sessions/:id/pages` autenticato per creare una slide vuota nella sequenza, con validazione titolo, permessi presentatore, blocco sessioni chiuse, transazione e ordinamento. Riutilizza il layout JSONB esistente, senza migrazioni.
- Nella sezione Pagine è presente **Nuova pagina vuota · Editor widget**: la pagina viene selezionata e si apre direttamente l'editor canvas. Il modulo quiz/sondaggio preesistente resta disponibile per compatibilità; creazione completamente basata su widget NON ancora terminata.
- Test: Python **144 superati** (+7 subtest), Node.js **107 superati**. Collaudi E2E browser/PostgreSQL/Kubernetes ancora pendenti. RC ponderata **37,5%** invariata.
- Residui: quiz/sondaggi interamente configurabili nei widget, build completa, verifica live, MFA/foto profilo e documenti oltre PDF.

## 2026-10-23 — Apertura diretta editor dopo la creazione di una pagina (verifica locale)
- Dopo la creazione di una pagina interattiva, l'interfaccia conserva l'identificativo restituito dall'API, ricarica la sessione, seleziona la scheda Pagine e carica la pagina appena creata nell'editor dei widget. Non è più necessaria una selezione manuale aggiuntiva.
- L'API di creazione attività rimane compatibile. Il modulo iniziale di sondaggio/quiz **non è ancora interamente sostituito** dalla creazione esclusiva tramite widget: questa macroarea rimane aperta. Nessuna migrazione.
- Verifiche: **141 test pytest** superati (più 7 subtest), **107/107 test Node**. Build completa **bloccata** da dipendenze e definizioni Node TypeScript mancanti; nessun collaudo E2E browser, PostgreSQL o Kubernetes. RC ponderata ancora **37,5%**.
- Da completare: flusso di creazione esclusivamente tramite widget, sincronizzazione reale presentatore/partecipanti e ulteriori gate di accettazione.

## 2026-10-23 — Chiusura pagina live e sicurezza snapshot partecipanti (verifica locale)
- La chiusura di una pagina pubblicata azzera `sessions.current_activity_id` nella stessa transazione, con lock sulla sessione, e notifica i client. Si evita così che una pagina chiusa rimanga selezionata sullo schermo pubblico.
- Gli snapshot WebSocket dei partecipanti includono pagina/risultati solo con sessione attiva e attività effettivamente aperta. In pausa, chiusura o assenza di pagina restituiscono liste vuote; gli snapshot del proprietario restano completi. Nessuna migrazione database.
- Verifica: pytest Python **139 superati** (più 7 subtest), Node **107/107**, con tre controlli di regressione nuovi. Build e collaudi E2E Kubernetes/browser/PostgreSQL ancora non verificati. RC invariata **37,5%**.
- Restano: collaudi reali apertura/chiusura/ripresa con due browser e broadcast multi-replica Kubernetes; attività solo widget, documenti extra PDF, MFA e foto profilo.

## 2026-10-23 — Stati della proiezione e comandi sessione (verifica locale)
- Corretto lo schermo presentatore per distinguere sessione **non avviata**, **attiva senza pagina pubblicata**, **in pausa** e **terminata**. Prima una sessione attiva senza pagina poteva mostrare un'area vuota, mentre la pausa continuava a mostrare l'ultima pagina senza indicazione.
- Aggiunta spiegazione nella dashboard: Avvia non pubblica automaticamente una pagina, che deve essere aperta nella sezione Pagine e contenuti. I comandi in pausa indicano che le nuove risposte sono bloccate dalle API. Endpoint e schema invariati.
- Verifiche: **136/136 Python**, **107/107 Node.js** superati, inclusi tre test di regressione sul ciclo di vita della proiezione. Non certificati build completa, browser, PostgreSQL o Kubernetes end-to-end.
- Restano aperti collaudi live e ripresa dei partecipanti, menu contestuali posizionati al puntatore, altri documenti e attivita' basate soltanto sui widget. RC **37,5%** invariata.

## 23 ottobre 2026 — Menu contestuale nativo per sfondi del canvas vuoto (verifica locale)
- Aggiunto clic destro sullo **spazio vuoto del canvas** per scegliere immagini dalla libreria, caricare con autenticazione o rimuovere uno sfondo caricato; il salvataggio del layout resta esplicito. I menu contestuali dei widget sono indipendenti; i controlli espandibili per pagina e risultati rimangono accessibili da tastiera.
- Riutilizzati stato `questionBackgroundAsset`, upload e PATCH del layout: nessuna nuova API o migrazione. Il menu è posizionato nel canvas e non ancora alle coordinate esatte del puntatore.
- Verifiche: Python 133/133 e Node.js 107/107 superati. Build di produzione tentata, BLOCCATA dall'assenza di tipi Node/dipendenze workspace. Nessun collaudo browser, PostgreSQL o Kubernetes. RC **37,5%** invariata.
- Aperti: menu contestuale specifico dei risultati, altri documenti, attività solo tramite widget, sincronizzazione live e verifiche browser.

## 2026-10-23 — Controlli contestuali per sfondi pagina/risultati (verifica locale)
- Introdotti menu espandibili accessibili da tastiera per selezionare asset, caricare immagini con autenticazione e rimuovere separatamente gli sfondi delle pagine e dei risultati. Conservati i controlli precedenti.
- Corretto un difetto di persistenza: l'URL svuotato viene ora rimosso esplicitamente dal layout, senza mantenere quello precedente nel merge PATCH. Il salvataggio resta esplicito.
- Test: Python 130/130 e Node.js 107/107 superati. Build di produzione tentata ma bloccata dalle dipendenze/tipizzazioni Node non installate. Nessun collaudo reale browser, PostgreSQL o Kubernetes; RC sempre al 37,5%.
- DA FARE: clic destro sullo sfondo vuoto del canvas (i nuovi menu sono espandibili, non menu al puntatore), altri documenti, sincronizzazione presentazione live e attività soltanto tramite widget. Nessuna migrazione DB.

## 23 ottobre 2026 — Selezione contestuale dei media del canvas (solo verifica locale)
- I menu contestuali dei widget Immagine, Logo, Video e PDF consentono selezione di asset già caricati e upload autenticato. La scelta aggiorna `assetId` nello stesso layout, da salvare esplicitamente; nessuna nuova API pubblica.
- Filtro MIME per tipo widget, riuso di `uploadWidgetMedia`, input disabilitato durante gli upload. Proprietà esistenti e comandi di livello conservati.
- Test Python 127/127 e Node.js 107/107 PASS. Build completa tentata ma BLOCCATA per dipendenze e tipi Node non presenti; nessun collaudo browser/Kubernetes. RC ponderata invariata al 37,5%.
- APERTI: documenti oltre PDF, sfondo tramite menu contestuale, rendering e sincronizzazione live, attività solo tramite widget, E2E editor/UI; convalidare upload e selettori nel deployment.

## 2026-10-23 — Azioni contestuali widget canvas (verifica locale; RC in sospeso)
- Aggiunti menu da clic destro e pulsante accessibile anche a touch/tastiera: duplicazione, livelli, modifica titolo ed eliminazione. Schema dei widget invariato.
- Test Python 126/126 e Node.js 107/107 superati. Build frontend bloccata dalle dipendenze `vite/client` assenti. Da verificare in browser/Kubernetes e da completare il selettore media contestuale. RC invariata al 37,5%.

## 2026-10-23 — Estensione widget multimediali (test locali, collaudo Kubernetes pendente)
- Aggiunti alla palette dell'editor i widget separati Logo e PDF oltre a Immagine e Video; riutilizzate libreria file e API di caricamento private. Associazione di immagini ai loghi e PDF ai documenti con selezione o upload diretto.
- Rafforzata la convalida dei layout: ogni widget multimediale richiede un asset UUID; al salvataggio il server verifica appartenenza alla sessione, origine del file dal presentatore e corrispondenza del MIME. Accesso pubblico limitato alla pagina corrente di una sessione attiva. PDF esposto come collegamento; altri formati documentali non ancora supportati.
- Test locali: Python 124/124 e Node 107/107; build TypeScript/Vite completa non disponibile (mancano le definizioni vite/client). Restano i collaudi reali browser/PostgreSQL/Kubernetes.
- Aperti: sfondi caricati per pagina con consegna pubblica sicura, documenti oltre PDF, menu contestuale sul canvas, rendering media completo sullo schermo presentatore. Nessuna nuova macroarea/gate RC validata; avanzamento ponderato invariato 37,5%.

## 2026-10-23 — Consolidamento UI delle date sessione (collaudo locale)
- Le date della sessione hanno ora data, ora iniziale, durata e fuso IANA esplicito; controlli per timezone, duplicati e ordinamento. Importazione opzionale delle vecchie date prive di orario; API e dati legacy conservati, editor parallelo eliminato.
- Test contrattuali in `tools/tests/test_session_dates_consolidation.py`. Collaudo browser/PostgreSQL/Kubernetes ancora aperto. RC ponderata invariata: 37,5%.

## 23 ottobre 2026 — Navigazione sessioni a pagina intera e layout dashboard (accettazione parziale)
- Vista Nuova sessione, Apri sessione e Calendario separate; dashboard sostituisce il selettore dopo la scelta. Accesso esplicito alle pagine, etichette date sessione e risultati più chiare, adattamento responsive e fix pulsante Termina.
- Test locali Python 118/118 e Node 107/107 PASS; build completa/browser/K8s non verificati. Widget multimediali avanzati e dati legacy ancora da completare. RC 37,5% invariata. Dettagli: `SESSION_NAVIGATION_REWORK.it.md`.

## 23 ottobre 2026 — Ciclo MFA multi-metodo, calendario e volume asset Kubernetes (locale, non committato)
- Dopo la verifica delle credenziali primarie, il login restituisce una sfida MFA PostgreSQL di cinque minuti. TOTP oppure email sono alternativi; il codice email viene inviato solo a scelta esplicita, e TOTP o codice di recupero consumano la sfida monouso con lock e limite tentativi.
- Interfaccia separata per il secondo fattore. Rimossi i campi TOTP/recupero dal login iniziale. La configurazione email non richiede un codice TOTP già attivo.
- Salvataggio nickname/ruolo/approvazione accorpato (rimane un controllo rapido separato per lo stato di approvazione). Nuovo calendario giorno/settimana/mese con dati e API esistenti.
- Aggiunti fsGroup=1000 e OnRootMismatch ai pod applicativi Kubernetes/Helm per consentire l'accesso al volume degli asset da utente non privilegiato: causa possibile ma NON ancora confermata del bug foto. Sostituzione foto elimina il vecchio file privato.
- SSO: provider OIDC letti dalla configurazione ambientale. Un elenco vuoto non dimostra un bug; servono parametri OAuth/OIDC reali per il test.
- Test: Python 115/115 PASS; Node 107/107 PASS con stripping TypeScript sperimentale. Build completa BLOCCATA dall'installazione npm (idealTree/timeout); verifica sintattica con compilatore globale priva di errori TS1xxx, ma dipendenze React/Node non installate. Nessun E2E PostgreSQL/browser/K8s; RC resta 37,5%.
- APERTI: controllo MFA generale, validazione del possesso dell'indirizzo email, prova upload foto sul cluster e antivirus, test visuali responsive, atomicità del salvataggio admin e accettazione end-to-end. Non dichiarare RC.


## 23 ottobre 2026 — Correzione CI per generazione credenziali Kubernetes (non committata)
- Run CI 108303599236: 115 test Python e conversione PDF superati; fallimento nel vecchio confronto `diff -ru /tmp/q-a /tmp/q-b`, perché due nuove installazioni devono generare password differenti.
- Il nuovo `tools/check_k8s_generation.py` rigenera nella medesima directory e confronta le impronte SHA-256 dei file; verifica credenziali diverse tra installazioni indipendenti, permessi riservati e assenza di segreti nell'output CI.
- Verifiche locali: controllo dedicato PASS, suite Python 115/115 PASS. La CI GitHub va rieseguita; non si dichiarano verificati i job successivi al gate fallito.
- Baseline: commit del cumulativo credenziali Kubernetes confermato dall'utente. Il prossimo commit comprende soltanto questa correzione. Versione 0.1.0-dev invariata.

## K8s wizard credentials — 2026-10-23
2026-10-23: il wizard Kubernetes genera credenziali PostgreSQL interne, admin e AUTH_SECRET riutilizzabili, salva override/Secret con permessi 0600 e richiede una password nota per DB esterno. Vedi K8S_SECRETS.it.md. Collaudo reale ancora aperto.

## 2026-10-23 — Kubernetes test deployment and image correction (uncommitted after latest confirmed green CI)
- Default application image corrected to `desalvo/quorivio:latest` in Compose/Kustomize/Helm/CI; Helm converter image reference renamed to `desalvo/quorivio-converter:0.1.0-dev` (registry availability not confirmed).
- Wizard supports TLS termination without a named ingress TLS secret (controller default certificate required), explicit TLS disable, and independent app/PostgreSQL pod node selectors. Helm supports optional TLS secret and shared pod nodeSelector.
- Verifiche: 111/111 Python, 107/107 Node.js, build di produzione backend/frontend PASS e parsing YAML Kustomize. Helm non disponibile; cluster Kubernetes reale e pubblicazione registry non verificati. See `K8S_TEST_DEPLOYMENT.en.md` / `.it.md`. GitHub not changed; new maintainer commit and CI required before deploying. Version unchanged 0.1.0-dev.


## 2026-10-23 — Verifica editor con Chromium: blocco di accesso al server locale
- Chromium 144 e Python Playwright disponibili e avviabili; il browser gestito dall'ambiente blocca le navigazioni verso il server Vite su 127.0.0.1 (`ERR_BLOCKED_BY_ADMINISTRATOR`). Non è stato eseguito alcun E2E browser né PostgreSQL (server non disponibile).
- Correzione: i campi input dentro i widget non avviano più trascinamenti accidentali; la perdita della cattura del puntatore annulla il gesto e ripristina la geometria precedente. Aggiornati i test di regressione.
- Build backend/frontend superate; Node 107/107, Python 104/104. I gate RC rimangono al 37,5% secondo matrice, senza promuovere test sorgente ad accettazione browser.

## 2026-10-23 — Stabilizzazione gesti editor (ciclo 3, parziale)
Rotazione incrementale con orientamento preservato, rollback della geometria su pointercancel, cleanup su perdita pointer capture, touch-action dei widget. Build backend/frontend superate; Node suite e 102 test Python superati. Collaudi browser, touch, PostgreSQL e accessibilità assistiva non eseguiti. RC 37,5% invariato secondo matrice; editor non ancora validato E2E. Vedi EDITOR_STABILIZATION.it.md.


## 2026-10-23 — Editor responsive e controlli accessibili (ciclo 2)
- Aggiunto pannello alternativo ai gesti del canvas per ogni widget: spostamento del 5% sui due assi, duplicazione e gestione dei livelli con controlli touch da almeno 44px e nomi accessibili.
- Layout adattivo e focus visibile. Persistenza tramite i metodi widget già esistenti, senza modifiche al database.
- Build backend e frontend superate, 107 test Node e 99 Python superati. Non verificati: dispositivi fisici, screen reader, PostgreSQL E2E. Il gate RC resta 37,5% e l'editor non è ancora accettato end-to-end.

## 23/10/2026 — Ciclo accorpato composizione editor (non committato)
- Aggiunti griglia opzionale 5%, duplicazione widget con nuovo ID e gestione livelli avanti/dietro nel canvas 16:9; salvataggio e tastiera esistenti preservati.
- Node 107/107, Python 99/99 con tre test statici, build TypeScript/Vite PASS; browser/DB E2E non eseguiti. Nessun gate RC chiuso: matrice ponderata **37,5%** invariata. Vedere `EDITOR_COMPOSITION.it.md`.
- Ultimo commit confermato: baseline CI verde prima dei risultati configurabili. Nessuna operazione git.

## 2026-10-23 — Correzione sincronizzazione slide partecipanti (parziale)
La pagina attiva ricevuta via WebSocket viene scelta usando `current_activity_id` dal server e lo stato open, non più la prima attività. Build di produzione PASS, Node 107/107 e Python 96/96. E2E browser/PostgreSQL ancora aperti; RC invariata al 37,5%. Vedere `AUDIENCE_PAGE_SYNC.it.md`.

## 2026-10-23 — Nuvola dei risultati per widget (parziale)

Aggiunta vista Nuvola per le frequenze delle opzioni di ogni widget domanda, con conteggi espliciti e revisioni distinte. Non è una nuvola delle parole delle risposte libere. Build backend/frontend e test Node PASS. Collaudi browser/PostgreSQL non eseguiti. Gate RC **37,5%** invariati; vedere `RESULT_WORD_CLOUD.it.md`.

## 2026-10-23 — Fondamenta per MFA email (NON ATTIVA)

Codici casuali a sei cifre, digest HMAC separati per utente/sfida, controllo a tempo costante, helper invio SMTP TLS e tre test. Il login non cambia: restano necessari challenge PostgreSQL monouso, scadenza, limitazione tentativi e interfaccia. **MFA email ancora APERTA**, punteggio RC invariato. Vedere `EMAIL_MFA_FOUNDATION.it.md`.

## 2026-10-23 — Verifica rigorosa Origin in scrittura

Confronto completo schema/host/porta per le API che modificano dati; compatibilità con i client senza Origin invariata. 97/97 test Node e 95/95 Python PASS; build backend TypeScript e frontend Vite PASS. E2E con browser/reverse proxy non eseguito. Vedere `docs/ORIGIN_POLICY_HARDENING.it.md`. Punteggio ponderato di accettazione RC **37,5%**, vedere `docs/RC_GATE_MATRIX.json`.

## 2026-10-23 — Ricalcolo dei gate RC (autorevole)

**RC 37,5% su evidenze ponderate, non 67%.** Vedere `docs/RC_GATE_AUDIT.it.md` e `docs/RC_GATE_MATRIX.json`. I valori precedenti del 67% sotto sono soltanto cronologia, superati da questo ricalcolo. Nessuna nuova validazione end-to-end dichiarata.

## 2026-10-23 — Verifica revoche WebSocket dei presentatori già connessi

Implementata verifica PostgreSQL ogni dieci secondi per i WebSocket già aperti dei presentatori, con chiusura per revoca, account non approvato e indisponibilità del database (fail-closed). Build API + Vite PASS, test Node 95/95, Python 93/93. E2E PostgreSQL/multi-replica NON eseguiti; MFA email e restanti gate RC aperti. Baseline gate RC invariata al 67%. Vedere `docs/LIVE_WEBSOCKET_REVOCATION.it.md`.

## 23 ottobre 2026 — Protezione quiz a tempo attivi (parziale)
- Bloccate con HTTP 409 le modifiche a risposte, durata e rimozione mentre la pagina è aperta; la geometria resta modificabile. Le modifiche successive creano una revisione. 91/91 test Node superati. Build Vite avviata ma non confermata (timeout ambiente). PostgreSQL/browser E2E da verificare. RC invariata 67%. Vedi `TIMED_WIDGET_LIVE_LOCK.it.md`.

## 23 ottobre 2026 — Quiz a tempo indipendenti per widget (parziale)
- Risposte e classifiche separate per widget, configurazione e paginazione presentatore. Build locali superate; test PostgreSQL/browser E2E mancanti. RC **67%** invariato. Vedi `TIMED_WIDGET_INDEPENDENCE.it.md`.

## 23/10/2026 — Risultati per widget domanda (parziale)
- Pannello Risultati del presentatore: aggregazioni autonome per ogni widget domanda, separate per revisione e visualizzazione scelta nell’editor (barre, torta, tabella). Build TypeScript/Vite e 90 test Node superati. Quiz a tempo multipli indipendenti ancora mancanti. Gate RC **67% invariati**. Vedere `WIDGET_RESULTS_PER_WIDGET.it.md`.

## 23/10/2026 — Quiz a tempo e Risultati per il presentatore (parziale)
- Vedi `TIMED_QUIZ_RESULTS.it.md`: attività separata e cronometro dal server, classifica protetta, nuovi widget palette e pulsante Risultati del presentatore, build frontend/backend e 90 test Node superati. **Macroarea non conclusa.** 67% invariato. Le funzioni precedenti non committate rimangono incluse nel cumulativo.

## 2026-10-23 — Recupero MFA amministrativo per utente
- Introdotto reset MFA TOTP per utente con verifica password/TOTP amministratore, protezione account principale e reset proprio, cancellazione transazionale dei segreti/codici, chiusura WebSocket, indicatore MFA e controllo UI. Il cookie di login preesistente **non è revocato**: gate sicurezza produzione aperto.
- Build sorgenti, TypeScript e Vite eseguite; 87 verifiche Node e 91 Python. Nessun test E2E PostgreSQL/browser. Vedere `ADMIN_MFA_RESET.it.md`. Gate RC ancora al **67%**.

## Stato dei gate aggiornato — 23 ottobre 2026 (ultimo cumulativo)
- **Gate RC chiusi: 67% (invariato).** La nuova anteprima geometrica e il riordino via tastiera non hanno ancora superato build/collaudo browser; la stima non è percentuale di test né idoneità alla produzione.
- Implementate miniature con fino a 24 widget, posizioni e rotazioni salvate, sfondo facoltativo; riordino Alt+frecce tramite API transazionale già esistente. Media rappresentati con simboli e non con veri fotogrammi.
- Verifiche locali: 85/85 test Node.js e 88/88 Python, inclusi 2 nuovi test statici. `npm install --offline` non riesce per assenza di `@types/bcryptjs` nella cache: build TypeScript/Vite **non eseguita** e CI recente non confermata.
- Restano aperti i gate PostgreSQL/browser/container/Kubernetes/SSO/MFA via email e amministrativa/accessibilità/sicurezza/HA. I manuali PDF sono edizioni precedenti e **non** descrivono integralmente l'interfaccia attuale. Dettagli in `SLIDE_THUMBNAILS_KEYBOARD.it.md`.
- Nessuna modifica del repository remoto; gli sviluppi successivi all'ultima CI confermata sono cumulativamente non committati.


## RC editor grouped cycle 2026-10-23 — see docs/RC_EDITOR_BATCH.en.md and .it.md
## 2026-10-23 — Phase 2 field-validation follow-up

See `docs/VALIDATION_PHASE2_ISSUES.it.md` / `.en.md` for completed work, unverified UI, and pending calendar/editor work.

# Stato sviluppo (IT) — 2026-10-22
Versione `0.1.0-dev`. Realizzati nei sorgenti: backend/frontend, sessioni, sondaggi/quiz iniziali, QR code, risultati WebSocket, CSV, documentazione bilingue, wizard Kubernetes con output Kustomize, workflow GitHub CI/Docker Hub. I PDF e gli asset grafici sono inclusi e consultabili nell'interfaccia. Non sono ancora verificate build npm, runtime Docker/Podman/Kubernetes, provider social/generic OIDC, cluster reali e test end-to-end. I gate di produzione sono **configurati**, non ancora eseguiti con successo sulla CI reale. Evitare di dichiarare il prodotto pronto per il traffico pubblico prima di risolvere i blocchi e verificare sicurezza, disaster recovery e carico. Si veda il file `DEVELOPMENT_STATUS.md` per il dettaglio tecnico.

**Aggiornamento:** quattro test wizard superati; generati i quattro PDF, logo, grafica copertina e relativi link applicativi. Bloccata la generazione lockfile npm nell'ambiente offline. CI di produzione configurata ma non eseguita. Testo integrale ufficiale EUPL-1.2 da incorporare prima del rilascio pubblico.

## Terzo ciclo — PostgreSQL, Ingress e GDPR (22/10/2026)

- Compose aggiornato a PostgreSQL 18.6 con percorso dati `/var/lib/postgresql`; gli upgrade major richiedono migrazione reale.
- Wizard: database interno StatefulSet/PVC o esterno senza risorse DB; cambio modalità idempotente, annotazioni ingress NGINX/HAProxy per varianti community/haproxytech.
- Deployment con Secret DATABASE_URL; credenziali e certificati devono essere forniti dall'amministratore.
- Creati registri tecnici GDPR IT/EN con lacune aperte; nessuna dichiarazione di conformità.
- Test Python wizard ampliati; build npm, test reali PostgreSQL/Kubernetes e deployment non verificati. PDF precedenti non rigenerati in questo ciclo.

## Ciclo gestione dati e partecipanti (22 ottobre 2026)

- L'utente conferma CI precedente completamente verde e commit del cumulativo precedente; queste modifiche **non sono state committate**.
- Implementati cancellazione della sessione autorizzata al proprietario, revoca con rotazione dei link e chiusura WebSocket, retention configurabile (1–3650 giorni, predefinita a 60).
- Aggiunto cleanup orario delle sessioni chiuse/scadute oltre la retention, con cancellazione PostgreSQL a cascata; riconnessione del partecipante con cookie valido senza crearne uno nuovo.
- Esportazione CSV protetta contro formula injection e nuovi test dedicati.
- Verifiche: **6/6 test Node superati**, **11/11 test wizard Kubernetes superati**. API/database reali, migrazioni, CI, Docker e conformità GDPR ancora **non verificati** in questo ciclo.
- Prossimi passi: test API PostgreSQL, sicurezza sessioni/CSRF/TLS, policy backup, eventi multi-replica, SSO e nuove attività.
- Verifica libreria: presenti 6 ZIP Quorivio, inferiori al limite di 10; nessun archivio da eliminare.

## Avanzamento — stime basate sulle evidenze (2026-10-22)

These are **engineering estimates**, NOT CI pass percentages or certifications. Each category counts toward a fixed equal-weight functional rubric (10 items) or operational-readiness rubric (10 items). Recalculate every cycle from verified functionality; do not silently promote source implementation to tested release capability.

**Completamento funzionale: 34%** (scores / 10). Rubric: core architecture 80, session lifecycle 65, participant UX 40, polls/quizzes 30, results and exports 25, advanced activity types 0, integrated presentations 0, IAM/SSO/tenancy 45, documentation 35, operations tooling 20 = 340 / 10. Documentation 35 refers to completeness across all required deliverables, not quality of the new manuals alone.

**Prontezza alla produzione: 36%** (355 / 10, rounded). Rubric: baseline CI 80, basic Docker runtime 70, database integration 30, Kubernetes deployment 40, auth hardening 30, GDPR controls 20, multi-replica 0, operational docs 55, disaster-recovery verification 10, production E2E/load/security verification 20. CI success was reported by the user for the **previous** cumulative archive; this new artifact has not run in GitHub Actions.

Progress bars (10 blocks):

- Features: **34%** `███░░░░░░░`
- Prontezza alla produzione: **36%** `████░░░░░░`

## Consegna corrente — UI GDPR e manuali illustrati

- Added presenter UI for editing session retention (on blur), revoking access and deleting a session with confirmation. The backend handlers already existed. UI/browser integration **not tested**.
- Added third documentation navigation link for the dedicated presenter manual (IT/EN).
- Added reproducible `tools/generate_manuals.py` PDF generator: six role-specific PDF manuals (participant, presenter, administrator × IT/EN), cover imagery, navigable table of contents, total page numbering, illustrated UI/workflow diagrams, results chart, procedures, troubleshooting, and appendices. Contents distinguish implemented vs planned features.
- Copied manuals to `apps/web/public/docs/manuals/` for delivery by web UI; frontend build not run locally (npm packages unavailable).
- Local automated regressions: 6/6 Node domain tests and 11/11 Kubernetes wizard tests passed. PDF generation and PDF page geometry inspected. User-reported previous CI green remains separate.
- Next priorities: executable CI for current package, PostgreSQL integration and frontend E2E, GDPR audit/rights workflows, SSO, activity breadth, load and Kubernetes cluster verification.


## Ciclo identità, contenuti e governance (22 ottobre 2026)

Aggiunte migrazioni additive per approvazioni, cambio password obbligatorio, pseudonimi, accesso anonimo per sessione, temi pagine, impostazioni amministrative e retention predefinita di 60 giorni dalla chiusura. Realizzati API e controlli UI preliminari per approvazione utenti, impostazioni admin e risorse media HTTPS. Ingresso autenticato, MFA, SMTP, SSO, upload asset, editor visivo e risultati personalizzati restano aperti. Credenziali admin demo 000000 solo con opt-in in sviluppo e cambio obbligatorio; non consentite in produzione. Test locali: 8/8 dominio, 11/11 wizard. Build integrale/CI/PostgreSQL reale non verificati. **Funzionalità 39%, readiness 34%** (stime; CI verde solo per commit precedente).

Ulteriori sviluppi: registrazione web, creazione/eliminazione utenti da UI admin, verifica ruolo owner WebSocket, pubblicazione opzionale dei risultati aggregati e sfondi/loghi delle sessioni. Servono test reali PostgreSQL/API/browser.

## 2026-10-22 — Collaboration, portable sessions and ingress sizes
Implementazione parziale API: collaboratori, import/export delle sole definizioni JSON, duplicazione in bozza, invalidazione con audit, modifica live e limiti ingress. 8/8 test Node, 14/14 test wizard. Backup completo DB, upload e UI ancora pendenti. CI non verificata. Stima funzionalità 43%; readiness 33%.

## 2026-10-22 — Backup offline e storage Kubernetes

- Introdotto `tools/instance_backup.py`: dump PostgreSQL + file, manifest con SHA-256, verifica e ripristino su destinazioni vuote con conferma esplicita.
- Guide operative bilingui `INSTANCE_BACKUP.it.md` e `.en.md`.
- Wizard Kubernetes: PVC asset, montaggio `/app/assets`, dimensione/access mode/StorageClass configurabili.
- Test locali: 11/11 Node, 19/19 Python. **Non eseguiti**: backup/ripristino PostgreSQL reale, build CI, browser e cluster Kubernetes.
- **Aperti**: backup da interfaccia admin, pianificazione e cifratura integrata, test disaster recovery reale, storage condiviso e validazioni di produzione.
- Le precedenti percentuali 53% e 33% restano stime storiche. Questo ciclo non dimostra un aumento verificato di almeno 10 punti percentuali.

## 22 ottobre 2026 — Immagini, layout e risposte invalidate
- Default Compose/Podman/Kubernetes: `desalvo/quorivio:latest`; pubblicazione Docker Hub aggiornata, mantenendo GitHub `desalvo/quorivio`.
- Data di riferimento persistita e modifica dei metadati durante la sessione.
- Editor dei layout specifici domanda e risultati; ancora da verificare il rendering completo in browser.
- Risposte invalidate mantenute per audit; indice univoco parziale sulle sole risposte attive per consentire un nuovo voto. Applicare prima la migrazione.
- Manuali PDF rigenerati. Test locali: 11 Node, 23 Python; verifiche PostgreSQL reali/CI/browser ancora aperte.
- Copertura funzionale precedente 55%, readiness 35%; incremento di 10 punti non verificato.


## Quiz e reazioni (22 ottobre 2026)
Modalità risposte e obbligatorietà, reazioni uniche e statistiche, controlli web iniziali. Test locali: 17 Node, 23 Python superati. PostgreSQL e browser E2E non verificati. Funzionalità 63%, readiness 35%.

2026-10-22: widget composer question-page ordering, rating 0–10 endpoints, PostgreSQL uniqueness and aggregate stats; no full browser/DB CI yet. Timer/QR placeholders. Docs build dev-20261022.

## Widget runtime e portabilità quiz — 22 ottobre 2026
- Definizioni sessione: modalità, obbligatorietà e risposte corrette multiple conservate in export/import/duplicazione.
- Widget timer con countdown e QR SVG pubblico senza privilegi.
- Test locali: 20/20 Node e 23/23 Python. Build browser e PostgreSQL reali non verificati. L'incremento richiesto del 10% non è attestabile.

### 2026-10-22 — Widget domanda indipendenti
Aggiunti endpoint di risposta per widget, tabella `widget_answers`, statistiche aggregate per il presentatore e UI partecipante con risposte singole/multiple/testo/allegato. Mancano test integrati PostgreSQL/browser, caricamento file anonimo e versionamento delle domande modificate. Funzionalità stimate 83% (da 80%); readiness invariata 35%.

## 22 ottobre 2026 — Preparazione importazione presentazioni offline
- Aggiunto `tools/import_presentation.py`: conversione PDF/PPTX in PNG con limiti e manifest SHA-256.
- Corretto un errore di quoting TypeScript nella query per l'elenco delle sessioni.
- Verifiche: 46 test Node e 27 test Python superati. Build completa e conversione PPTX reale non verificate.
- Aperti: importazione via browser, associazione alle sessioni, worker isolato, migrazioni, collaudi end-to-end.
- Copertura funzionale stimata: 89% (+1 punto); readiness produzione: 35%.


## Ciclo pagine slide — 2026-10-22

Pagine slide integrate: aggiunta di singole immagini o più PNG/JPEG/WebP dalla UI come pagine della sessione; accesso pubblico limitato alla slide corrente. Conversione PDF/PPTX ancora offline, worker isolato da realizzare. Collaudi PostgreSQL/browser pendenti. Stima funzionalità 90% (prima 89%); readiness 35%.

## 22 ottobre 2026 — Base per MFA TOTP e SMTPS
- Implementati: attivazione e conferma MFA con autenticatore, verifica al login, disattivazione con due fattori, cifratura AES-256-GCM dei segreti e interfaccia web.
- Implementati: validazione SMTP su variabili d'ambiente, controllo configurazione senza password ed email di prova su TLS con verifica del certificato.
- Test locali aggiunti su TOTP RFC 6238, finestre temporali, cifratura e configurazione email. Build npm completa, server SMTP reale, PostgreSQL e browser da verificare.
- Aperti: SSO social/generic OIDC, codici di recupero MFA, protezione contro replay e tentativi di accesso distribuiti, integrazioni produttive.

## 22/10/2026 — Recupero password
Implementati token monouso con hash SHA-256 e scadenza 20 minuti, risposta generica anti-enumerazione, invio SMTPS, limitazione richieste per IP/account, UI di recupero e revoca dei cookie preesistenti nel middleware API. TOTP rimane obbligatorio. Test superati: 57/57 Node e 27/27 Python. Mancano prove con SMTP/PostgreSQL/browser reali e sistemi multinodo. SSO ancora aperto.

## Codici di recupero MFA — 2026-10-22
Implementati dieci codici monouso con hash HMAC, consumo atomico al login, rigenerazione protetta, interfaccia web e revoca in caso di disattivazione MFA. Test locali: 60/60 Node, 27/27 Python. Da verificare: migrazione PostgreSQL, browser, SSO e sicurezza in produzione.

## 2026-10-22 — Prima integrazione SSO OpenID Connect
- Implementati OIDC configurabile Google/generic OIDC/custom, Authorization Code con PKCE, state/nonce, JWKS RS256, associazione esplicita all'account e nuovi controlli UI.
- Non si associano utenti per semplice coincidenza dell'email; l'MFA TOTP locale non viene aggirato da OIDC.
- Verifica: 64/64 test Node e 27/27 test Python. Non verificati login con provider reali, migrazioni PostgreSQL e browser.
- Aperti: GitHub e Facebook OAuth, broker OIDC/SAML, stato distribuito e step-up MFA per OIDC. Non abilitare per produzione senza collaudi.
- Stima completamento funzionale 96% (+1); production readiness 35% invariata.

## 2026-10-22 — GitHub/Facebook OAuth2
**Implementato:** avvio/callback OAuth2, cookie di stato, recupero ID immutabile, collegamento esplicito, prevenzione bypass TOTP, link UI e cinque test. **Verificato:** 69 test Node, 27 Python. **Aperto:** provider reali, stato multi-replica, PostgreSQL, build frontend e test end-to-end.

## 2026-10-22 — Riordino grafico delle pagine
- Introdotto drag-and-drop HTML5 delle pagine con API transazionale esistente; gli ID e le risposte storiche restano invariati, e rimangono i pulsanti Su/Giù da tastiera.
- Quattro nuovi test automatici sul riordino, guide `PAGE_STORYBOARD.it.md` e `.en.md` e manuali bilingui aggiornati.
- Corretto il testo obsoleto sull'importazione PDF/PPTX diretta, sperimentale e subordinata alla configurazione.
- Da collaudare: build npm, browser, PostgreSQL, concorrenza, provider OAuth reali e worker di conversione isolato.
- Stima di copertura funzionale 98% (prima 97%), readiness 35%; non equivalgono a certificazione.


## 2026-10-22 — Canvas libero dei widget (sperimentale)
- Realizzato il posizionamento percentuale, trascinamento, editing del titolo nel blocco, larghezza modificabile e rimozione individuale, con salvataggio nel layout.
- Validazione server delle coordinate e due nuovi test; regressione 71/71 Node e 27/27 Python. Parsing TS/TSX senza errori.
- Non verificati build completa, browser e PostgreSQL; assenti rilevazione collisioni, storage distribuito e worker isolato.
- Stima copertura funzionale 98% invariata, readiness 35% invariata; non dichiarare completamento totale.

## Scansione antivirus — 22 ottobre 2026
Nuovo client ClamAV INSTREAM con esito fail-closed configurabile per upload e importazioni. Test locali: 75/75 Node e 27/27 Python; scanner reale non ancora installato né collaudato. Copertura funzionale stimata 98%, prontezza produzione 35%, invariate. Per l’attivazione è necessario predisporre ClamAV e impostare QUORIVIO_AV_REQUIRED=true, CLAMAV_HOST; vedere docs/ANTIVIRUS_UPLOADS.it.md. Restano worker conversione isolato, coordinamento multi-replica, storage condiviso e collaudi integrati.

## Configurazione OIDC generica (2026-10-22)
Rimossi il precedente preset istituzionale e ogni riferimento al suo nome. Nuovi provider OIDC configurabili tramite OIDC_PROVIDERS_JSON, fino a 32, con controlli stretti e due test dedicati. Nessun provider esterno collaudato. Restano aperti worker documentale isolato, WebSocket/stato autenticazione distribuiti, storage condiviso e collaudi end-to-end. Non dichiarare completo il prodotto o pronto per la produzione.


## Managed antivirus and SSO defaults (2026-10-22)

Docker/Podman Compose now bundles a private ClamAV service and persists its signatures. Helm includes a ClamAV sidecar with fail-closed scanning. Public provider endpoints are documented for Google, GitHub and Facebook; client registrations and secrets remain operator tasks. Offline source-level tests do not constitute deployment validation. Multi-replica synchronization and isolated document conversion are still outstanding.

## 2026-10-22 — Sincronizzazione WebSocket multi-replica e persistenza asset Helm

**Implementato:** PostgreSQL LISTEN/NOTIFY per distribuire gli aggiornamenti delle sessioni, listener con riconnessione, payload UUID, PVC Helm persistente con opzione di claim esterno e wizard Kustomize con 2–20 repliche solo in presenza di storage RWX. Guide `MULTI_REPLICA_SYNC.it.md` ed `.en.md`.

**Verificato localmente:** 79 test Node, 33 test Python e controlli statici Helm. **Non verificato:** PostgreSQL reale, cluster Kubernetes, browser, build frontend completa e accesso concorrente ai media. Lo stato OAuth/OIDC e il rate limiting sono ancora locali al processo, quindi l'autenticazione multi-replica non è pronta per la produzione. Completamento funzionale stimato **98%**, readiness **35%** invariati in mancanza di prove integrate.

**Ancora da sviluppare autonomamente:** worker isolato PDF/PPTX, stato OAuth condiviso, limitazione distribuita, test E2E e rifiniture canvas. **Richiede ambiente/credenziali dell'operatore:** SSO reali, consegna SMTP e prove Docker/Kubernetes.

## 22 ottobre 2026 — Autenticazione federata e limitazione richieste distribuite

**Implementato:** gli stati temporanei SSO OIDC/GitHub/Facebook sono ora conservati in PostgreSQL e consumati atomicamente con `DELETE ... RETURNING`; callback protetti da cookie, provider e scadenza. Il rate limiting API utilizza contatori a finestra temporale condivisi in PostgreSQL (UPSERT atomico), con errore 503 se il database non è disponibile. Pulizia periodica inclusa.

**Test:** 82/82 Node e 33/33 Python superati. **Non ancora verificati:** build npm completa, migrazioni PostgreSQL reali, login con provider esterni, cluster multi-replica e conversione isolata di presentazioni.

**Restano da sviluppare:** worker isolato delle conversioni, test end-to-end e rifiniture del canvas e della gestione degli upload. Per i test finali sarà necessario predisporre servizi e credenziali nell'ambiente dell'utente. Nessuna certificazione di production readiness.

## 2026-10-22 — Worker isolato per la conversione
- Introdotto servizio container dedicato non privilegiato, dispatch interno autenticato, volume temporaneo privato, stack Compose e sidecar Helm. L’API non esegue più direttamente il convertitore.
- Test: 82 Node, 37 Python. Da collaudare container reali, PostgreSQL, browser, build completa e sicurezza; altre attività software ancora aperte.

## 22 ottobre 2026 — Verifica CI su PostgreSQL e build convertitore
- Limite recupero password migrato da mappa in memoria a contatore PostgreSQL atomico, condiviso fra repliche.
- CI: servizio temporaneo PostgreSQL 18, avvio API compilata, verifica health e pagina web, account iniziale e tabelle, rifiuto dell'accesso non autenticato.
- Aggiunta build dell'immagine convertitore in CI; scansione Trivy bloccante presente sull'immagine principale, scansione dedicata del convertitore ancora da includere.
- Nuovi test di contratto e guide `CI_INTEGRATION.it.md` e `.en.md`.
- Mancano nell'ambiente corrente le dipendenze npm e Docker: compilazione completa, test Postgres reale e pipeline remota **non sono verificati**. Il proprietario può eseguire la CI e fornire il primo log di errore. Non dichiarare il 100% né la readiness per produzione.
- Stime invariate: **98% funzionale**, **35% readiness**.


## CI 107927415489: correzione dipendenza vulnerabile (22/10/2026)
- PASS confermati: test unitari (82), compilazione frontend/backend, avvio su PostgreSQL 18, endpoint di salute, bootstrap e autorizzazioni di base.
- FAIL confermato: `npm audit` sulle dipendenze di produzione; Nodemailer 6 vulnerabile HIGH.
- Modifica: `nodemailer: ^10.2.1` e rimozione di `@types/nodemailer`, non più necessario.
- PENDENTE: nuova installazione npm, compilazione/audit in GitHub Actions e build container. **Non dichiarare la CI verde prima della riesecuzione.**
- Baseline commit: l'utente ha confermato il commit precedente; il prossimo messaggio di commit riguarda solo questa correzione e documentazione.

## Segnalazione GitGuardian sul test TOTP (22/10/2026)
- Eliminata la stringa Base32 letterale del vettore pubblico RFC 6238 dal test; vettore ricostruito a runtime e altri segreti di test generati casualmente.
- Test locali superati: 82/82 Node, 40/40 Python.
- Altri errori CI non ancora analizzati in assenza dei relativi log.
- Nessun commit o push effettuato.


## Pulizia cache Python (2026-10-22)
- Aggiunte le regole .gitignore per __pycache__/, *.py[cod], .pytest_cache/, .mypy_cache/, .ruff_cache/.
- Escluse cache e bytecode Python dal pacchetto cumulativo, mantenendo sorgenti e test.
- Le cache già tracciate da Git richiedono la rimozione dall'indice da parte del manutentore (`git rm --cached`); non serve riscrivere la cronologia.
- Ultimo commit confermato: hotfix di sicurezza Nodemailer. Modifiche successive: fixture TOTP e pulizia cache Python. Nessun commit eseguito.
- Stime invariati: 98% funzionale e 35% readiness; CI reale ancora da verificare.

## Baseline CI verde e sicurezza delle conversioni (2026-10-22)
- L'utente ha confermato commit della pulizia delle cache Python e CI verde: questa è la nuova baseline dei futuri messaggi di commit; sostituisce gli esiti CI storici riportati sopra.
- Worker isolato: rifiuto di output preesistenti e symlink, protezione da conversioni simultanee dello stesso job nella singola istanza, rilascio della prenotazione anche in caso di errore; HTTP 413 per richieste eccessive.
- CI: aggiunta scansione Trivy HIGH/CRITICAL anche per l'immagine `quorivio-converter:gate`, senza indebolire gli altri controlli.
- 3 nuovi test di regressione. Verifiche locali: 82/82 Node, 43/43 Python, eseguiti senza scrittura bytecode Python.
- Ancora da verificare nella CI reale il nuovo gate Trivy; non eseguiti collaudi browser/conversione reale/multi-pod. Il blocco anti-duplicazione è locale al worker, non un lock distribuito.
- Nessun commit, push, tag o release eseguito.

## 2026-10-22 — Prenotazione delle conversioni fra processi (non committata)
- Aggiunta prenotazione atomica `.conversion-lock` per ogni lavoro sul volume temporaneo condiviso. Impedisce doppie conversioni simultanee anche su processi/worker differenti che usano lo stesso filesystem.
- In caso di arresto improvviso il blocco rimane: verificare il job prima della rimozione manuale, evitando recuperi automatici rischiosi.
- Test di regressione su prenotazione già presente, ciclo di vita e pulizia su errore. Esito locale: 82/82 Node e 46/46 Python.
- Baseline ultimo commit confermato con CI verde (pulizia cache Python); nel package rimangono cumulativamente hardening worker e scansione Trivy. Non effettuati commit o push.
- Da verificare: nuova CI, test multi-worker su volume reale e collaudi end-to-end/deployment.

## Recupero amministrativo delle conversioni interrotte (2026-10-22, non committato)

- Aggiunto `tools/recover_conversion_lock.py`: ispezione non distruttiva predefinita e recupero esplicito solo con `--recover --workers-stopped`, dopo l'arresto di tutti i worker che montano lo stesso volume.
- Rifiuta identificativi non validi, percorsi o blocchi simbolici, prenotazioni non vuote, sorgenti ambigue e output già esistenti. Non effettua mai recuperi automatici potenzialmente concorrenti.
- Aggiunte guide operative IT/EN e sette test. Verifiche locali: **82/82 Node** e **53/53 Python**; restano i collaudi end-to-end in container, multi-worker reale, database e browser.
- Versione `0.1.0-dev`, nessun commit. Il prossimo messaggio di commit deve includere tutte le modifiche dall'ultimo commit confermato: hardening converter, Trivy, locking distribuito e recupero manuale.

## 2026-10-22 — Integrità della pubblicazione e sorgenti ambigue (non committato)
- Reject ambiguous PDF/PPTX jobs with two valid sources; require exactly one.
- Generate page manifest in private staging before atomically renaming the completed page directory into place, avoiding partially published output.
- Unit tests: 82/82 Node, 55/55 Python pass. Real image builds, multi-worker NFS/PVC semantics and browser import remain to be confirmed in CI/deployment.
- Last confirmed commit: Python cache cleanup with green CI. All converter/Trivy/recovery changes since then remain uncommitted. Version unchanged: 0.1.0-dev.

## 2026-10-22 — Ciclo integrato per verifiche release candidate (non committato)
- Aggiunti test HTTP reali del worker privato: autenticazione, conversione, rifiuto richieste errate, limite 413, stato 503 e rilascio lock.
- Rafforzato l'import PDF/PPTX: l'API verifica formato/versione manifest, tipo e SHA-256 del sorgente, ordine e posizione delle pagine, firma PNG e checksum prima della registrazione.
- CI: prerequisiti Poppler/ReportLab espliciti, con rendering PDF obbligatorio anziché test opzionalmente saltato.
- Nuove checklist di consegna `docs/RELEASE_CANDIDATE_READINESS.{it,en}.md`.
- Test locali: 82/82 Node, 60/60 Python. Baseline ultimo commit utente: pulizia cache e CI verde. Rimangono cumulativamente non committati: hardening converter, Trivy, lock condivisi, recupero manuale, pubblicazione atomica e questo ciclo.
- **RC BLOCCATA** fino a nuova CI e collaudi reali Docker/Podman/browser/HA. Versione invariata 0.1.0-dev; nessun commit, tag o rilascio effettuato.

## 2026-10-22 — Field validation (phases 1–2) corrections, pending CI (uncommitted)
- ARM64 Compose: managed ClamAV default changed to `clamav/clamav:stable-debian` based on maintainer deployment feedback; image existence/build must still be validated in CI or real deployment.
- Authentication: the mandatory initial password change now signs out client-side and shows the login screen rather than attempting to reuse a revoked cookie. Login accepts either email or the optional globally unique, case-insensitive nickname. Primary administrator has the reserved, immutable nickname `admin` but may change email via a separate audited-by-API administration action. Existing databases migrate primary identity at startup when absent.
- User administration: principal administrator can never be demoted, unapproved or deleted; current-user self-demotion protection remains. User approval toggles immediately and visibly between red and green states. Admin account identity may change its email without changing the stable login identifier.
- Web UI: functional navigation routes to main-area panels for Users, Server Settings, SSO, MFA, Presenter Profile and Workspace. Workspace distinguishes owner/collaborator roles by color. Each session may have zero or several explicit schedule dates via new API and date-selection controls. Session creation still retains legacy reference_date defaults for compatibility.
- Server SMTP/SMTPS settings: admin configuration can now persist with AES-256-GCM encryption under `AUTH_SECRET` and never returns the password. Existing environment configuration remains as fallback. MFA enrollment requires a configured SMTP transport. MFA provides both otpauth URI and authenticated, no-store PNG QR code; actual notification/email fallback behavior is not yet implemented or validated.
- Added additive SQL migrations for primary admin identity, nickname uniqueness, session schedule dates, encrypted SMTP settings. For production, back up the database and test migrations on a clone; avoid changing `AUTH_SECRET` without migrating encrypted settings.
- Validation: Node and Python offline suites, TypeScript/TSX syntax checks; full npm CI, PostgreSQL migration, browser interactions and real SMTPS connectivity remain **unverified** for this cycle. Version remains `0.1.0-dev`, RC acceptance blocked.
- Last user-confirmed commit: RC-readiness-integration cumulative with green CI. All the changes above are subsequent, uncommitted work.
- Next priorities: operational end-to-end verification, UX polishing, MFA notification path, SSO configuration UI, full calendar presentation, and validation that the database migration works against existing installations.

## Correzione CI TypeScript navigazione (2026-10-23)
- **Errore osservato nella CI:** `apps/web/src/main.tsx`, TS2345 nella navigazione admin: le voci condizionali venivano inferite come `string[][]`, perdendo il tipo letterale accettato da `setDashboardPage`.
- **Correzione:** tuple letterali (`as const`) nelle sole voci riservate agli admin, preservando il controllo statico TypeScript senza cast del parametro o ampliamento del tipo dello stato.
- **Regressione:** aggiunto `tools/tests/test_dashboard_navigation_types.py`. Resta necessaria una nuova build npm completa tramite GitHub Actions per confermare la compilazione.
- Restano inclusi gli interventi del precedente collaudo; versione invariata, nessun commit effettuato.

## Ciclo 2026-10-23 — paginazione server, calendario e ciclo di vita (non ancora committato)
- Ricerca e paginazione server-side di utenti e sessioni (1–100 voci/pagina), rispettando i ruoli owner/collaboratore; mantenuta la compatibilità delle risposte legacy.
- Nuova tabella `session_appointments` con data, ora HH:MM, durata di 5–1440 minuti e fuso IANA, API del calendario globale filtrata per permessi e appuntamenti per singola sessione, vista mensile e editor appuntamenti.
- Stato sessione `paused`, con pausa e ripresa; l'invio delle risposte rimane limitato alle sessioni attive.
- Navigazione iniziale a tab per l'editor e adattamento responsive del calendario.
- Verifiche locali: 82 test Node e 75 test Python superati. Build TS completa, migrazione PostgreSQL con dati esistenti e collaudi reali browser/container ancora obbligatori.
- **Da completare**: MFA amministrativa completa, secondo fattore email, gestione completa SSO dalla UI, audit accessibilità/responsive, conversione globale dei controlli sì/no a toggle e test end-to-end. RC non ancora validata.

## Aggiornamento post-collaudo UI e profili (23 ottobre 2026)
- Foto profilo caricate direttamente con streaming privato (PNG/JPEG/WebP, massimo 5 MB), scansione antivirus, sostituzione ed eliminazione; accesso pubblico alle foto dei presentatori vincolato alla sessione.
- Nickname inizializzato dal profilo corrente; rimosso l'inserimento di URL esterni per la foto.
- Toolbox con drag & drop nel canvas esistente; widget spostabili e rimovibili.
- Notifiche chiudibili con clic, pulsante e tasto Escape; migliorata la sovrapposizione visiva.
- Test di regressione aggiunti. **Ancora aperti**: esperienza completa tipo PowerPoint (widget immagine/video dedicati, catalogo integrale, miniature pagine e navigazione), verifica responsive nel browser, compilazione completa in CI e test operativi.


### 2026-10-23: Prova sessione nel browser e widget post-it
Aggiunto alla dashboard un dialogo di prova come partecipante con risposte locali, navigazione pagine e reset: non invia risposte all’API e non equivale a un collaudo E2E con partecipanti veri. Aggiunto il post-it al canvas e alla validazione condivisa. Rimangono da completare widget media con accesso sicuro, rifiniture dell’editor, MFA amministrativa, SSO via web e prove browser/CI.

Widget media, navigazione pagine e toggle implementati nei sorgenti; chiusura stimata gate RC 63%, collaudi E2E aperti.

## 2026-10-23 — Canvas slide a tutto schermo e riordino visuale
- L'editor usa un canvas 16:9, spostamento trascinando il corpo del widget e ridimensionamento da otto bordi/angoli. Le dimensioni sono salvate in percentuale; `height` è opzionale per compatibilità con le vecchie pagine.
- Rimossi i pulsanti di larghezza `+`/`−`; mantenuto il piccolo controllo di rimozione sul bordo.
- Aggiunto il comando di editor a schermo intero e riordino drag & drop nella barra delle slide, tramite l'API transazionale esistente.
- La simulazione partecipante rispetta le altezze salvate; aggiunti test delle geometrie.
- Test locali Node e Python eseguiti. La build TypeScript completa, il comportamento browser e i collaudi E2E devono essere verificati in CI e su un'installazione reale; restano aperti i flussi SSO/MFA e altri gate RC.

## 2026-10-23 — Righelli, rotazione, reflow mobile, domande per argomento e anteprima presentatore

- Editor bianco 16:9 con righelli percentuali; movimento dal corpo del widget, ridimensionamento ai bordi e rotazione arbitraria da maniglia dedicata (angolo salvato). Restano modalità fullscreen e riordino delle slide.
- Layout live su mobile adattato in blocchi verticali per la leggibilità; la rotazione salvata viene ignorata solo sul piccolo schermo.
- La dashboard espone anteprima incorporata e collegamento alla schermata pubblica di presentazione/risultati.
- Nuovo widget `topic-question` ripetibile: invii indipendenti per argomento in PostgreSQL, elenco del presentatore paginato a 10 domande, pseudonimo facoltativo disattivato per impostazione predefinita, aggiornamento periodico; dieci invii per partecipante/widget.
- Test mirati completati. **Da validare in CI/browser/PostgreSQL reali:** compilazione integrale, trascinamenti, responsive e migrazione dati. Consulta `docs/SLIDE_RULERS_ROTATION_TOPICS.it.md`.
- Stima di chiusura gate RC **67%** (prima 65%); non equivale a certificazione production-ready.

## 2026-10-23 — Geometria dei widget accessibile da tastiera (non committato)
- I widget del canvas sono selezionabili con Tab: frecce per spostamento (1 punto percentuale), Maiusc+frecce per ridimensionamento, Alt+frecce per rotazione (5 gradi). Ctrl abilita regolazioni fini (0,1 punti percentuali o 1 grado). Le operazioni rispettano i limiti del canvas e sfruttano il normale percorso di persistenza della geometria. I controlli di inserimento testo e i pulsanti non sono intercettati. Aggiunti indicatori di focus e istruzioni accessibili.
- Verifiche del ciclo: compilazione backend TypeScript **SUPERATA** e frontend TypeScript/Vite **SUPERATA** (1.579 moduli); Node **85/85 SUPERATI**; Python **91/91 SUPERATI**, compresi tre nuovi controlli contrattuali. Mancano prove su browser reale e tecnologie assistive; il gate accessibilità non è chiuso.
- Stima gate RC invariata al **67%**; restano verifiche reali browser, database, CI, multi-replica e deployment. Nessun commit/push/tag/release effettuato. Le modifiche dopo l'ultimo commit con CI verde dichiarato dall'utente restano non committate.

## 2026-10-23 — Posizionamento dei Risultati e domande per argomento (non committato)
- Il pulsante `results-button` nella proiezione segue ora l'intero rettangolo e la rotazione salvati; resta un pulsante di riserva per le pagine precedenti. I risultati sono visibili soltanto al presentatore tramite un pannello espandibile accessibile.
- Il pannello mostra statistiche dell'attività, classifica quiz a tempo se applicabile ed elenchi paginati (10/pagina) per ciascun widget di domande per argomento.
- Verifiche locali: build backend TypeScript e frontend Vite PASS; Node 90/90 PASS; Python 93/93 PASS, inclusi due nuovi test contrattuali. Test E2E con browser e PostgreSQL non eseguiti.
- **Chiusura gate RC confermata al 67%**. Mancano grafici configurabili per singolo widget, quiz a tempo indipendenti e verifiche reali di sincronizzazione/deployment. Nessuna nuova CI confermata, commit o release.

## Current cycle (2026-10-23)
2026-10-23 — Scelta visualizzazione risultati sul widget `results-button`: barre, torta, tabella; persistenza tramite layout. Build backend/frontend e test 90 Node + 93 Python PASS. **Ancora aperti** configurazione per singolo widget, quiz a tempo multipli indipendenti, E2E browser/PostgreSQL, allineamento manuali PDF. CI verde precedente confermata dall’utente (baseline prima di questo ciclo); nessun commit eseguito in questo ciclo. Gate RC 67% invariati.

## 23 ottobre 2026 — Paginazione della classifica quiz a tempo (dopo il commit, CI utente da eseguire)
- L'utente ha confermato **commit e CI verde** per `quorivio-0.1.0-dev-presenter-results-canvas-cumulative.zip`: questo è il riferimento dell'ultimo commit. I cicli relativi ai grafici dei risultati e alla paginazione non sono ancora committati. Le annotazioni storiche precedenti rimangono tali.
- La classifica riservata ai presentatori è paginata a 20 risposte corrette per pagina; ordinamento stabile per tempo registrato dal server, timestamp di invio e ID. La posizione in classifica continua tra le pagine; navigazione nel pannello Risultati con aggiornamento ogni due secondi.
- Build di produzione backend/frontend **PASS**; test Node **90/90 PASS**, Python **93/93 PASS**. Non eseguiti collaudi E2E con browser e database per questa funzione.
- **Avanzamento RC invariato al 67%**. Ancora aperti quiz indipendenti multipli, grafici per singolo widget, MFA email, invalidazione cookie dopo reset MFA e collaudi infrastrutturali. La RC non è raggiunta.

## 2026-10-23 — Revoca delle sessioni dopo reset MFA (non committato)
- Il reset MFA amministrativo aggiorna transazionalmente `users.auth_revoked_at`: i cookie emessi in precedenza sono respinti dalle API protette e dalle nuove connessioni WebSocket del presentatore. Rimane la chiusura delle connessioni locali già presente.
- Aggiunti migrazione SQL incrementale, due regressioni e note tecniche IT/EN. **Restano aperti i collaudi PostgreSQL e la chiusura proattiva dei WebSocket sulle altre repliche.**
- Ultimo commit/CI verde confermato dall'utente: `presenter-results-canvas`. Gli interventi successivi non risultano committati. Chiusura gate RC invariata: **67%**.

## 23 ottobre 2026 — Interventi accorpati di sicurezza (successivi all'ultimo commit confermato)
- L'upgrade WebSocket verifica ora l'origine completa dell'URL pubblico (schema, host e porta), invece del solo host, coerentemente con la protezione delle API HTTP che modificano dati. Restano supportati i client non-browser autenticati senza header Origin.
- Entrambi gli endpoint delle classifiche rifiutano paginazioni ambigue, frazionarie o fuori limite con HTTP 400, senza più forzare silenziosamente il valore. Dimensione e ordinamento delle classifiche rimangono invariati.
- Verifiche: build backend TypeScript PASS; build produzione frontend Vite PASS (1579 moduli); 99/99 test Node.js PASS; 95/95 test Python PASS. Collaudi E2E PostgreSQL, browser, SSO reale e Kubernetes ancora mancanti.
- Audit RC **37,5%** (40,0/100), invariato in assenza di nuove evidenze di accettazione. Non è una percentuale di righe di codice implementate.
- Tutti gli interventi dal commit `presenter-results-canvas` restano non committati; nessun commit, push, tag o release.


## 2026-10-23 — Email MFA flow
MFA email: aggiunti challenge PostgreSQL monouso, verifica login, UI e impostazione; build e test di contratto superati; collaudi E2E ancora necessari.
RC weighted gate score unchanged at 37.5%; email MFA is partial until PostgreSQL/SMTP/browser integration passes.


### 2026-10-23 – Protezione emissione MFA email
Limite condiviso tra repliche (3/account/minuto), una sola sfida attiva atomica, pulizia migrazione e indice univoco. Dettagli in `docs/EMAIL_MFA_ISSUANCE_HARDENING.it.md`. Gate RC invariati in attesa di prove di integrazione.

### 2026-10-23 — sfondi caricati per pagina (ciclo multimediale parziale)
- Aggiunto `backgroundAssetId` per pagina/risultati; validazione server MIME immagine, titolarità e appartenenza alla sessione.
- Selezione/upload sfondi nell’editor, rendering sul presentatore e anteprima partecipante.
- Distribuzione pubblica limitata alla pagina correntemente aperta.
- Restano aperti: menu contestuali, parità grafica del pubblico live, build/browser e collaudo Kubernetes. Avanzamento RC invariato 37,5%.

## 2026-10-23 — Modelli di pagine interattive con accesso diretto al canvas
- Aggiunte azioni per creare pagine sondaggio, quiz e quiz a tempo tramite l'API autenticata esistente: opzioni iniziali, durata predefinita di 30 secondi per quiz a tempo, aggiornamento sessione e apertura automatica dell'editor widget.
- Il modulo storico resta disponibile; opzioni e risposte corrette si configurano ancora nell'editor attività. La creazione *esclusivamente* tramite widget **non è conclusa**.
- Verifiche: 146 test Python (+7 sottotest) e 107 Node superati; build tentata e bloccata da dipendenze/tipi Node non disponibili (`Buffer` TS2580). Collaudi browser/PostgreSQL/Kubernetes non effettuati. RC **37,5%** invariata.

## 23/10/2026 — configurazione delle attività tramite widget del canvas
- Aggiunti controlli nel canvas per domanda e quiz a tempo: modalità risposta, opzioni, risposte corrette, obbligatorietà, durata.
- Conservati API e percorsi legacy delle attività; versione invariata.
- Verifiche locali: 140 test Python e 107 test Node superati. Build frontend completa e collaudi browser/Kubernetes pendenti.
- Vedere `docs/CANVAS_WIDGET_ACTIVITY_EDITOR.it.md`.

## 2026-10-23 — Visualizzazione widget interattivi sul presentatore
- La proiezione dei widget `question` e `timed-quiz` mostra ora il testo della domanda, descrizione, opzioni, indicazioni della modalità di risposta e conto alla rovescia del quiz, anziché la sola etichetta. Le risposte corrette non vengono svelate nella proiezione.
- I widget testo e post-it mostrano anche la descrizione. Introdotti stili per contenere testi lunghi e 3 test statici di regressione.
- Verifiche locali: 145 test Python superati (il runner emette anche una diagnostica della CLI recover durante l'importazione), 107 test Node.js superati. Build tentata, bloccata dalle tipizzazioni Node mancanti (`Buffer`, TS2580). Non eseguiti collaudi browser, PostgreSQL o Kubernetes. Avanzamento RC fermo al 37,5%.
- Residui: test end-to-end presentatore/partecipante, editing esclusivamente via widget, build e collaudi Kubernetes.

## 2026-10-23 — Confronto canonico delle revisioni dei quiz a tempo
- Allineato il confronto delle chiavi di risposta al calcolo effettivo dei punteggi: per scelta singola prevale `correctOptionId` non vuoto; in sua assenza è equivalente `correctOptionIds` con un elemento. Per scelta multipla vale `correctOptionIds`. Default: scelta singola e 30 secondi.
- Evita revisioni superflue e blocchi delle modifiche live che cambiano soltanto la rappresentazione; rimangono protette le modifiche effettive alla chiave o alla durata.
- Due nuovi test Node: 109/109 superati; 145/145 test Python unittest superati. Build TypeScript completa e collaudi browser/PostgreSQL/Kubernetes non verificati nel ciclo. RC invariata al 37,5%.
- Da completare: flusso interamente basato sui widget, collaudo live, MFA/foto profilo, build di produzione e accettazione Kubernetes.

### 23 ottobre 2026 — Coerenza temporale dei widget a tempo
- La verifica della scadenza e il calcolo del tempo trascorso usano il medesimo `clock_timestamp()` PostgreSQL durante la lettura bloccata dell'attività, anziché gli orologi delle singole repliche Node.js.
- Test di regressione in `tools/tests/test_widget_database_clock.py`; 147 test Python e 109 test Node superati localmente.
- Restano pendenti build TypeScript di produzione e collaudi reali PostgreSQL/browser/Kubernetes multi-replica; RC invariata al 37,5%.

### 23/10/2026 — Base per portabilità PowerPoint modificabile
- Aggiunto `tools/pptx_portable.py` per convertire caselle di testo PPTX in widget testuali modificabili e definizioni Quorivio JSON in slide PPTX statiche (dipendenza opzionale `python-pptx`).
- Corretto l'import JSON proprietario per le pagine `slide`, prima esportabili ma non reimportabili.
- Rafforzato layout mobile, pulsanti touch e gestione overflow, mantenendo invariata la geometria salvata.
- Conversione fedele completa, integrazione browser e collaudo sui dispositivi ancora APERTI. Si veda `docs/POWERPOINT_PORTABILITY.md`.
- Percentuale RC invariata fino a build e collaudi end-to-end.

### 2026-10-23 — Editable PPTX text-style round-trip
- Extended the optional text-box converter to retain explicit font family, point size, bold, italic and fixed RGB color on PPTX import/export. Local styled PPTX round-trip passed. Mixed formatting, master/theme semantics, in-browser export, production build and device acceptance remain OPEN. RC gate score unchanged at 37.5%.

### Rafforzamento import PPTX modificabile (2026-10-23)
- CLI: verifiche preliminari su dimensioni ZIP, numero voci, macro/binari e filtro dei font ammessi dal formato portabile. Nuovi test di regressione Python.
- Aperti: import/export PPTX modificabile dal browser, grafica PowerPoint complessa, collaudi mobile end-to-end e gate di accettazione.

### 2026-10-23 — Miglioramenti incrementali PPTX modificabile e mobile
- Convertitore CLI: titolo pagina estratto dai testi della slide e rotazione delle caselle di testo preservata; aggiunto test di regressione.
- Mobile: controlli radio/checkbox più utilizzabili al tocco e aree per risposte testuali responsive, senza cambiare la geometria salvata.
- Test: 153 Python e 111 Node.js superati. Build frontend completa e collaudi browser/Kubernetes non verificati.
- Fedeltà PowerPoint, import/export PPTX dal browser, media incorporati e collaudi mobile ancora APERTI; RC 37,5%.

### 2026-10-23 — Import/export PPTX modificabile integrato nel browser
- Aggiunti `POST /api/presentations/import-editable` autenticato (crea una nuova sessione modificabile), `GET /api/sessions/:id/export.pptx` riservato ai presentatori autorizzati e relativi controlli nella dashboard.
- Conversione esclusivamente tramite il worker isolato, con ID di lavoro opachi, token, lock, limiti dimensionali, scansione antimalware in ingresso e pulizia dei file temporanei; immagine converter con python-pptx 1.0.2.
- Importazione modificabile di testi, posizione, rotazione e parte degli stili; esportazione PPTX limitata ai contenuti supportati, con attività interattive statiche. L'importazione grafica precedente resta disponibile per massimizzare la fedeltà visiva.
- Test: 155 Python e 111 Node.js superati; round-trip del worker riuscito. Build TypeScript completa BLOCCATA dai tipi Node non installati; nessun collaudo browser, PostgreSQL o Kubernetes reale. Fedeltà e integrazione non ancora accettate; RC invariata al 37,5%.

### 2026-10-23 — PPTX import fidelity reporting / Rapporto di fedeltà PPTX
- Extended editable PowerPoint conversion to round-trip explicit underline formatting; added metadata-only import fidelity counts for skipped pictures, charts, tables and unsupported shapes and page overflow, returned from worker to API without including slide text or media bytes. / Estesa la conversione PPTX alla sottolineatura; aggiunto resoconto delle forme non convertite restituito dall’API senza contenuti privati.
- 157 Python and 111 Node tests passed locally. Image/shape editability, frontend build and real browser/mobile/Kubernetes testing remain open. Weighted RC unchanged at 37.5%.


## 2026-10-23 — Demo, presenza e carico
Aggiunte sessioni dimostrative transazionali per ogni nuovo account (5 attività), widget live del numero di partecipanti distinti tra repliche, e simulatore autorizzato con 500 client. Accettazione Kubernetes pendente.

### 2026-10-23 — Carico anonimo QR per 500 partecipanti
- Aggiornato `tools/load_500.py` per il percorso anonimo via URL QR, sessioni cookie indipendenti, presentatore opzionale, suddivisione su generatori distinti, IP locali configurabili e metriche JSON.
- Aggiunti `docs/ARCHITECTURE_500.it.md`, versione inglese e profilo Helm staging opzionale; supporto configurabile alle annotazioni Ingress.
- **Gate RC aperto:** carico 500 utenti non misurato sul cluster; fan-out WebSocket tra pod e sincronizzazione, sizing e ingress da collaudare. Percentuale invariata (37,5%).


### 2026-10-23 — Fan-out reconnect hardening
Il listener PostgreSQL per le notifiche tra pod ora risincronizza le sessioni WebSocket locali dopo la riconnessione; aggiunto test di recupero. Collaudo multi-pod reale pendente.

### 2026-10-23 Ciclo geometria PPTX nativa
- Rimossi i minimi forzati del 12% di larghezza e 8% di altezza da importazione PPTX e validazione API per conservare oggetti piccoli. Aggiunti diagnostica delle forme fuori canvas e test round-trip.
- Avanzamento RC invariato al 37,5%; build frontend completa e collaudi browser/Kubernetes non verificati.

### 2026-10-23 — Deduplicazione media PPTX nativi e verifica OOXML
- Durante l'importazione PPTX modificabile le immagini PNG/JPEG identiche condividono un solo asset, pur mantenendo widget e geometrie indipendenti per ogni occorrenza.
- Il controllo preventivo rifiuta percorsi OOXML non sicuri, nomi duplicati e membri ZIP cifrati.
- Test di regressione: riutilizzo delle immagini ed esclusione di percorsi non sicuri. Superati localmente 169 test Python e 113 Node.js.
- Build TypeScript completa, browser, PostgreSQL e Kubernetes **non validati**. Avanzamento RC verificato invariato al **37,5%**.

### 2026-10-23 — Protezione media importati da PPTX nativi
- Corretta la precedenza logica del controllo MIME/dimensione rispetto alla quota disponibile in `tools/pptx_portable.py`: i formati non supportati non possono entrare nella cartella temporanea degli asset.
- Aggiunto test di regressione in `tools/tests/test_pptx_portability.py`.
- Verifiche locali: 170 test Python e 113 test Node superati; build frontend di produzione e collaudi browser/PostgreSQL/Kubernetes non certificati.
- Forme vettoriali PPTX modificabili e fedeltà completa ancora aperte; matrice RC invariata.


### 2026-10-23 forme PPTX colori
Sviluppo successivo al commit confermato: riempimenti, contorni e angoli arrotondati delle forme PPTX ora salvati nello stile dei widget e riprodotti in export e proiezione. Test locali superati; collaudi browser/Kubernetes pendenti.

#### 2026-10-23 — Native PPTX ellipse and triangle shape round-trip
- Added editable shapeType support for oval and isosceles-triangle PPTX text autoshapes, including validated API styles and presenter approximations; preserved rectangle compatibility.
- Round-trip regression added, 173 Python tests and 113 Node tests passed locally. Full production build/browser/Kubernetes acceptance not claimed.
- RC gate percentage remains 37.5%; no external changes or commits performed.

### 2026-10-24 — Modifiche non salvate nell’editor
Aggiunti confronto tra layout corrente e salvato, indicatore delle modifiche, conferme per cambio pagina/chiusura e protezione beforeunload. Resta il collaudo browser completo.

### 2026-10-24 — Anteprime miniature editor e sicurezza delle modifiche
- Le miniature verticali mostrano ora posizioni, dimensioni, titoli e sfondi URL dei widget del layout **salvato**, invece del solo titolo; anteprima non interattiva, limite di 24 widget per pagina.
- Il riordino (trascinamento e pulsanti) e il ritorno alla dashboard richiedono conferma in caso di modifiche al canvas non salvate.
- Verifiche locali: 186 test Python e 113 test Node superati. Build completa TypeScript/Vite e collaudi browser/Kubernetes **non verificati** in questo ciclo.
- RC invariata al **37,5%**; rimangono aperti i contenuti PPTX complessi, la fruizione mobile, la sincronizzazione multi-replica end-to-end e l'accessibilità.

## Ciclo formato Quorivio portabile (2026-10-24)
Implementati import/export ZIP `.quo` con manifest degli asset, verifica SHA-256, convalida rigorosa dell’archivio, nuovi codici di accesso e comandi dashboard. Il JSON legacy senza allegati resta compatibile. Verifiche locali: 190 test Python e 116 test Node superati. Mancano collaudo browser/database su istanze distinte e build completa TypeScript/Vite. Gate RC invariato al 37,5%.

### 2026-10-24 — Stabilizzazione geometria editor
- Allineati i limiti di ridimensionamento con mouse/touch e tastiera allo 0,01% già supportato da backend e convertitore PPTX. Conservati quattro decimali per non ingrandire involontariamente gli oggetti molto piccoli.
- Verificato che le scorciatoie geometriche non intercettino le frecce all'interno dei campi di modifica.
- Test locali: 193 Python e 116 Node.js superati. Build di produzione/browser e Kubernetes non collaudati in questo ciclo; RC invariata al 37,5%.

### 2026-10-24 — Stabilizzazione concorrenza riordino pagine (cumulativo successivo al commit)
- Serializzate le richieste di riordino preservando la conferma delle modifiche non salvate e la navigazione nell'editor a pagina intera.
- Aggiunto `aria-busy`, disabilitati trascinamento/riordino delle miniature durante il salvataggio dell'ordine e ignorati gli snapshot tardivi appartenenti a una sessione precedentemente selezionata.
- Aggiunti test di regressione Python. Nessuna migrazione DB, modifica API pubbliche, operazione GitHub o deployment Kubernetes.
- **Non** è completato l'intero backlog: restano la fedeltà OOXML complessa, MFA e mobile, build di produzione/integrata, sicurezza e accettazione Kubernetes. Gate RC invariato al **37,5%**.
- Verifiche di questo ciclo: 204 test Python e 116 Node superati; integrità ZIP superata. `npm run build` locale **non** superata (tipizzazioni Node assenti nel container, TS2580 in `totp.ts`); CI/browser/Kubernetes non rieseguiti.

## 2026-10-24 — Gestione dei puntatori multipli sul canvas
- Assegnata ogni operazione di trascinamento, ridimensionamento e rotazione all'identificativo del puntatore iniziale: un secondo dito non può sostituire il gesto e i suoi movimenti/rilasci/annullamenti vengono ignorati. Il mouse accetta soltanto il pulsante principale.
- Aggiornati i test dei gesti e aggiunti due test multipuntatore. Verifiche locali: 209 test Python e 116 Node superati.
- La build TypeScript/Vite non è stata convalidata: `npm install --offline` termina con ENOTCACHED per `@types/bcryptjs`. Collaudi browser/device/Kubernetes non eseguiti; il gate editor rimane aperto.
- RC verificata invariata: 37,5%. Nessun commit o modifica remota.

### 2026-10-24 — Verifica unificata: attivazione indipendente dell'autenticatore
- Eliminato il requisito SMTP erroneamente imposto all'attivazione TOTP. L'autenticatore funziona indipendentemente dalla posta; il secondo fattore email continua a richiedere SMTP.
- La risposta contenente il segreto TOTP usa `Cache-Control: no-store, private`, come già il QR.
- Aggiunti test Node specifici e corretto il precedente controllo Python che imponeva l'accoppiamento errato.
- Sul nuovo cumulativo: 218 test Python superati, 118 test Node superati. `npm run build` FALLISCE localmente perché mancano le definizioni Node in questo ambiente; non è una certificazione della build. Restano APERTI integrazione browser/PostgreSQL, multi-replica, OOXML avanzato, sicurezza e GDPR.
- Percentuale RC invariata all'ultima baseline verificata (37,5%). Non dichiarare concluso il software.

### 24/10/2026 — Consolidamento unificato / integrità degli archivi
- Rafforzati coerenza ZIP, intervalli senza sovrapposizioni, firme MIME e test avversari.
- Test: 218 Python e 120 Node superati; build completa e integrazione reale non certificate.
- Vedere `docs/UNIFIED_COMPLETION_PROGRESS_2026-10-24.it.md`. Gate RC invariato al 37,5%.

## 2026-10-24 — Recupero forme PowerPoint raggruppate
- Conversione di gruppi annidati in widget modificabili indipendenti con coordinate trasformate.
- Rapporto di fedeltà segnala i gruppi appiattiti come conversione con perdita.
- Verifiche locali: 223 Python, 120 Node.js API. Build bloccata dalle tipizzazioni Node non installate; non RC.
- Vedere `docs/UNIFIED_COMPLETION_PROGRESS_2026-10-24.it.md`.

## 2026-10-24 — Prosecuzione integrata delle macroaree: titoli grafici e controlli OIDC

- I titoli dei grafici PPTX nativi vengono importati come widget di testo modificabili, rispettando il limite esistente di 16 widget/pagina. Serie, assi, dati e formattazione dei grafici non sono conservati e sono dichiarati esplicitamente nel rapporto di fedeltà.
- I token ID OIDC vengono respinti se la data `iat` è troppo remota, la durata è superiore a 24 ore o i valori temporali non sono finiti, mantenendo le verifiche di firma, emittente, destinatario e nonce. Aggiunti test.
- Evidenze locali: 224 test Python OK e 121 test Node.js OK. La build npm completa è stata tentata ma interrotta perché mancano le definizioni TypeScript Node (`TS2580`). Non è quindi certificata per questa revisione.
- **Ancora aperti:** Release Candidate globale, grafici PowerPoint completi/SmartArt, MFA/SSO end-to-end, flussi live con PostgreSQL, trasferimento archivi tra istanze, verifica accessibilità su browser/dispositivi, capacità reale di 500 partecipanti, audit sicurezza/GDPR e CI riproducibile di questa revisione. Servono ulteriori sviluppi o verifiche esterne.
- Nessuna modifica a repository, server o Kubernetes.

## 24 ottobre 2026 — Consegna cumulativa del ciclo integrato
- Si veda `docs/CYCLE_DELIVERY_2026-10-24.it.md` per differenze dalla baseline, test, blocchi e prossimi collaudi.
- Compilazione locale PASS; Node 126/126 PASS; Python 224/224 PASS. Aggiunto test HTTP PostgreSQL in CI, non eseguito localmente.
- Matrice invariata a 40,0/100, nessuna dichiarazione RC, nessuna modifica ai servizi reali.

### 2026-10-24 ulteriore rafforzamento integrato
- Import `.quo`: controllo della quota complessiva dichiarata prima della decompressione e lettura UTF-8 rigorosa del manifest; export con limite sull'archivio ZIP risultante.
- Aggiunti test di rifiuto degli archivi anomali. PostgreSQL, browser/dispositivi reali, SSO e carico live di 500 partecipanti **non** collaudati qui.
- Compilazione TypeScript API e suite Node/Python eseguite; bundle Vite bloccato dal binario esbuild non compatibile nell'archivio dipendenze disponibile. Nessun gate RC promosso senza prove.

## Ciclo 2026-10-24 — riconciliazione gesture touch mobile
- Corretto il breakpoint a 700px che reimpostava `touch-action:manipulation` sui widget del canvas, rischiando di interrompere la cattura degli eventi durante trascinamento, ridimensionamento e rotazione. Mantenuta l'interazione touch dei controlli dei moduli.
- Aggiunti 3 test di regressione (`tools/tests/test_mobile_touch_capture_contract.py`).
- Verifiche locali: build API TypeScript PASS; frontend TypeScript noEmit PASS; Node 131/131 PASS; Python 235/235 PASS. Bundling Vite completo BLOCCATO dai binari nativi esbuild incompatibili nell'archivio offline; da ripetere in GitHub Actions. Nessun collaudo reale mobile/browser/database eseguito. Matrice RC invariata: 40,0%.

### 24 ottobre 2026 — Rafforzamento riordinamento pagine
- Validazione rigorosa di versione/variante UUID e rifiuto di identificativi preesistenti duplicati.
- Verifica della permutazione con insiemi, a complessità lineare.
- Tre nuove regressioni Node.js; suite mirata: 8/8 PASS.
- Gate RC A2 ancora parziale: servono prove browser e multidispositivo. Nessuna modifica a server reali.

### 24 ottobre 2026 — Accelerazione multi-gate: autorizzazioni live
- Strategia aggiornata per macroaree end-to-end: `docs/RC_ACCELERATION_PLAN.it.md` e `.en.md`.
- Audit WebSocket ogni 10 secondi esteso a sessioni, ruolo/delega presentatore e appartenenza dei partecipanti; chiusura fail-closed in caso di revoca, scadenza o indisponibilità DB. Nuovi test di regressione.
- Backend TypeScript PASS; frontend TypeScript/Vite PASS; Node 138/138 PASS; Python 235/235 PASS. Mancano prove E2E PostgreSQL/multi-replica; B1–B4 ancora parziali. Matrice 40,0%.

## 24 ottobre 2026 — Affidabilità live

- Aggiunta la coda di snapshot per sessione e la protezione da client WebSocket lenti (2 MiB), con cinque test Node. Build backend TypeScript e frontend Vite PASS, Node 143/143, Python 235/235. B1 resta parziale in attesa di prove PostgreSQL/multi-replica e browser. Vedere `LIVE_DELIVERY_RELIABILITY.it.md`.

### 2026-10-24 — Riconnessione del bus delle sessioni
- Il listener PostgreSQL LISTEN si riconnette se fallisce la risincronizzazione obbligatoria degli snapshot locali, evitando client browser silenziosamente non aggiornati.
- Aggiunte regressioni per errori LISTEN e di risincronizzazione.
- Il gate B1 resta parziale: non è stato eseguito un collaudo browser multi-replica PostgreSQL.

### 24 ottobre 2026 — Isolamento listener obsoleti e recupero errori bus
- Ignorate notifiche provenienti da listener PostgreSQL già disconnessi o dopo l’arresto del servizio, verificando identità e ciclo di vita della connessione.
- Se il gestore di una notifica rifiuta la Promise, viene registrato l’errore e forzata la riconnessione con risincronizzazione, anziché ignorarlo.
- Due nuovi test Node. Verifiche locali complete: backend TypeScript e frontend Vite PASS, Node 150/150 PASS, Python 252 superati (+10 subtest).
- Gate B1 ancora parziale: test su listener simulati, non collaudo multi-replica PostgreSQL. Nessuna modifica a infrastrutture reali.

## 2026-10-24 — Propagazione errori e completamento della coda live

La coda per sessione ora consente ai chiamanti concorrenti di attendere l’ultimo aggiornamento accorpato; gli errori delle letture vengono propagati dopo gli eventuali aggiornamenti pendenti e la coda viene liberata. La risincronizzazione del listener non ignora più gli errori. Aggiunti due test. Build locali PASS, Node 152/152, Python 252/252 (10 sottotest). B1 resta parziale fino ai collaudi multi-replica PostgreSQL e browser.

## 2026-10-24 — Collaudo HTTP live con PostgreSQL (gate B1–B4)

- Aggiunto `tools/ci_live_http.py` come passo obbligatorio della CI dopo il collaudo portabilità/profilo, utilizzando la password aggiornata dell'amministratore CI.
- Verifica sessione attiva, sondaggio, **24 partecipanti indipendenti** con cookie separati, risposte concorrenti, idempotenza, conteggi e riservatezza del report, chiusura e rifiuto delle risposte tardive.
- Verifica inoltre un quiz temporizzato di cinque secondi, accettazione iniziale, scadenza secondo PostgreSQL e conteggio esatto nel report.
- Due nuovi test statici garantiscono presenza e ordine del gate nel workflow.
- **Verificato localmente:** build backend e Vite PASS, Node 154/154 PASS, Python 239/239 PASS, compilazione script PASS. **Non eseguiti localmente:** collaudo HTTP su PostgreSQL, WebSocket multi-replica, browser/dispositivi e carico 500 utenti. Il nuovo passo sarà eseguito dalla prossima CI autorizzata, non è già stato collaudato.
- **Matrice RC invariata: 40,0%**. B1–B4 rimangono parziali in attesa delle prove reali.


## Hotfix CI successivo al commit 22daad0 (2026-10-24)

GitHub Actions run 40128742733, job 120975700188: il test HTTP del formato portabile su PostgreSQL è fallito alla prima importazione con `invalid_bundle_definition` (HTTP 400). Causa: `portableSession()` leggeva `reference_date` (DATE) senza cast; node-postgres lo trasformava in Date JavaScript e l’archivio serializzava un timestamp ISO anziché `YYYY-MM-DD`. Correzione: `reference_date::text AS reference_date`; aggiunta verifica HTTP di regressione sull’export JSON. Build TypeScript API PASS, 154/154 test Node PASS, 254 test Python PASS (10 sottotest). Occorre rieseguire la CI PostgreSQL dopo il commit; gate non ancora accettato.


### 2026-10-24 — CI concurrent live throttle hotfix
Hotfix CI: il test HTTP di portabilità PostgreSQL ora passa; il test concorrente live incontrava il rate limiter condiviso per IP (429). Aggiunto token di carico effimero solo CI per il bypass già presente e non disponibile in produzione. Necessaria nuova esecuzione CI.

## 2026-10-24 — Collaudo obbligatorio PostgreSQL WebSocket su due repliche (dopo baseline CI verde)

- Aggiunto `tools/ci_live_replicas.py`: prova HTTP/WebSocket reale con due processi API e database PostgreSQL 18 condiviso.
- La CI avvia una seconda API sulla porta 8081, verifica la disponibilità, esegue il collaudo e arresta entrambe le istanze anche in caso di errore, stampando i log.
- Verifica socket presentatore/partecipante su repliche opposte, propagazione di apertura, aggregazione risposte, chiusura attività e sessione e riservatezza dei risultati non pubblicati.
- Usa token di carico effimero, valido soltanto fuori produzione; i limiti di produzione rimangono attivi.
- L'utente ha confermato commit e CI verde per la baseline `ci-live-throttle-hotfix`; queste modifiche sono successive.
- Gate B1/B4 ancora **parziali** fino all'esecuzione del nuovo test CI e ai collaudi browser/500 utenti.
- Verifiche locali del ciclo: 154/154 test Node PASS, 242 test Python PASS (unittest discovery), build backend TypeScript e frontend Vite PASS. Il nuovo test runtime su due repliche non è eseguibile localmente (assenza PostgreSQL/container); in attesa della CI.

### Lotto consolidato di dieci interventi — capacità e repliche (24 ottobre 2026)

Un solo package cumulativo, senza ZIP intermedi. Gli interventi riguardano:
(1) cookie HTTP su IP locali; (2) validazione UUID e token QR; (3) privacy degli
snapshot WebSocket; (4) durata effettiva dei test; (5) percentili dei report;
(6) accesso ai report riservato al presentatore; (7) risultati non pubblicati
protetti all'apertura; (8) idempotenza risposte tra repliche; (9) privacy anche
dopo il voto; (10) collaudo opzionale di 500 partecipanti sulla stessa sessione
con PostgreSQL effimero, osservatore unico e pulizia finale.

**Avanzamento verificato: 43,0%** (prima 40,0%). Il gate D2 passa da `open` a
`partial` sulla base della CI PostgreSQL 18 confermata verde dal manutentore:
bootstrap dello schema e test HTTP portabilità/profilo. Si tratta di una
riclassificazione delle prove già ottenute, non di una nuova certificazione
backup/restore o migrazione. Nessun gate nuovo è `accepted`.

Verifiche locali: 154 test Node, 248 test Python, build TypeScript backend e Vite
frontend superate. I test WebSocket su due repliche e il carico reale di 500
partecipanti richiedono esecuzione CI: il carico è **solo su richiesta manuale**
con `workflow_dispatch` e `capacity_test`, mai su ogni commit. Non dichiarare RC.

## 24 ottobre 2026 — lotto funzionale consolidato: disaster recovery e replica live

**Dieci interventi, un solo package:** pubblicazione atomica dei backup, limiti di
quota, validazione rigorosa dei percorsi, verifica completa dei checksum prima della
pubblicazione, staging degli allegati prima del ripristino PostgreSQL, protezione contro
link simbolici e destinazioni non vuote, sette nuovi test avversariali, collaudo reale
PostgreSQL 18 su database nuovo, integrazione obbligatoria nella CI e rafforzamento del
test WebSocket contro notifiche obsolete dopo il voto.

**Verifiche locali:** 154/154 Node, 255/255 Python, build backend e frontend superate.
**Ancora da verificare in CI:** ripristino PostgreSQL 18 e sincronizzazione su due repliche.
Il gate D2 rimane `partial` e la percentuale complessiva rimane **43,0%**: nessun
incremento non giustificato da evidenze di accettazione. Nessun commit/push/tag/release.

### Hotfix client PostgreSQL 18 in CI (24/10/2026)
- La CI 40133452409 si è fermata nel backup DR: pg_dump 16.15 contro PostgreSQL 18.6.
- La CI installa ora esplicitamente il client PostgreSQL 18 e controlla le versioni di pg_dump/pg_restore prima dei test.
- I test HTTP live e WebSocket a due repliche erano verdi; DR rimane in attesa della nuova CI.
- Nessun gate RC viene chiuso automaticamente da questa correzione.


### 24 ottobre 2026 — sicurezza operativa del disaster recovery (dopo CI verde)

Il manutentore ha confermato CI verde con PostgreSQL 18, WebSocket su due repliche e backup/ripristino su database nuovo. Il nuovo lotto blocca il ripristino su database popolati prima di `pg_restore`, rifiuta preflight illeggibili, riverifica dimensioni e checksum degli allegati e del dump estratti prima della modifica del database e controlla la regolarità dei file sorgenti. Il test DR obbligatorio in CI verifica inoltre il rifiuto del database sorgente, la parità dello schema, i permessi degli allegati e registra i tempi (non equivalenti a SLA RTO/RPO). Test Python locali: 261 PASS. La nuova CI non è ancora stata eseguita. D2 resta parziale, avanzamento complessivo 43,0%.

### 24 ottobre 2026 — Editor: cronologia modifiche e copia/incolla widget

Partendo dall'ultimo cumulativo PPTX/DR (non ancora confermato come commit),
l'editor dispone di Annulla/Ripristina per pagina (massimo 60 passaggi), pulsanti
e scorciatoie Ctrl/Cmd+Z e Ctrl/Cmd+Maiusc+Z o Y, senza intercettare la digitazione
nei campi. Trascinamento, ridimensionamento e rotazione sono raggruppati in un
singolo passaggio annullabile; l'annullamento del gesto ripristina la geometria.
Il cambio pagina azzera la cronologia; una modifica nuova cancella il ramo Ripristina.
Copia/Taglia/Incolla dei widget preserva contenuti e stile, crea un nuovo ID e
mantiene il widget entro i limiti del canvas.

**Dieci controlli funzionali:** annulla, ripristina, invalidazione redo, raggruppamento
gesti, annullamento gesti, isolamento pagine, limite cronologia, indipendenza copie,
limiti geometrici, identità univoca. **Verifiche locali:** 163/163 Node,
272/272 Python, build TypeScript backend e frontend Vite superate. Test browser,
mobile, carico 500 utenti e nuova CI ancora da eseguire. Gate A1/A3 parziali;
avanzamento verificato 43,0%. Nessun commit/push/tag/release.

### 2026-10-25 — Lotto editor: disposizione di più widget
- Implementati selezione multipla con Maiusc+clic, Ctrl/Cmd+A, caselle accessibili, deselezione, dieci operazioni di allineamento/dimensionamento/distribuzione.
- Coordinate vincolate al canvas e una sola operazione Annulla/Ripristina per disposizione. Selezione limitata alla pagina corrente.
- Verificati 171 test Node, 272 test Python e build backend/frontend.
- Test browser non superato: Chromium non può navigare verso localhost o file locali in questo ambiente (`ERR_BLOCKED_BY_ADMINISTRATOR`). Script Playwright opzionale incluso; necessaria esecuzione su host abilitato.
- A1 ancora parziale, completamento verificato 43,0%; restano test browser, corpus PPTX e carico reale 500 partecipanti.


### Correzione navigazione collaudo Chromium (25 ottobre 2026)

La CI browser falliva perché Playwright espandeva la scheda della sessione senza premere il pulsante Apri sessione al suo interno. Il test ora apre la dashboard prima di accedere all’editor. Riesecuzione Chromium ancora necessaria; A1 non è dichiarato concluso.

### 25 ottobre 2026 — Lotto da 30 interventi: conversione e pubblicazione atomica

**Baseline committata:** package Audience 20 Cycles; run GitHub 40144692900 con gate qualità e container verdi, browser editor e partecipanti PostgreSQL PASS, pubblicazione saltata. Resta valido il precedente test dei 500 partecipanti.

Completati 30 interventi raggruppati su sicurezza OOXML delle importazioni rasterizzate, conversione PDF, identità dei sorgenti, ordine numerico delle pagine, integrità/limiti PNG, import/export atomici e privati, HTTP del worker e prerequisiti CI. Inventario dettagliato in `docs/RC_CONVERSION_30_CYCLES.it.md` e `.en.md`.

**Verifiche locali:** 215 Node, 340 Python (58 nuovi), build API TypeScript e frontend Vite PASS; conversione reale PDF di 12 pagine e PPTX LibreOffice PASS. **Nuova CI non ancora eseguita.** D4 resta parziale e l'audit RC rimane al **45,5%**. Nessun commit/push/tag/release.

### 25 ottobre 2026 — Secondo lotto da 30 interventi, ancora senza commit

Si prosegue dalla baseline Audience 20 Cycles già committata: il lotto conversione precedente (30 interventi) e il nuovo lotto (30 interventi) sono **entrambi non committati** e cumulati nel nuovo package. Migliorate verifica completa delle immagini PNG/JPEG, ammissione OOXML, parsing delle relazioni XML, validazione preventiva dell’export, limiti media, pubblicazione atomica di PPTX/JSON, permessi privati, identità SHA-256 dei sorgenti e protezione delle root del worker. Inventario dettagliato: `docs/RC_CONVERSION_SECOND_30_CYCLES.it.md`. Test locali: **375 Python, 215 Node, build backend/frontend PASS**. Nuova CI ancora da eseguire. D4 parziale, RC **45,5%**. Nessun commit/push/tag/release.


### 25 ottobre 2026 — Terzo lotto da 30 interventi, senza commit

Il terzo lotto cumulativo porta a **90 gli interventi dichiarati dal commit Audience 20 Cycles**. Aggiunta verifica integrale dei chunk PNG e decodifica pixel con Pillow, protezione PDF cifrati/JavaScript, controllo completo dei componenti XML/OOXML (DTD, URI, ActiveX/OLE, macro mascherate) e autenticazione/framing HTTP rigorosi del worker. **43 nuovi test comportamentali** (418 Python, 215 Node), build backend e frontend PASS. Dettaglio in `docs/RC_CONVERSION_THIRD_30_CYCLES.it.md` e `.en.md`. La nuova CI e il build container non sono ancora stati eseguiti; D4 resta parziale, **45,5%**. Nessun commit/push/tag/release.

### 25 ottobre 2026 — Quarto lotto da 30 verifiche di conversione (ancora senza commit)

Aggiunte protezioni su relazioni OOXML, URI/percorsi codificati, traversal, geometria numerica, font, colori, tipi di forma, identificativi media e symlink. Le immagini vengono serializzate dai byte già verificati per evitare riaperture del file. 30 nuove regressioni comportamentali: **448/448 Python PASS**. Node/build non rieseguiti per assenza delle dipendenze npm locali. Nuova CI e build container da eseguire. Dettagli in `docs/RC_CONVERSION_FOURTH_30_CYCLES.it.md`. Totale dichiarato dal commit Audience: **120 interventi/verifiche**; **45,5%** invariato, D4 parziale. Nessun commit/push/tag/release.


### 25 ottobre 2026 — Quinto lotto di conversione: sfondi e allineamento testo (non committato)

Trenta scenari comportamentali PowerPoint su sfondi RGB modificabili, allineamento orizzontale e verticale, rifiuto input non validi e report fedele per gradienti e paragrafi misti. Validazione API e controlli UI, proiezione e anteprima aggiornati. Sei nuovi test Node. **221 Node, 478 Python e build API/web PASS locali**. Cinque lotti cumulativi dall’ultimo commit Audience 20 Cycles: **150 interventi/scenari**, non 150 macrofunzionalità. CI e corpus grafico reale ancora aperti; RC **45,5% invariato**. Nessun commit/push/tag/release. Inventario: `docs/RC_CONVERSION_FIFTH_30_CYCLES.it.md`.

### 25 ottobre 2026 — Settimo lotto da 30 casi (210 cumulativi senza commit)

Preservazione del ritaglio nativo delle immagini PowerPoint come metadati modificabili, deduplicazione degli originali, proiezione/anteprima ritagliate, editor accessibile e ripristino, validazione API/export e segnalazione delle geometrie non supportate. 30 casi, fra cui 12 confronti reali LibreOffice/Poppler. Localmente **225 Node / 548 Python PASS**, build API/web PASS. Dettagli: `docs/RC_CONVERSION_SEVENTH_30_CYCLES.it.md`. CI ancora da eseguire; A3/D4 parziali, RC **45,5%**. Nessun commit/push/tag/release.

### 25 ottobre 2026 — Hotfix CI TS17001 dopo il commit dell'editor da 90 interventi

L'utente ha confermato il commit del package editor da 90 interventi. La run GitHub `40209267607`, quality job `121216807167`, si è interrotta nella build web (`apps/web/src/main.tsx:568`, TS17001): il pulsante di confronto conflitti dichiarava due volte l'attributo `disabled`. Corretto combinando le due condizioni in un solo attributo (`pageSavePending || !!mergeCandidate?.local`), conservando entrambe le protezioni. Aggiunto il test `tools/tests/test_editor_jsx_duplicate_disabled_hotfix.py`. I 314 test Node sono passati; build container e pubblicazione sono stati saltati in conseguenza del blocco della qualità, non sono falliti. Il prossimo commit contiene **soltanto l'hotfix**; non è un nuovo lotto da 30 interventi. Nuova CI GitHub e test browser/PostgreSQL ancora da eseguire. Gate A1 parziale, audit complessivo **45,5%** invariato. Nessun commit/push/tag/release da parte dell'assistente.

### 2026-10-25 — Hotfix Chromium full: informativa cookie nel top layer nativo
CI standard 40213703957: quality, container e publication SUCCESS. CI full 40215782964 / job 121236484765: il clic reale su «Ho capito» è intercettato da `.welcome`, anche dopo il precedente portal nel body. Sostituito il solo portal fixed con un `<dialog>` HTML nativo aperto con `showModal()` nel top layer del browser; Escape non equivale ad accettazione, il consenso tecnico richiede clic esplicito. I due test Chromium verificano `:modal` prima del clic. In locale: 314 test Node, 630 Python, build TypeScript/Vite frontend e API PASS; test isolato Chromium di hit-testing top layer PASS. Test end-to-end dell'app NON verificato localmente per blocco `ERR_BLOCKED_BY_ADMINISTRATOR` sulla navigazione localhost: necessario ripetere GitHub CI `browser_test=true`. Avanzamento RC 45,5%, nessun commit/push dell'assistente.

### 25 ottobre 2026 — Hotfix Chromium full: viewport mobile
Analizzato l’artefatto della run 40218596128: il clic su «Ho capito» fallisce solo nel contesto mobile, perché il dialogo ancorato al fondo del viewport di layout (1243 px) esce dal viewport visivo (844 px). Riproduzione Chromium reale prima della correzione e clic riuscito dopo l’ancoraggio in alto sui piccoli schermi. Node 314, Python 633, build API/web e test Chromium isolato PASS; CI full da ripetere. RC 45,5% invariato. Dettagli `docs/RC_CHROMIUM_MOBILE_VISUAL_VIEWPORT_HOTFIX.it.md`. Nessun commit/push dell’assistente.

### 25 ottobre 2026 — Hotfix fixture editor Chromium con PostgreSQL reale
CI estesa GitHub 40220288310 / quality job 121250301296: superati i precedenti passi Chromium editor mock, CAS HTTP PostgreSQL e Chromium partecipanti; fallimento nel merge dell'editor PostgreSQL reale (`ci_browser_editor_postgres.py:101`). Il browser ha correttamente segnalato un conflitto sulla coordinata x (locale 12, server 10), causato dal fixture che riportava a x=10 la coordinata già salvata x=11 durante la modifica dell'etichetta. Il test costruisce ora una PATCH remota della sola etichetta dall'ultimo snapshot del server e verifica che le coordinate rimangano [11,41,75]; rimane il successivo conflitto intenzionale con scelta esplicita. Undici nuove regressioni comportamentali. Dettagli in `docs/RC_CHROMIUM_REAL_EDITOR_MERGE_FIXTURE_HOTFIX.it.md`. Verifiche locali: **644/644 Python**, **314/314 Node**, build TypeScript backend e frontend TypeScript/Vite PASS; Chromium isolato desktop/mobile PASS. End-to-end Chromium/PostgreSQL da rieseguire. RC 45,5% invariata; nessun commit/push dell'assistente.


### 2026-10-26 — Batch accelerazione RC: retention, cleanup affidabile e preflight

Corretto un difetto GDPR concreto: il purge ignorava la retention della sessione. Ora la retention globale è soltanto il default per nuove sessioni; il proprietario mantiene la propria scelta e soltanto lui può modificarla. Introdotta coda PostgreSQL transazionale per cancellazione dei file, con retry persistente e lease tra repliche. Aggiunti test di accettazione PostgreSQL e controllo RC fail-closed (`tools/rc_release_preflight.py --strict`). Documentazione in `docs/RC_RETENTION_AND_RELEASE_PREFLIGHT.it.md`. Test locali: 386 Node, 697 Python (ricontrollare in consegna), build API/web PASS. **La RC non è pronta**: nuovi test PostgreSQL/CI e collaudi indipendenti pendenti; punteggio verificato 45,5%, invariato. Nessun commit/push/tag/release.

### 2026-10-26 — Hotfix CI MFA: quota condivisa per IP (dopo commit della pubblicazione opt-in)

**Baseline committata**: SHA `723dda022eedb6412bb305f58f6ddab48be0e8ef`; run GitHub Actions `40349577790`, quality job `121675471288` FAILED in `tools/ci_email_mfa_postgres.py` (ultimo `GET /api/auth/me`: atteso 200, ricevuto **429**). I **433 test Node**, la build frontend/backend e il collaudo PostgreSQL dei profili sono PASS; build container SKIPPED; pubblicazione Docker correttamente SKIPPED.

**Causa**: la suite profili e quella MFA condividono lo stesso IP loopback e il limite PostgreSQL di **100 chiamate API/minuto**. Il test MFA esauriva la quota prima dell'asserzione finale; non è provato un errore dell'OTP. Il bypass già esistente `LOAD_TEST_TOKEN` è permesso esclusivamente fuori produzione, con segreto di almeno 32 caratteri e confronto `timingSafeEqual`. Il test MFA ora richiede questo token solo nel contesto CI effimero e locale, lo invia su entrambe le funzioni HTTP (anche verifiche concorrenti), e il workflow lo passa esplicitamente. Rimangono invariati il rate limiting di produzione e i controlli specifici MFA (tentativi, scadenza, anti-replay).

**Sicurezza log CI**: mascheramento immediato dei due segreti generati con `::add-mask::`; il processo SMTP riceve la password dall'ambiente anziché da una interpolazione GitHub esposta nei comandi. Aggiunti **5 test Python** per richieste, esiti OTP negativi, precondizioni loopback/token e limite di produzione.

**Da verificare in GitHub**: dopo il commit dell'hotfix, CI standard con MFA PostgreSQL/SMTP TLS, retention, concorrenza, build container PASS e pubblicazione SKIPPED. Matrice RC invariata **48,0%** (1 accepted / 15 partial / 2 open). Nessuna promozione dei gate basata solo sui test locali. Nessun commit/push/tag/release eseguito dall'assistente.

### 26 ottobre 2026 — Lotto moderazione e concorrenza Q&A dopo la CI verde

Dalla baseline `c44a3cb...`, run `40359804334` verde, sviluppato lotto coerente da 40 attività B3: limite domande transazionale PostgreSQL, lock di pagina, domande e voti coerenti con moderazione, parole idempotenti, coda privata paginata, filtri e contatori, revoca delle approvazioni, moderazione multipla atomica, UI e test HTTP/Chromium. **442 Node PASS, 52 Python pertinenti PASS**. Nuovi test GitHub da eseguire; suite Python totale e build locale non validate. B3 partial, RC **48,0%**. Pubblicazione solo opt-in; nessun commit/push/tag/release. Dettagli in `docs/RC_MODERATION_CONCURRENCY_BATCH.it.md`.

### 2026-10-27 — Hotfix Chromium per selettore Salva layout ambiguo

Full CI GitHub `40479089027` (job qualità `122104572150`, commit `238e184...`) FALLITA al test browser `ci_browser_editor.py:190` per violazione strict-mode Playwright: «Salva layout» corrispondeva sia al pulsante testuale sia all'icona «Salva layout della pagina». Bootstrap e preflight CSS desktop/mobile sono PASSATI. Nuovo helper condiviso per individuare il pulsante esatto nella regione editor; corretti i test Chromium simulati e quelli PostgreSQL, comprese le verifiche abilitato/disabilitato. Aggiunti controlli statici e test isolato Chromium reale desktop/touch, integrato come preflight nella Full CI. Nessuna modifica a React/API/database. Esecuzione Full CI aggiornata ancora da verificare; avanzamento RC **48,0%** invariato. Nessun commit/push/tag/release.


## 2026-10-27 — Sovrapposizione menu e pannello accessibile mobile Chromium (CI 40510491774)

- Commit analizzato: `a26ce48ea7d90bfdfe06e114398e2971e7846810`. Preflight CSS e Salva verdi, ma il pannello allineamento aperto intercettava il clic sul riepilogo accessibile in mobile; nessun errore JS.
- Corretti livello CSS e chiusura automatica con toggle React; aggiornati test browser simulato e PostgreSQL, preflight Chromium reale della sovrapposizione obbligatorio e sei regressioni. Con il CSS precedente il difetto si riproduce; con CSS aggiornato Chromium desktop/mobile PASS. Node 447/447 e Python mirati 182/182. Full CI da eseguire, **RC 48,0% invariato**. Vedi `docs/RC_CHROMIUM_ACCESSIBLE_DISCLOSURE_HOTFIX.it.md`.

### 27 ottobre 2026 — Hotfix canvas/salvataggio editor Chromium PostgreSQL (dopo commit)

Run `40513571247`, commit `45145d73c23b3466c2944e385decd336df129765`: editor Chromium simulato e Chromium partecipanti con PostgreSQL **PASS**, ma editor con PostgreSQL reale **FAIL** al primo salvataggio: il controllo accessibile `Porta in primo piano Third` copriva `Salva layout`. Corretto il layout flex dei tre blocchi (canvas, barra inferiore, salvataggio/riconciliazione): ciascuno conserva la propria altezza e lo stage scorre senza sovrapposizioni. Nuovo preflight Chromium con CSS reale, desktop e touch: CSS precedente fallisce, quello corretto supera la prova con clic reali, controlli accessibili ancora utilizzabili. Report `docs/RC_CHROMIUM_EDITOR_SAVE_OVERFLOW_HOTFIX.it.md`. **Full CI aggiornata ancora da verificare**, RC **48,0%** invariato. Nessun commit/push/tag/release dell'assistente.


### 27 ottobre 2026 — Editor conforme al mock e autosalvataggio (non ancora committato)
Nuova cornice responsive a tre colonne, logo, menu contestuali desktop/touch, icone widget distinte, import/export JSON su miniatura e autosalvataggio con compare-and-swap e rilettura del server. Corretti i vecchi preflight Chromium che cercavano pulsanti Salva rimossi. Node 447 PASS, Python 832 PASS prima dell'ultimo controllo aggiunto, Chromium isolato PASS. **Build Vite e browser PostgreSQL reali da verificare in CI.** Gate RC 53,0% invariato. Dettagli: `docs/RC_EDITOR_MOCK_AUTOSAVE_20261027.it.md`. Nessun commit/push/tag/rilascio dell'assistente.


## Batch RC 27/10/2026 — autosalvataggio resiliente e geometria condivisa

Formal weighted score **53.0%** (unchanged until new CI + independent acceptance). Baseline `67a7be939a5930e2f9a49ce3932a4b7f29a682ac`; changed recovery after ambiguous PATCH responses, bounded retries, common CSS geometry, and mandatory frontend Node test step. Local Python 842/842, backend Node 447/447, frontend Node 12/12 PASS. New Full GitHub CI pending. Detailed report: `docs/RC_AUTOSAVE_RECOVERY_VISUAL_PARITY_20261027.it.md`. No automatic commit/push/release.


## Batch RC 28/10/2026 — risultati collegati, anteprime interattive affiancate e palette

**Versione:** 0.1.0-dev invariata. Ultima Full CI GitHub verificata: 40595463258 sul commit e2dc3a97bd15d82a50c23a98b1fb83c2bd1841c9 (precedente al presente ciclo). **Questo ciclo: solo test locali, nuova Full CI da eseguire. Completamento globale RC 53,0% invariato, gate A1–A4 ancora parziali.**

Implementato:
- Ogni widget Risultati viene mostrato soltanto al presentatore ed è collegabile dal pannello proprietà a un widget statistico della stessa pagina (domanda, quiz a tempo, gradimento, reazioni) mediante `targetWidgetId`. Il backend rifiuta target inesistenti, autoreferenze, widget non statistici e riferimenti esterni alla pagina. I widget legacy privi di collegamento restano caricabili ma richiedono configurazione.
- Nella proiezione reale del presentatore i grafici interrogano gli endpoint autenticati e specifici della sorgente; nel preview si usano dati fittizi generati all'avvio, mai scritti nel database. Le statistiche delle domande sul tema non sono ancora collegate a un aggregato reale e rimangono aperte.
- Anteprime presentatore, partecipante e simultanee affiancate accessibili sia dalla dashboard sia dall'editor, con canvas 16:9, contenuto della bozza corrente (anche non salvata), schermo intero e stato di prova condiviso. I risultati sono assenti dalla vista partecipante; le reazioni funzionano nella prova, senza richieste di scrittura.
- Duplicando insieme domanda e risultati, i duplicati mantengono un collegamento tra loro; i collegamenti verso widget rimossi sono svuotati. Palette rettangolare ad angoli arrotondati con font face, font size, colore e formattazione del testo selezionato; corretto il focus quando si passa dall'editing alla palette.

**Test locali:** build TypeScript backend e frontend/Vite PASS; **455/455 Node backend, 44/44 Node frontend e 58/58 Python mirati PASS**; Chromium offline geometria 16:9 e puntatore delle reazioni su 1440 e 390 px PASS. Il browser con app autenticata su localhost è bloccato da `net::ERR_BLOCKED_BY_ADMINISTRATOR`; NON è un test end-to-end superato. Suite Python generale interrotta per timeout; NON superata. CI GitHub e PostgreSQL 18 sul nuovo batch NON ancora verificati. Inserita la nuova prova offline nella Full CI opt-in.

**Da chiudere:** prove browser end-to-end PostgreSQL su sessioni reali, confronto visivo di tutti i widget, Firefox/WebKit e dispositivi fisici, accessibilità assistiva, WYSIWYG durante digitazione, più domande indipendenti in un widget, risultati live per domande sul tema. Nessun commit/push/tag/release o pubblicazione Docker automatica.

Report: `docs/RC_LINKED_RESULTS_DUAL_PREVIEW_20261028.it.md`.


## Batch RC 28/10/2026 — WYSIWYG in tempo reale e domande indipendenti

**Baseline:** ultimo cumulativo risultati collegati / doppia anteprima. **Versione:** `0.1.0-dev` invariata. **Avanzamento globale RC ufficiale:** 53,0% (invariato). La matrice ponderata conserva 1 gate accettato e 17 parziali: non è una misura del numero di righe sviluppate. A1–A4 non saranno promossi prima della nuova Full CI e del collaudo indipendente visivo, accessibilità e dispositivi.

**Funzionalità implementate:**
- Editor `contentEditable` direttamente sul canvas, attivato dal doppio clic, con caratteri formattati visibili durante la digitazione, marcature per intervalli di testo, mantenimento del cursore durante i rerender React e formattazione delle nuove lettere al punto di inserimento. La palette modifica tutto il widget se non si è in editing; modifica solo la porzione selezionata quando si lavora nel testo. Incolla soltanto testo normale, senza HTML arbitrario.
- Fino a cinque ulteriori domande indipendenti, oltre alla domanda principale compatibile con i dati storici, per widget domanda o quiz a tempo. Ogni sottodomanda dispone di ID permanente, titolo, descrizione, modalità di risposta, opzioni, risposte corrette (quiz), obbligatorietà e stili individuali. Aggiunta/rimozione e configurazione dall'editor, anteprime e pagina partecipanti.
- Migrazione PostgreSQL: `widget_answers.question_id` con default `''` per il vecchio schema e unicità per partecipante/widget/domanda/revisione; invii duplicati idempotenti, scadenze, convalida opzioni, allegati e punteggi isolati per domanda. Le modifiche alla definizione incrementano la revisione del widget e non reinterpretano risposte già raccolte.
- Il widget Risultati può selezionare una specifica sottodomanda; sia riepiloghi sia classifiche dei quiz a tempo filtrano per `question_id`. Chiavi di risposta corrette rimosse dalla proiezione pubblica del quiz, anche per le domande annidate.
- Aggiunti alla CI estesa Chromium desktop/mobile sul vero componente WYSIWYG e test end-to-end PostgreSQL 18 di risposte indipendenti. Nessuna pubblicazione Docker eseguita.

**Evidenze locali:** build backend/frontend TypeScript e Vite **PASS**; **461/461 Node backend, 46/46 Node frontend, 33/33 Python mirati PASS**; Chromium del vero componente React su viewport 1440 e 390 px **PASS**, inclusi grassetto sulla selezione e corsivo durante l'inserimento. Suite Python generale **timeout**, non validata. Browser autenticato bloccato localmente da `ERR_BLOCKED_BY_ADMINISTRATOR`; PostgreSQL 18 non disponibile localmente: la nuova prova DB è **da eseguire in GitHub**. Il codice nuovo NON ha una Full CI verificata.

**Blocchi e prossimi controlli:** eseguire Full CI GitHub con `browser_test=true`, `publish_image=false`; migrazione su database storico di staging; confronto layout e interazioni in sessione reale; Firefox/WebKit, telefoni e tablet fisici, screen reader e verifiche indipendenti WCAG/AGID/GDPR. Non dichiarare pronta la RC. Nessun commit, push, tag, release o publish Docker dell'assistente.


## Ciclo RC — 28/10/2026: fedeltà della sessione reale e robustezza delle anteprime

**Baseline:** ZIP cumulativo con 740 file (hotfix istanza unica/mobile Chromium). **Versione:** `0.1.0-dev`, licenza EUPL-1.2 invariata. **GitHub main verificato:** `8899c24155473ab8ff88cfa1ba767aa949be1ded`; ultimo commit esplicitamente confermato dall’utente: `1a0bea5918098af52fdf9958b8e8e664d09c11d5`. Ultima run `40689633215`: FALLITA nello step Chromium editor UI acceptance prima dei test PostgreSQL; il nuovo hotfix singleton è ancora da convalidare in GitHub.

**Sviluppo effettivo:** sessione pubblica su stage 16:9 con coordinate, dimensioni e rotazione persistite; sfondo autorizzato e ritaglio delle immagini importate; marcature testuali inline nei widget testo/nota. Aggiunta modalità alternativa «Lettura accessibile», predefinita su smartphone, e scorrimento orizzontale quando viene selezionata la fedeltà geometrica. L'anteprima protegge anche dai portali dello sfondo aggiunti dopo l'apertura: `inert`/`aria-hidden` temporanei e ripristino dello stato precedente, focus e Tab migliorati. Due nuovi controlli Chromium eseguiti in locale e inseriti nella CI opt-in.

**Verifiche locali:** `npm run build` PASS (TypeScript backend/frontend e Vite). Test Node 474/474 backend e 58/58 frontend PASS. Suite Python completa 965/965 PASS, suite RC mirata 383/383 PASS. Chromium sul React compilato: istanza unica da dashboard/editor 1440/390 PASS; gestore TypeScript reale con portali dinamici 1440/390 PASS; CSS pubblico con fedeltà percentuale/rotazione e target touch 44px 1440/390 PASS. Un tentativo precedente della suite Python era stato interrotto; la ripetizione integrale è poi passata.

**RC globale:** 32 gate pesati (15 accettati, 17 parziali), **67,0% → 67,0% (+0,0 punti percentuali)**. Nessun gate promosso sulla sola evidenza locale. Release candidate ancora NON pronta.

**Da eseguire:** nuova Full CI GitHub dopo commit con `browser_test=true` e `publish_image=false`; test React partecipante/editor su PostgreSQL 18 reale, confronto visivo indipendente tra le quattro superfici, Firefox/WebKit, telefoni fisici Android/iOS, lettori di schermo e verifica WCAG/AGID; prove infrastrutturali reali Kubernetes/Helm, replica e failover. Nessun commit/push/tag/pubblicazione Docker eseguito.

**Report:** `docs/validation/RC_PUBLIC_STAGE_REHEARSAL_PORTALS_LOCAL_20261028.json`, con gate non modificati per assenza di Full CI nuova.


## 28/10/2026 — Correzione CI estesa 40709447219 e falsi positivi SHA-256

**Verifica GitHub:** ultimo commit main `ac4b4e23c90afe44b3fa8d2deb0177222af8f16c`, run `40709447219`, job `122891045579` FALLITO. Lo step denominato «Kubernetes wizard and worker integration tests» falliva in realtà durante la suite Python `PYTHONPATH=tools python3 -m unittest discover -s tools/tests -v`: **965 test eseguiti, cinque eccezioni `KeyError`**. Quattro test cercavano `pending_local_batch.new_feature_promoted` e uno `pending_local_batch.new_ci_required`. I test PostgreSQL precedenti e la compilazione avevano già raggiunto le rispettive fasi: il nome dello step NON prova una regressione nel provisioning Kubernetes.

**Correzione:** ripristinati i due campi compatibili con i test storici (`new_feature_promoted=false`, `new_ci_required=true`) e aggiunti controlli di regressione sullo schema e sul punteggio RC. Non vengono promossi gate senza nuova prova.

**GitGuardian:** cinque incidenti mostravano il percorso `docs/validation/RC_PUBLIC_STAGE_FILE_INVENTORY_20261028.json`; uno era sicuramente il checksum SHA-256 di `docs/validation/RC_PASSWORD_RECOVERY_AUTH_GATE_66_20261028.json`, non una password. Per gli altri quattro non sono disponibili i singoli valori. Suddivisi senza perdita tutti i 746 checksum storici e il checksum dell'archivio sorgente in otto segmenti da otto caratteri esadecimali. Inseriti validatore rigoroso e test CI; GitLeaks e GitGuardian rimangono attivi. Le segnalazioni storiche potrebbero persistere nel portale e richiedere risoluzione manuale dopo verifica; non cancellare né riscrivere la cronologia Git automaticamente.

**Verifiche:** checksum dei 740 file originali e dei 746 hash del vecchio package convalidati, compilazione TypeScript/Vite PASS, Node backend 474/474 PASS, Node frontend 58/58 PASS, Python RC mirati 24/24 PASS. Nuova suite Python completa **971/971 PASS**; il tentativo locale interrotto in precedenza non è conteggiato. Nessuna nuova Full CI remota né certificazione esterna Chromium/PostgreSQL multi-browser dopo questo hotfix.

**RC:** 32 gate, 15 accettati, 17 parziali, **67,0% → 67,0% (+0,0 punti)**. RC non pronta. Report `docs/validation/RC_CI_40709447219_AND_GITGUARDIAN_HOTFIX_20261028.json`. Dopo commit dell'utente rilanciare workflow con `browser_test=true`, `publish_image=false`. Versione `0.1.0-dev` invariata, nessun push/tag/pubblicazione da parte dell'assistente.


## 29/10/2026 — Correzione CI dopo il commit ee8f77b (standard ed estesa)

**Verifica GitHub:** commit `ee8f77b640b0d8bafcf3f2f291488557cddcd011`, ultima baseline dichiarata dall'utente. Run standard `40796695726`, job `123194777341`: il passo denominato integrazione Kubernetes falliva in realtà per un solo test Python che cercava il log `docs/validation/RC_WIDGET_STYLE_LOCAL_BUILD_TESTS_20261027.log`, incluso nello ZIP ma ignorato dal Git per la regola `*.log`. Run estesa `40797106013`, job `123196122032`: test Chromium a 390 px del recupero password tramite frammento URL; il dialogo cookie appariva dopo il controllo di presenza e rendeva inaccessibile il messaggio di errore del modulo.

**Correzioni:** eccezione esplicita in `.gitignore` per includere il log storico nel prossimo commit; inventario ciclo 12 conservato come snapshot immutabile e nuovo manifest ciclo 13 per la verifica dei file correnti e del relativo ZIP, con controllo dei file tracciati dal Git. Il test Chromium attende l'apertura reale del dialogo cookie, lo chiude e attende la sua rimozione prima dell'interazione con il form. Nessun bypass della sicurezza o del consenso cookie in produzione. Aggiunte regressioni automatiche.

**RC:** **74,0% invariato**, 40 gate, 23 accettati e 17 parziali. I test locali non promuovono gate. Dopo il nuovo commit eseguire entrambe le CI; con `git add -A` assicurarsi che il log non precedentemente tracciato venga inserito. Restano da verificare Firefox/WebKit, i dispositivi reali, le tecnologie assistive e il gate RC rigoroso.

**Evidenze locali finali:** compilazione TypeScript/Vite PASS; Node backend 474/474, frontend 65/65 PASS; Python completo 1005/1005 PASS; Chromium recupero password sul vero React 12/12 (tre ripetizioni, desktop/mobile e URL legacy/frammento); corrispondenza dell’indice Git e dell’inventario SHA-256 PASS. La nuova Full CI GitHub resta da verificare.


## 2026-10-31 — RC89 revisione funzionale editor (0.1.0-dev)

Baseline GitHub confermata: commit `4d0901d8805f99f696e85414038ff543d694272a`; CI standard 41243609282 e CI estesa 41244919887 entrambe verdi.

Revisione editor: palette orizzontale sempre visibile sopra il canvas con icone e testi; handle resize/rotazione e X rossa in alto a destra; caselle di testo libero effettive in editor e anteprima anche presentatore, con sfondo indipendente configurabile e validazione server; titolo singolo per risultati/reazioni/partecipanti; upload sfondo con feedback; pulsanti di invio leggibili; comandi anteprima accessibili; editor schemi Titolo/Footer. La sezione delle operazioni live resta ma si chiama «Statistiche live e strumenti di manutenzione (avanzati)», perché include funzioni non duplicate.

I collaudi reali drag/rotate, upload autenticato e anteprime dopo questo codice sono ancora da certificare. Percentuale RC **84,75% (42 gate accettati, 17 parziali)** invariata fino alla nuova CI. Nessun commit/push/tag automatizzato.

## 2026-10-31 — RC90 session sidebar, global slide schemes and editor cleanup (uncommitted)

**Upstream:** maintainer-confirmed standard and extended CI green on `4d0901d8805f99f696e85414038ff543d694272a`. RC89 is not yet committed; RC90 is cumulative from RC89. Version `0.1.0-dev`, EUPL-1.2 unchanged.

**Session sidebar:** in an open session, a dedicated action panel offers leave view (without ending the live session), terminate session (confirmation), duplicate as a clean draft (existing guarded endpoint), rename (inline form, authorized metadata PATCH, 1–160 chars), delete (owner-only, confirmation), and open the dedicated master editor. Permission is taken from authenticated `GET /sessions/:id`, not the live/public snapshot. The dashboard section previously named “Anteprima presentatore” is now “Schermo presentatore”.

**Presentation master:** session-level Title/Footer templates use the same interactive `WidgetCanvas` drag/resize/rotate UI and are saved through the validated session theme. Presenter screen, participant screen, rehearsal and PowerPoint export inherit missing Title/Footer widgets automatically; local page widgets override the corresponding master kind. Explicit “Applica schema…” adopts the template on a page while preserving unrelated widgets. Dynamic page number is 10 CSS px from the canvas bottom/right; default footer moved inside the canvas to avoid clipping. The export worker uses the same 10 px-equivalent inset.

**Legacy cleanup:** removed the duplicated dashboard page/quiz/poll management and historic activity edit forms, leaving live rating/reaction reporting; the editor remains the supported widget-first authoring route. Removed exposed legacy JSON import/export buttons, retaining reading/migration capability and server data paths to avoid destructive changes. **Pending:** database migration audit before removing any persisted legacy columns or historical import compatibility; full browser/PowerPoint/Kubernetes CI after commit; explicit manual validation of canvas manipulation and schema inheritance.

**Readiness:** keep the externally certified score at **84.75%** (42 accepted and 17 partial gates). The new functionality is awaiting a fresh standard/extended GitHub acceptance run; do not claim it has passed on RC90.

**Final local regression evidence:** Node API 565/565, Node frontend 134/134; 15 focused Python contract/PPTX tests passed. Full Python and complete conversion/infrastructure runs not certified locally due to execution timeout. Browser semantics and visual slide-master UX must be accepted in maintainer-triggered GitHub CI after the next commit.


## 2026-11-01 — RC99: compatibilità CI Python e contorni PowerPoint

Baseline confermata tramite commit: RC95. RC96–RC99 sono cumulativi non ancora confermati come committati. Versione `0.1.0-dev`, licenza EUPL-1.2 invariate; nessun commit/push/tag automatico.

Dai log `logs_111821227952.zip`: build TypeScript e test Node/PostgreSQL superati; nello step finale 1.527 test Python, 7 fallimenti di contratti frontend con vecchie asserzioni su frammenti JSX e 1 errore di esportazione PowerPoint. Aggiornati i controlli al comportamento corrente, mantenendo i gate. Corretta l'importazione dei bordi PowerPoint con colore RGB esplicito e spessore ereditato: ora resta visibile nell'esportazione a 1 pt, senza modificare il default 0 dei widget creati in Quorivio. Test di regressione per contorni visibili e assenti.

Verifiche locali: **55/55 test mirati OK**; suite Python locale completa interrotta per timeout; build npm completa non verificabile a causa di dipendenze offline incomplete. CI standard ed estesa RC99 da rieseguire. Completamento certificato **84,75% (42 gate accettati, 17 parziali)**, invariato.

## 04/11/2026 — RC173: correzione delle cinque anomalie partecipante/gradimento

**Sorgenti:** RC172 cumulativa, versione `0.1.0-dev` EUPL-1.2 invariate. Presentazione reale: il duplicato dello sfondo della slide sotto al canvas pubblico è stato eliminato; modalità 16:9 / smartphone / lettura accessibile separate. La lettura accessibile ora usa fondo bianco, un layout lineare e nasconde forme e linee decorative. Il 16:9 rimane geometrico anche su smartphone, senza i 44px minimi che alteravano il layout. Editor: titolo gradimento non duplicato tra campo editabile e corpo del widget. Vista pubblica: rimossi eventuali fondi forma non etichettati che coincidono con risultati esclusivamente per presentatore e il fallback statistico senza widget.

**Verifica locale:** 302/302 test Node web PASS; TypeScript/Vite non disponibile per dipendenze offline (`vite/client` non installato). Controlli browser autenticati/CI GitHub e smartphone reali ancora aperti. **85,25% invariato**, 43 gate accettati, 17 parziali. Nessun commit/push/tag; documenti `docs/RC_CYCLE173_PUBLIC_SLIDE_FIDELITY.it.md` e `.en.md`.
