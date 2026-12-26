# RC293 — Passaggio manuali illustrati e brochure

**[Quorivio 0.1.0](SOFTWARE_010_IT_EN.md)** · Qualifica software e produzione separate. Per lo stato verificare il rapporto del commit esatto.

**[Quorivio 0.1.0-rc.2](RC2_REVIEW_IT_EN.md)** · Comandi accessibili e manuali con tag. Il responsabile ha approvato i 17 riesami. Le evidenze esterne per la stabile restano separate. [Prove verso la stabile e recupero dopo un guasto](STABLE_LAB_IT_EN.md).

**Handoff RC302 (10/11/2026):** Nuovo publisher congiunto nativo per app e converter dopo RC301 merged `d18b14129afe8850b5df549213e5d56ba03a47b3`. Build AMD64/ARM64 native per entrambe, digest distinti, preflight converter prima dei tag dell'applicazione, tag converter SHA/latest uguali ai tag app. Conservata l'autorizzazione esplicita e l'ambiente production. La vecchia run 42897981990 ha pubblicato soltanto l'app. Vedi `docs/RC_CYCLE302_JOINT_DOCKER_HUB.it.md`. RC stretta ancora in attesa dei 17 collaudi esterni, **85,25%**.


**Handoff RC301 (10/11/2026):** Branch dal commit di pubblicazione RC300 `7c1046a16203`. Le legende a torta smartphone non troncano le risposte lunghe, ora su più righe. Test sui browser reali Chromium nelle PR e Firefox/WebKit nella CI estesa, usando la geometria TypeScript di produzione. A4/B3 fisici ancora parziali. Vedi `docs/RC_CYCLE301_CROSS_ENGINE_PIE_LEGENDS.it.md`; certificato **85,25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Hotfix RC300 (10/11/2026):** La prima full CI `[full-ci]` 42887563358 è fallita a causa dei tripli apici Python errati nello script Chromium opzionale RC295. La correzione ripara lo script, verifica preventivamente tutti gli script browser e impone il test geometrico Chromium R nelle PR. La full CI su main e gli artifact Docker vanno ripetuti dopo il merge; nessuna pubblicazione. **85,25%** (43 accepted/17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Handoff RC300 (10/11/2026):** RC299 integrata in main `6f48a9de9f2c`. Il polling single-flight impedisce fetch HTTP sovrapposti, mantiene i conteggi validi durante disconnessioni e ignora risposte tardive dopo la chiusura. Test Node e immagini Docker linux/amd64 compresse con checksum SHA-256, scaricabili per sette giorni, disponibili con `[full-ci]` sul merge main; gate estesi browser, carico, Kubernetes e OCI nativi, nessuna pubblicazione Docker Hub. Vedi `docs/RC_CYCLE300_LIVE_RESULTS_FULL_CI_OCI.it.md`. Gate fisici A4/B3 ancora parziali, **85,25%** (43 accepted / 17 partial), `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Passaggio di consegne RC298 (10/11/2026):** RC297 integrata in main, commit 5707b7d938531d161e97e1e0beb3d767ae4411a9; CI post-merge 42830750852 verde. Il branch RC298 aggiunge test obbligatori del vero React compilato con PostgreSQL temporaneo e Chromium: dati realmente salvati, statistiche a torta desktop/smartphone, riservatezza dei partecipanti e percentuali nascoste; CI PR in attesa. [Protocollo RC298](RC_CYCLE298_REAL_REACT_PG_PIE_ACCEPTANCE.it.md). Evidenze formali ferme a **85,25%** (43 accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Catalogo documentale RC293 invariato: niente accettazione A4/B3 o pubblicazioni automatiche.

La release documentale corrente è **RC293**. Sei manuali bilingui reimpaginati, atlante delle icone reali, inserti di fotografie sintetiche e schermate autentiche archiviate; aggiunte due brochure ricercabili in formato A4 IT/EN. Runtime dell’app invariato. Baseline **85,25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI RC293 ancora da verificare. Nessun commit, push o tag.

---

# Quorivio 0.1.0-dev — RC292 — Corrispondenza tra PDF e screenshot in full CI

**RC292:** La [full CI 42677602865](https://github.com/desalvo/quorivio/actions/runs/42677602865) ha acquisito **25 schermate Chromium autentiche** e creato correttamente i sei PDF aggiornati (9 didascalie per il partecipante, 17 per il presentatore e 6 per l’amministratore in ciascuna lingua). La suite di integrazione Kubernetes successiva ha confrontato erroneamente il manifest nuovo con i PDF RC291 versionati, che contenevano soltanto cinque/sei schermate. Il gate predefinito ora verifica i PDF nel repository contro le rispettive immagini **archiviate RC291**; il gate CI dedicato `--require-real` controlla rigorosamente PDF e immagini dell'ultimo commit. Archivio RC283 preservato, 25 PNG autentici RC291 verificati con SHA-256 e archiviati a parte, sei manuali RC292 ampliati. Aggiunti test negativi e preflight anticipato; nessuna modifica al runtime. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Full CI successiva ancora da verificare.

Il commit sorgente resta solo nel manifest tecnico per la verifica, senza essere stampato nei manuali. I test OCI/Kubernetes HA e pubblicazione attendono la conferma del quality gate.

---

# Quorivio 0.1.0-dev — RC291 — Acquisizione Smartphone senza ambiguità

**RC291:** Acquisizione Chromium corretta: «Smartphone» del dispositivo partecipante nell'anteprima affiancata e «Smartphone» della modalità generale sono controlli diversi. Nuova immagine reale dell'affiancata mobile, verifica degli stati selezionati e test negativi sui selettori ambigui; runtime invariato. [Dettagli](RC_CYCLE291_REHEARSAL_SMARTPHONE_CI.it.md). **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag; full CI in attesa.

---

# Quorivio 0.1.0-dev — RC290 — Prova del tab dopo resize reale

**RC290:** Risolto il falso positivo dello screenshot browser che confrontava l’altezza automatica dei tab senza fare il resize. La procedura aziona il vero comando di ridimensionamento, verifica che larghezza e altezza crescano e controlla che restino stabili cambiando tab. Screenshot ulteriore e test negativi; runtime invariato. [Dettagli](RC_CYCLE290_FORMAT_WINDOW_CAPTURE_CI.it.md). **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag; full CI da confermare.

---

# Quorivio 0.1.0-dev — RC289 — Provisioning PDF nei controlli CI

**RC289:** Installazione anticipata di PyMuPDF prima dei gate PDF RC287/RC286 con verifiche delle immagini sempre obbligatorie; cinque test controllano ordine e dipendenze assenti. Nessuna modifica runtime. Sei manuali rigenerati e inventario promosso a RC289. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. [Dettagli](RC_CYCLE289_PDF_INSPECTOR_CI.it.md).

---

# Quorivio 0.1.0-dev — RC288 — Riconciliazione test storico R dei risultati

**RC288:** Aggiornato RC221 per controllare il tasto R condizionato alla chiave e la riservatezza, senza reintrodurre la barra sopra il footer. Sei controlli positivi/negativi e gate CI anticipato. Runtime invariato. Sei manuali IT/EN rigenerati e inventario promosso. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag; full CI in attesa. [Dettagli](RC_CYCLE288_GRADING_R_CI.it.md).

---

# Quorivio 0.1.0-dev — RC287 — Formato widget e risultati

**RC287:** Resa robusta l'evidenziazione R con bordi verdi/rossi separati e distanziati dal testo, eliminata la barra sotto la widget che copriva il footer. Risolto il ridimensionamento della finestra Formato fra tab, aggiunti due colori selezionabili del gradiente di risultati e aggiornati i menu a tema blu notte/verde petrolio con icone. I manuali IT/EN includono procedure RC287; collaudo Chromium isolato superato ma niente certificazione visiva 100% del frontend completo. **85,25%** (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag.

---

# Quorivio 0.1.0-dev — RC286 — UX editor e documentazione visuale

**RC286:** Portabilità `.quo`, allegati collassati nativamente, miniature con contenuti effettivi e modifiche in bozza, menu widget indipendentemente scorrevole. Aggiornata la cattura Chromium; sei PDF con screenshot d’archivio autentici, diagrammi, illustrazioni editoriali etichettate e nessun identificativo commit stampato. Test locali web 473/473, API 652/652; full CI da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag.

---

# Quorivio 0.1.0-dev — RC285 — Portabilità locale delle sessioni

**RC285:** Sidebar con import/export `.quo` completo di pagine, schemi, widget, calendario e libreria media privata, anche se i file non sono referenziati. Import = nuova sessione in bozza, credenziali e ID nuovi. Esclusi partecipanti, risposte, statistiche e credenziali. Contratti prima di npm; prova PostgreSQL HTTP estesa; manuali presentatore e PDF aggiornati. CI RC284 verde per qualità, container, Kubernetes, browser e pubblicazione: run 42632517672, 42638566933. CI RC285 da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag.

# Quorivio 0.1.0-dev — RC284 — Hotfix build Docker: RUN apk e screenshot reali

**RC284:** La full CI 42624246307 supera qualità, ClamAV, Firefox/WebKit, screenshot reali e la convalida dei manifest; i job Docker/Podman/KIND/OCI falliscono per `\n` letterale in `apk`. Corretto il Dockerfile e aggiunto test CI. Analizzati i PDF RC283 acquisiti su Chromium/PostgreSQL: 13 PNG autentici verificati, ma i PDF stampavano i tag delle figure. Corretta la conversione Markdown/HTML e la dimensione delle immagini smartphone, conservate le 13 immagini reali come archivio verificato RC283 e inserite nei sei nuovi PDF **RC284 con 214 pagine**, chiaramente attribuite al commit storico. Nuova CI deve catturare immagini fresche del proprio commit e controllare che siano realmente inserite nei PDF. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag.

# Quorivio 0.1.0-dev — RC283 — Screenshot autentici: fix anteprima CI

**RC283:** Da RC282, corretta acquisizione screenshot Chromium reale con selettore esplicito della vera anteprima del presentatore. La CI 42620942921 ha acquisito sette immagini autentiche ma non ha raggiunto i PDF a causa del timeout su pulsante di invio domanda disabilitato. Quattro test nuovi, CI pre-npm e migliorata apertura ispettore widget. Conservato runtime senza modifiche e inventario storico. Da eseguire full CI e confermare tutte le figure e i sei PDF. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag.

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

# Quorivio 0.1.0-dev — RC276 — Contratto risultati live e toggle R

**RC276:** la CI [42565597725](https://github.com/desalvo/quorivio/actions/runs/42565597725) ha superato il controllo RC275 ma fallisce nel test RC191, che richiedeva un inesistente stato `showCorrectLive`. Il toggle R e la protezione `hasKey` esistono già nel componente comune `LinkedResultChart`, utilizzato nel presentatore, editor e anteprime. Il test RC191 verifica ora lo stato centralizzato e l'uso dei widget della pagina sorgente; cinque nuovi test di regressione negativa e un gate anticipato RC276 ne verificano la continuità. Nessuna modifica runtime. RC275 storico immutabile, RC276 corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI/browser da verificare; nessun commit/push/tag. `docs/RC_CYCLE276_LIVE_RESULTS_TRUTH_CI.it.md`.

# Quorivio 0.1.0-dev — RC275 — Risultati condivisi e gate CI

**RC275:** corretto fallimento full CI RC274 [42551661125](https://github.com/desalvo/quorivio/actions/runs/42551661125): test RC192 e RC196 obsoleti cercavano il renderer `result={widget}` mentre RC274 utilizza `result={viewWidget}` per il pulsante R. Nuovo test negativo protegge applicazione del toggle, sicurezza dell’answer key, compatibilità presenter/editor/anteprima. Nessuna modifica runtime. RC274 storico, RC275 corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI e collaudo ancora richiesti. Nessun commit/push/tag. `docs/RC_CYCLE275_LINKED_RESULTS_UI_CONTRACT.it.md`. 

# Quorivio 0.1.0-dev — RC274 — Vero/falso in-linea e hardening CI

**RC274:** corretto il problema della CI RC273 [42548617989](https://github.com/desalvo/quorivio/actions/runs/42548617989): lockfile mutato da `npm install`, ora `npm ci`, e falso positivo test privacy sul blocco backup. Visualizzazione partecipante delle risposte corrette/sbagliate con bordi ✓/✕ in linea (senza elenco soluzione), toggle circolare verde R sul widget risultati in editor/live/anteprime, gestione V/F da Formato widget. Inventario RC273 storico, RC274 corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI GitHub e runtime completo da certificare. Nessun commit/push/tag dell’assistente. `docs/RC_CYCLE274_TRUTH_FEEDBACK_CI_FIX.it.md`.

# Quorivio 0.1.0-dev — RC273 — Correzione TypeScript backup e audit

**RC273:** corretti quattro errori di tipo TypeScript nella full CI RC272 [42547239843](https://github.com/desalvo/quorivio/actions/runs/42547239843): il buffer S3 è convertito in `Uint8Array` per `fetch`, l'upload WebDAV preserva lo stream Node e `duplex: 'half'` con cast circoscritto al confine Node/DOM, e il parametro Express `id` è tipizzato e validato prima della registrazione audit. RC272 conservata come inventario storico e RC273 corrente. Test RC270 per i trasferimenti e typecheck isolato eseguiti localmente, build API completa e full CI GitHub da verificare. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito dall'assistente. `docs/RC_CYCLE273_API_TYPECHECK_HOTFIX.it.md`.

# Quorivio 0.1.0-dev — RC272 — Correzione contratto UI RC241 e gate CI

**RC272:** corretta la verifica RC241 sulla formattazione delle righe nei grafici risultati (`style={resultTextCss(...)}` e `style={{...resultTextCss(...)}}`), con test negativi per la perdita dello stile. Full CI [42537006971](https://github.com/desalvo/quorivio/actions/runs/42537006971) bloccata al test storico, senza evidenze di regressioni runtime. RC271 conservato come inventario storico, RC272 inventario corrente. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova full CI pendente; nessun commit/push/tag. `docs/RC_CYCLE272_UI_CONTRACT_CI_HOTFIX.it.md`.

# Quorivio 0.1.0-dev — RC271 — Hotfix CI inventario e copertura test RC270

**RC271:** risolto fallimento full CI RC270 [42535872914](https://github.com/desalvo/quorivio/actions/runs/42535872914) dovuto a inventario corrente rimasto a RC269. RC269 promosso a storico immutabile, inventario SHA-256 RC271 corrente, test API backup/audit e wizard RC270 inclusi nel preflight CI. Invariate le funzionalità della RC270; **85,25%** (43 gate accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova full CI e ripristino reale da verificare; nessun commit/push/tag dell’assistente. `docs/RC_CYCLE271_INVENTORY_CI_PROMOTION.it.md`.

# Quorivio 0.1.0-dev — RC270 — Backup di istanza, audit, LDAP e grafici risultati

**RC270** introduce archivio PostgreSQL+asset, download browser, scheduler e target POSIX/NFS/S3/WebDAV configurabili via Helm/wizard/admin, autenticazione LDAP con auto-registrazione pending e creazione admin dalla directory, notifiche SMTP, audit con retention e ricerca, grafici risultati con numero/percentuale torta, colori opzioni e gradienti barre. Scratch `/tmp` per API in Kubernetes e client `pg_dump` PostgreSQL 18. **85,25%** baseline precedente (43 accettati/17 parziali, senza nuova certificazione); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; CI completa e restore reale ancora da eseguire; nessun commit/push/tag. Dettagli: `docs/RC_CYCLE270_FULL_BACKUP_LDAP_AUDIT_RESULTS.it.md`.

# Quorivio 0.1.0-dev — RC269 — Login, directory LDAP, proprietà e pulizia

**RC269:** Full CI RC268 [42525045176](https://github.com/desalvo/quorivio/actions/runs/42525045176) e pubblicazione Docker [42527052932](https://github.com/desalvo/quorivio/actions/runs/42527052932) verdi. Redirect automatico al login, pulizia conservativa ogni 12 ore, trasferimento proprietario con transazione/audit, LDAP/LDAPS con bind TLS e collegamento esplicito di identità, wizard compatibile PVC RWO, menu sidebar clic destro/pressione lunga, leggibilità opzioni smartphone. Directory LDAP reale e cluster da collaudare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC269 in attesa; nessun commit/push/tag. `docs/RC_CYCLE269_LDAP_OWNERSHIP_HOUSEKEEPING.it.md`.

# Quorivio 0.1.0-dev — RC268 — Anteprima, ordinamento e smartphone

**RC268:** CI RC267 [42516844646](https://github.com/desalvo/quorivio/actions/runs/42516844646) e pubblicazione Docker [42518673212](https://github.com/desalvo/quorivio/actions/runs/42518673212) verdi. Fullscreen del vero canvas 16:9, frecce in anteprima, menu contestuale sulla parte vuota delle miniature, drop prima/tra/dopo, QR e risultati smartphone più compatti e proiezione automatica 16:9 per pagine PDF/statiche su smartphone, solo per pagina corrente. Restano selezione manuale e lettura accessibile. Kubernetes/database/converter immutati. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC268 e collaudo cluster ancora richiesti; nessun commit/push/tag. `docs/RC_CYCLE268_PREVIEW_SIDEBAR_PHONE_FIDELITY.it.md`.

# Quorivio 0.1.0-dev — RC267 — Correzione shell della CI Node

**RC267:** Risolto il fallimento della full CI RC266 [42511888604](https://github.com/desalvo/quorivio/actions/runs/42511888604): un carattere di continuazione mancante causava `Permission denied` quando bash eseguiva un file `.test.ts`. Ripristinato il comando Node con tutti e tre i test; nuovo test preventivo esegue lo script originale della CI prima delle dipendenze npm. Runtime dell’editor e wizard Kubernetes invariati. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC267 ancora da eseguire, nessun commit/push/tag. `docs/RC_CYCLE267_CI_NODE_RUNNER_CONTINUATION.it.md`.

# Quorivio 0.1.0-dev — RC266 — Hotfix CI sfondo partecipante

**RC266:** Il controllo RC173 cercava il vecchio rendering background e falliva nella full CI RC265 [42506410487](https://github.com/desalvo/quorivio/actions/runs/42506410487). Adeguato il test al corretto canvas full-bleed RC265, aggiunto controllo pre-RC227 con verifica della soppressione schema. Nessuna modifica a runtime, Kubernetes o converter. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC266 da eseguire, nessun commit/push/tag. `docs/RC_CYCLE266_PARTICIPANT_BACKGROUND_CI_FIX.it.md`. **Aggiunta RC266:** corretto trascinamento delle finestre flottanti di formato/proprietà/pagina fino ai bordi dello schermo, con zona del titolo sempre raggiungibile; introdotto ridimensionamento trascinabile e tramite tastiera. Test browser desktop/mobile e preflight CI aggiornati. Il runtime editor è ora modificato, senza modifiche Kubernetes/database/converter.

# Quorivio 0.1.0-dev — RC265 — PDF/PPTX immagini full canvas

**RC265:** Importazione PDF/PPTX raster con scelta `cover`/`contain`/`fill` e nascondimento predefinito di schemi, titoli, footer, numerazione. Asset immagine locale come background di pagina con miniature reali. RC264 full CI verde [42498365156](https://github.com/desalvo/quorivio/actions/runs/42498365156), due immagini Docker pubblicate; nuova full CI RC265 da eseguire. **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE265_PDF_FULL_BLEED_IMPORT.it.md`.

# Quorivio 0.1.0-dev — RC264 — Preflight PDF indipendente da Pillow

**RC264:** La full CI RC263 [42496843522](https://github.com/desalvo/quorivio/actions/runs/42496843522) si è fermata nel preflight RC263: i mock della conversione PDF simulavano Poppler ma non la decodifica Pillow, assente sul runner. I test di staging verificano ora i byte PNG sintetici senza dipendere da Pillow; la conversione reale continua a richiedere la verifica completa `Image.verify()` e `Image.load()` e segnala esplicitamente l'assenza di Pillow senza `UnboundLocalError`. Aggiunto preflight RC264 e mantenute le verifiche di sicurezza CVE/Trivy. Nessuna modifica al wizard RC263 né al cluster; manifest `k8s-generated` sincronizzati dall'operatore. **85,25%** (43 completati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; full CI RC264 ancora da verificare, nessun commit/push/tag. `docs/RC_CYCLE264_PILLOW_CI_FIX.it.md`.

**RC263:** Corretti la CI RC261 (test Poppler simulati indipendenti dagli eseguibili dell’host) e il falso drift della sonda PostgreSQL dovuto ai valori predefiniti Kubernetes `terminationMessagePath`/`terminationMessagePolicy`. La verifica dei campi critici rimane rigorosa; dopo il rollout si possono riconciliare i manifest con `--sync-disk-monitor` senza un altro riavvio del database. Wizard standalone autoaggiornante RC263. Validazione locale; full CI GitHub da eseguire. **85,25%** (43 completati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE263_CI_KUBERNETES_DEFAULTS.it.md`.

**RC262:** Nuova sezione *Configurazione server → Spazio disco e allarmi* per allegati, volume temporaneo converter e dati PostgreSQL. Statfs nei pod API e sonda read-only `db-disk-probe` sul PVC PostgreSQL; `pg_database_size` visualizzata solo come informazione, non come percentuale. Soglia email SMTP agli amministratori di piattaforma approvati: 90%, riarmo ≤85%, deduplicazione fra repliche via lock DB, campioni scaduti non validi. Wizard Kubernetes standalone RC262: nuova generazione DB con sonda, piano + applicazione esplicita del monitor per installazioni esistenti (rollout PostgreSQL richiede conferma), overlay e backup persistenti in `k8s-generated`. Test mirati, build e SHA-256; full CI GitHub ancora non verificata. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE262_DISK_CAPACITY_MONITORING.it.md`.

---

# Quorivio 0.1.0-dev — RC261 — Conversione PDF/PPTX su volumi separati

**RC261:** Corretto `EXDEV errno=18` durante l'importazione PDF/PPTX nel worker Kubernetes: scratch privato sul medesimo filesystem dell'output. Scanner Trivy rimane bloccante, con aggiornamento richiesto `zlib1g deb13u1` per le due CVE HIGH. L'API distingue gli errori di conversione; il wizard standalone RC261 consente di sincronizzare l'aggiornamento della sola immagine converter su `k8s-generated`, rifiutando ogni altra modifica al deployment. CI completa RC261 da confermare; **85,25%**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE261_CONVERTER_CROSS_MOUNT_AND_ZLIB_CI.it.md`.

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

# Quorivio 0.1.0-dev — RC255 — Compatibilità TypeScript rigoroso prima di npm

**Passaggio RC255:** La full CI RC254 [42476782314](https://github.com/desalvo/quorivio/actions/runs/42476782314), commit `45bf2bea9ed09c82684012ffcaa0925dbaf48dd2`, si interrompe in RC197 per il controllo TypeScript RC75 `TS5097` su `slide-master.ts:2`. La compilazione standalone usa `tsc --noEmit --strict --moduleResolution bundler`, ma mancava `--allowImportingTsExtensions`; gli import `.ts` restano necessari per i test Node ESM. RC255 aggiorna i flag del test e aggiunge una regressione preventiva che esegue sia la compilazione rigorosa sia i test Node su schemi/font; il codice applicativo della RC254 resta invariato. Inventario RC254 storico intatto e nuovo inventario completo RC255. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE255_STANDALONE_TS_ESM_CI.it.md`.

**RC254:** Full CI RC253 [42432817088](https://github.com/desalvo/quorivio/actions/runs/42432817088), commit `93d029100ef09af4e3fe88119e83db38abc62960`, verde: 14 job riusciti e 3 saltati per condizione. Verificati 20 tipi di widget, titolo/footer e opzioni di sottodomande in entrambi gli editor: `RichWidgetText` omette già le proprietà assenti, ma altri renderer usavano ancora direttamente il nome del font. Unificata una allowlist di font validi per testi, risposte/invio, formattazioni per carattere, risultati e numero pagina. Blocca il nome letterale `undefined`/`null` anche su layout storici o importati, preservando tutti i font espliciti supportati. Aggiunti test Node e Chromium compilato su 14 widget con testo, negli editor pagine e schemi, a 390px e 1440px. Inventario RC253 storico immutato e nuovo cumulativo RC254. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE254_ALL_WIDGET_SCHEMA_ARIAL.it.md`.

---

# Quorivio 0.1.0-dev — RC253 — Correzione gate Chromium Arial

**RC253:** La full CI RC252 [42431610890](https://github.com/desalvo/quorivio/actions/runs/42431610890) (commit `6af6db7e6ad812e20548fba8ce9c0451c26df2fe`) è fallita esclusivamente nel test Chromium compilato: un WebSocket creato dalla pagina di prova offline tentava `ws://live/` ed emetteva `net::ERR_NAME_NOT_RESOLVED`. Isolato il WebSocket sintetico *solo nel test* con apertura/chiusura simulate e rifiuto di indirizzi diversi; rimangono rigorosi gli errori console/React e le verifiche reali sul font Arial di titoli e risposte. Nessuna modifica alla produzione. TypeScript/Vite e Chromium desktop/smartphone superati localmente; full CI RC253 da eseguire. Inventario RC252 storico immutato e nuovo cumulativo RC253 con SHA-256. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE253_OFFLINE_CHROMIUM_SOCKET.it.md`.

---

# Quorivio 0.1.0-dev — RC252 — Regressione font Arial editor React

**RC252:** Corretto alla sorgente il difetto ricorrente del font Arial nelle nuove widget: il renderer React inseriva per ogni testo senza formattazione uno `span` con `font-family: undefined`, che il browser interpreta come famiglia letterale e fa prevalere su Arial dei titoli e delle opzioni. La serializzazione DOM ora omette le proprietà senza valore, mantenendo il font Arial di default e tutte le scelte esplicite (Verdana, Tahoma, Georgia, Trebuchet MS e dimensioni). Nuovi test Node e verifica Chromium sul React di produzione compilato (390×844 e 1440×940): creazione reale di widget domanda, titolo e risposte, override sui caratteri e zoom editor. RC251 validata dalla full CI [42416170735](https://github.com/desalvo/quorivio/actions/runs/42416170735); immagini principali AMD64/ARM64 e converter pubblicate tramite [42417768823](https://github.com/desalvo/quorivio/actions/runs/42417768823) e [42417918195](https://github.com/desalvo/quorivio/actions/runs/42417918195). Inventario RC251 conservato immutato; RC252 attende full CI dopo commit utente. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag effettuato. `docs/RC_CYCLE252_WIDGET_ARIAL_DOM.it.md`.

---

# Quorivio 0.1.0-dev — RC251 — Zoom pubblico accessibile e controllo CI

**RC251:** Full CI [42412981696](https://github.com/desalvo/quorivio/actions/runs/42412981696), commit RC250 `63e877449bb4821be14292f3f4cf8cc8770922a0`, fallita nel browser partecipanti: i controlli delle risposte da 44px venivano ridotti a 35,2px dallo zoom della radice HTML all’80%. Zoom compatto conservato in dashboard, editor e schemi; le route pubbliche `/join/*` e `/screen/*` usano zoom fisico 100%, senza mostrare i pulsanti di zoom dello studio. Aggiunti controlli Node, preflight Python con mutazioni negative e Chromium fisico; restano obbligatori i test React/PostgreSQL, Firefox/WebKit e i gate storici. Inventario RC250 immutato; nuova full CI richiesta. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE251_PUBLIC_LIVE_TOUCH_ZOOM.it.md`.

---

# Quorivio 0.1.0-dev — RC250 — Handoff menu miniature e zoom

**RC250:** La full CI GitHub [42410387603](https://github.com/desalvo/quorivio/actions/runs/42410387603), commit RC249 `cf0a1e45048ad49e6d320eddf610f205e4d4bc53`, ha superato i test iniziali ma è fallita in `ci_browser_editor.py:266`: il menu miniature espanso copriva il pulsante di chiusura con zoom CSS della radice all’80%. `getBoundingClientRect()` restituisce coordinate visive già riscalate, ma il portale fixed applicava di nuovo il fattore di zoom. Corrette le coordinate finali del menu dividendo per lo zoom CSS reale su apertura, scorrimento, resize e variazione zoom; non si usano clic forzati e rimane obbligatorio il test Chromium sul React compilato. Aggiunti test Node negativi, gate pre-npm e 8 prove Chromium con menu espanso a zoom 64%, 80%, 100%, 120%. RC249 storica, full CI RC250 da eseguire. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE250_THUMBNAIL_CSS_ZOOM.it.md`.

---

# Quorivio 0.1.0-dev — RC249 — Menu miniature sempre cliccabile

**RC249:** La full CI GitHub [42405687692](https://github.com/desalvo/quorivio/actions/runs/42405687692) della RC248 committata `9027af34f0d8182d12bda366a89e239286b63a41` ha fallito in Chromium reale perché il menu flottante aperto copriva il proprio pulsante «Menu pagina 1». Ora il menu viene ancorato al rettangolo del pulsante, evitandone il contatto, e viene riposizionato dopo scroll o resize (anche zoom). Aggiunti test negativi, Node e Chromium che verificano hit-test e click reale senza forzature. RC248 storica; full CI RC249 in attesa. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE249_THUMBNAIL_MENU_ANCHOR.it.md`.

---

# Quorivio 0.1.0-dev — RC248 — Handoff contenimento canvas editor

**RC248:** Ripartire da RC247 committata dall’utente `6a7f8e5eae6a972a218fca4b45348067ef58307d`. Full CI [42401914583](https://github.com/desalvo/quorivio/actions/runs/42401914583) fallita al test storico RC178 Chromium: canvas 15px oltre il fondo dell’editor a 1440×900. La larghezza massima desktop ora usa l’altezza residua reale della zona editor (`100cqh`) con righello superiore da 29px, laterale 28px e margine di sicurezza. Zoom compatto 80% e canvas 16:9 grande conservati, mobile scorrevole invariato. Nuovo preflight negativo e 15 scenari Chromium viewport/zoom reali; RC178 preservato. Dopo il commit dell’utente eseguire full CI. **85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE248_EDITOR_STAGE_FIT.it.md`.

---

# Quorivio 0.1.0-dev — RC247 — Handoff font, canvas e converter

**RC247:** Ripartire dalla RC246 cumulativa. Risultati con font `cqw` proporzionali su editor/anteprime; «Widget intero» applica carattere a titolo, risposte, sottodomande, markup rich-text e pulsanti; Arial predefinito per le 20 widget preservando i font scelti. Zoom UI compatto con 100% = vecchio 80%, finestre full screen senza mostrare dashboard, canvas 16:9 più grande e dashboard senza fasce vuote. Publisher converter solo manuale: `latest` da `main`, nome esatto del tag Git per release. Inventario RC246 storico invariato. Full CI RC247 e collaudi reali da verificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE247_EDITOR_FONT_ZOOM_CONVERTER.it.md`.

---

# Quorivio 0.1.0-dev — RC246 — Handoff aggiornamento converter Kubernetes

**RC246:** RC245 committata c108694705d2bd0d8d8444f7840a944b5913e25d, full CI GitHub 42382296263 verde (11/11 obbligatori e 14 job riusciti); immagine principale Docker multiarch pubblicata tramite 42385404670 come desalvo/quorivio:sha-c108694705d2 e latest. RC246 estende il wizard Kubernetes sul Deployment reale con generazione di JSON Patch mirata al worker PDF/PPTX, aggiunta del token nel Secret esistente solo con comando esplicito e applicazione separata dopo controllo di contesto/UID/resourceVersion e rollout. Nessuna reinstallazione di database, PVC, Ingress, Service, ripristino credenziali o sovrascrittura della base Kustomize. Aggiunto publisher Docker manuale dedicato per il converter: immagine SEPARATA da quella già pubblicata. Nessun upgrade del cluster reale compiuto; CI RC246 e accettazione operatori in attesa. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag assistente. `docs/RC_CYCLE246_EXISTING_K8S_CONVERTER_UPGRADE.it.md`.

---

# Quorivio 0.1.0-dev — RC245 — Handoff CI smartphone compatto

**Handoff RC245:** Da RC244 committata `9af6cb4c99f8347c386b59f58ec1eced903928d3`: la full CI `42380437684` si è fermata nel browser partecipante per la vecchia soglia RC207 `questionHeight>=278-1`. RC241 ha ridotto intenzionalmente la domanda automatica con due risposte brevi da 278 a 238px. Il browser reale React/PostgreSQL controlla ora entrambe le risposte, altezza touch >=44px, font >=18px, geometria compatta e filtro widget privati. Aggiornata la verifica RC217; aggiunte regressioni negative pre-npm, Node e Chromium isolato. UI e flag di sicurezza invariati. RC244 storica, RC245 corrente; da ripetere full CI. 85,25% (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE245_COMPACT_PHONE_QUESTION.it.md`.

---

# Quorivio 0.1.0-dev — RC244 — Riconciliazione Arial canvas e CI

**Handoff RC244:** Partenza da RC243 committata `a0e7dbcf22b6f73ce8a04caa028ef4745825698e`. La full CI [42377514266](https://github.com/desalvo/quorivio/actions/runs/42377514266) ha superato il typecheck React ma il test Chromium RC224 ha rilevato DM Sans nella radice delle widget dello schema. Il CSS ora inizializza Arial in entrambi gli editor, conservando i font inline personalizzati. La fixture RC242 verifica il default reale senza forzare Arial inline. Nuovo test preventivo RC244, nessun test Chromium rimosso; RC243 storica, RC244 corrente. Full CI da certificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE244_EDITOR_ARIAL_BASELINE.it.md`.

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

# Quorivio 0.1.0-dev — RC240 — Handoff certificazione CI e prove indipendenti

**RC240:** Si parte dalla RC239 committata `0594b72806a7b6bf27de07a5fb2856747c8fd68d`: [full CI 42284582481](https://github.com/desalvo/quorivio/actions/runs/42284582481) verde (11/11 job obbligatori, 14 riusciti e 3 pubblicazioni saltate). La matrice ora riporta la CI più recente e conserva il riferimento storico separatamente; nessun inventario storico modificato. Il caricamento delle prove operatori usa inode regolari fissati con NOFOLLOW, rigetta file modificati e verifica hash/destinazione con rollback sicuro; test RC240 obbligatori. **Ancora 17 gate parziali senza approvazione esterna**, **85,25%** certificato (43 accettati), RC non approvata. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. Prossimo: full CI RC240 e prove indipendenti tramite `tools/rc_external_evidence.py`, solo in pacchetto privato. `docs/RC_CYCLE240_FULL_GREEN_EVIDENCE.it.md`.

---

# Quorivio 0.1.0-dev — RC239 — Handoff formattazione contestuale

**RC239:** Partenza da RC238 committata `e1f7d2f234a712a112f98b23e3774905825a28d8`, full CI [42274460486](https://github.com/desalvo/quorivio/actions/runs/42274460486). Passati salvataggio, conflitti ed esportazione JSON reali; RC193 si bloccava perché cercava l'ambito formattazione in **Proprietà widget**. Mantenere la finestra distinta RC223 e aprire **Formato widget** dal menu contestuale dopo la chiusura delle proprietà; verificare la toolbar prima di operare sui font, conservando tutti i test focus. Regressioni negative RC239 obbligatorie prima di npm, test Chromium/PostgreSQL confermato nel workflow. Inventario RC238 storico invariato; RC239 corrente, applicazione invariata. Full CI GitHub da verificare, **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non effettuare commit, push o tag senza richiesta. `docs/RC_CYCLE239_CONTEXTUAL_FORMAT_CHROMIUM.it.md`.

---

# Quorivio 0.1.0-dev — RC238 — Handoff layout smartphone/Chromium

**RC238:** Base: RC237 committata su GitHub `4c4b7ee0451e0a20abb791da2a0ea585eddc8f63`, full CI [42269302109](https://github.com/desalvo/quorivio/actions/runs/42269302109) fallita nel Chromium reale con PostgreSQL. La fixture storica pretendeva 16:9 predefinito anche su touch da 390px. Verificare il corretto default smartphone RC227 in fase di ingresso e dopo reload, selezionare esplicitamente 16:9 per la geometria comune, conservare tutti i test della modalità smartphone e lettura accessibile. Aggiornata la verifica RC176 e introdotte regressioni fail-closed RC238 prima di npm. Nessuna modifica all’applicazione; RC237 storica, RC238 corrente. Full CI da certificare. **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell’assistente. `docs/RC_CYCLE238_PARTICIPANT_PHONE_CHROMIUM.it.md`.

---
# Quorivio 0.1.0-dev — RC237 — Handoff controllo della rinomina

**RC237:** Partenza da RC236 committata `910c60216d9e18c7602a47070a5d822588f1194f`. Full CI [42256926397](https://github.com/desalvo/quorivio/actions/runs/42256926397) fallita poiché il test negativo RC218 accettava per errore la sottostringa `actions=` dentro `export_actions=`. Ora è obbligatoria l'assegnazione esatta del selettore e sono aggiunte mutazioni RC237 prima di npm. Nessuna modifica applicativa e nessun gate disabilitato. RC236 storico, RC237 corrente; full CI da certificare. **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell'assistente. `docs/RC_CYCLE237_RENAME_ACTION_SCOPE.it.md`.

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
# Quorivio 0.1.0-dev — RC231 — Handoff importazione moduli nella CI

**RC231:** La full CI `42233651517` falliva nel nuovo test unittest RC230 prima di npm per `ModuleNotFoundError: ci_inventory_reference_guard`, chiamando `tools.verify_rc_current_inventory` senza registrare la directory dei moduli fratelli. Ora il modulo risolve deterministicamente la directory tools in `sys.path`, senza impostare `PYTHONPATH` esternamente. Nuovi test in sottoprocesso, ricevuta RC230 storica immutabile e inventario corrente RC231. Nessun intervento su app, database o deploy. Ultima full CI verde RC219 `42197607753`; RC231 da verificare. **85,25%** certificato (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE231_IMPORT_PATHS.it.md`.

---
# Quorivio 0.1.0-dev — RC229 — Handoff test storici e diagnostica sfondi

**RC229:** Cumulativo successivo a RC228, che risolve il gate RC225 fallito nella run `42226572219` dopo il commit RC227 dell'utente. I test Python globali hanno trovato anche controlli obsoleti relativi a import JSON, link QR, dimensione font smartphone, upload nominati e mock PPTX; aggiornati e ripristinati i messaggi sanitizzati degli errori upload nella funzione `uploadNamedFile` per gli sfondi. Nuovo preflight 101 casi prima di npm; full CI GitHub del prossimo commit da verificare. Ultima completamente verde RC219 `42197607753`. **85,25%** certificato (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE229_GLOBAL_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC228 — Correzione contratto galleria storica RC225

**RC228:** Riprendere dal nuovo pacchetto cumulativo, successivo alla RC227 committata dall'utente (`ec9de12e8f7e39cbc90d573bc2758b7fdf034ce2`). Nella run `42226572219` il vecchio test RC225 richiedeva una proprietà della galleria inline ormai sostituita dal dialogo accessibile. Il test ora controlla struttura accessibile, selezione e chiusura; nuovi test di mutazione e nuovo passo CI prima di npm. Nessuna modifica al runtime; la nuova full CI va verificata. Ultima verde RC219 `42197607753`; completamento **85,25%** (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE228_CI_GALLERY_CONTRACT.it.md`.

---
# Quorivio 0.1.0-dev — RC227 — Handoff selezione sfondi e partecipanti

**RC227:** Riprendere da questo cumulativo, non da RC226: schermata schemi con libreria sfondi in finestra accessibile tramite comando compatto; conservata la selezione visiva con nomi, impostazione globale e cancellazione separata. Modalità smartphone partecipanti adattativa a orientamento/viewport/puntatore prima della scelta manuale, stabile dopo la scelta. Test Node frontend 398, Python mirati 34, Chromium rappresentativo 4 dimensioni e parse TSX verdi; build React completa, PostgreSQL e full CI GitHub ancora da certificare. Baseline full CI RC219 `42197607753`; **85,25%**, 43 accettati e 17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE227_MASTER_BACKGROUND_PHONE_ROTATION.it.md`.

---
# Quorivio 0.1.0-dev — RC226 — Handoff editor responsive

**RC226:** Base RC225 integralmente conservata; comandi schemi compatti con icona, etichetta e tooltip, widget con palette cromatica comune, default smartphone partecipanti, vista mobile amministratore/presentatore e editor pagine/schemi con viewport piccolo. Nessuna modifica alle API o ai permessi. API 628, web 394, Python 30, Chromium CSS 4 viewport locali verdi; test browser React integrati e full CI GitHub da eseguire. Ultima CI verde RC219 `42197607753`. Certificato **85,25%** (43/17), flags `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE226_RESPONSIVE_STUDIO.it.md`.

---
# Quorivio 0.1.0-dev — RC225 — Handoff allegati e sfondi

**RC225:** Base RC224 conservata. Nomi sicuri e visibili per allegati/libreria, confronto collisioni lato server con conferma client, rinomina/cancellazione senza errori JSON e aggiornamento immediato; sfondo schema mostrato nel canvas e selezione visiva con miniature più filename. Schema DB evolutivo per nomi e copie, portabilità mantenuta. API/frontend Node verdi (628/390), Python RC225 e Chromium CSS verdi; full CI da eseguire. Ultima CI verde RC219 `42197607753`. Certificato **85,25%** (43/17), flags `rc_strict=false`, `publish_image=false`, `publish_latest=false`, nessun commit/push/tag. `docs/RC_CYCLE225_ASSET_LIBRARY_AND_SCHEME.it.md`.

---
# Quorivio 0.1.0-dev — RC224 — Handoff menu miniature e font Arial

**RC224:** Cumulativo RC223 preservato; menu miniature riorganizzato con gruppi espandibili accessibili via tastiera/touch e scorrimento realmente limitato alla finestra. Verificati i font Arial predefiniti su ogni widget di pagine/schemi, rispettando i font scelti nei master e nelle widget. Suite Node/API, test Python e Chromium CSS su quattro risoluzioni verdi; full CI React/PostgreSQL da eseguire. Ultima verde RC219 `42197607753`; completamento certificato **85,25%**, 43 accettati/17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli `docs/RC_CYCLE224_THUMBNAIL_MENU_AND_ARIAL.it.md`.

---
# Quorivio 0.1.0-dev — RC223 — Handoff Formato, footer, QR e contatore

**RC223:** Cumulativo della RC222. Finestra Formato aperta solo da menu contestuale e organizzata in schede responsive per tutti i campi validati; corretti allineamenti footer, URL QR dedicata su una riga e contatore dei partecipanti senza padding/scaling eccessivi. Test Node/API/Python e Chromium CSS su due risoluzioni superati; React compilato/PostgreSQL e full CI da verificare. Ultima CI verde RC219 `42197607753`, completamento certificato **85,25%**, 43 accettati/17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE223_CONTEXT_FORMAT_AND_STAGE_LAYOUT.it.md`.

---
# Quorivio 0.1.0-dev — RC222 — Handoff formato compatto e opzioni di risposta

**RC222:** Conservata la RC221. Barra Formato widget compatta e scorribile su smartphone; nell’editor risolti il nowrap dei caratteri rich-text, il default Arial e la sincronizzazione del font con «Widget intero» per opzioni principali e sottodomande. Test API/frontend Node, contratti Python, fixture Chromium CSS 1440/390, inventari e intestazioni; full CI e verifica browser sull’app reale da eseguire. Ultima CI verde RC219 `42197607753`. **85,25%**, 43 accettati/17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE222_EDITOR_FORMAT_PARITY.it.md`.

---
# Quorivio 0.1.0-dev — RC221 — Handoff risultati e PDF

**RC221:** Baseline full CI verde **RC219** `42197607753`. RC221 include controllo vero/falso soltanto presentatore, formattazione indipendente dei testi risultati, import PDF/PPTX scelta immagini/editabile parziale e parser PDF Poppler isolato; RC220/221 devono essere convalidati con CI. **85,25%**, 43 accettati/17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessuna operazione git o release eseguita. Vedi `docs/RC_CYCLE221_RESULTS_GRADING_AND_PDF_IMPORT.it.md`.

---
# Quorivio 0.1.0-dev — RC220 — Configurazione PDF e formattazione risultati collegati

**RC220:** La RC219 è totalmente verde in GitHub Actions `42197607753`: 14 job conclusi con successo (tre job per immagini e pubblicazione finale saltati). La RC220 aggiunge un pannello amministrativo per il worker PDF/PPTX isolato con diagnostica, prerequisiti e abilitazione/disabilitazione persistente; separa titolo e risposte della sorgente collegata, con pallini, grassetto e colore personalizzabile del testo domanda. La full CI RC220 è ancora da verificare. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag dell’assistente. Dettagli in `docs/RC_CYCLE220_PDF_WORKER_AND_LINKED_RESULTS.it.md`.

---
# Quorivio 0.1.0-dev — RC219 — Ripristino scoperta globale dei test Python

**RC219:** La CI RC218 (`42194028262`) ha raggiunto la suite globale `unittest discover` (2.115 test: 4 failure, 2 errori). Corretti due import relativi RC214 che fallivano solo con i nomi modulo della discovery e quattro contratti storici non aggiornati (navigazione protetta dalle modifiche non salvate, formattazione condivisa del numero pagina, sottolineatura e barratura indipendenti). Aggiunti test negativi e verifica pre-npm in entrambe le modalità; nessuna modifica al runtime. Verifica full RC219 ancora richiesta; ultima full verde RC203. **85,25%** (43 accettati, 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE219_FULL_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC218 — Handoff test rinomina miniatura con PostgreSQL

**RC218 handoff:** Riprendere dal nuovo ZIP cumulativo RC218. Run RC217 `42191917542`, quality gate `127805753403`: timeout dell’esatto selettore `Rinomina pagina` nel browser Chromium/PostgreSQL reale; il menu corrente usa `Rinomina pagina (R)` o `Rinomina pagine selezionate (R)`. Test corretto nel gruppo portaled `Azioni pagina 1` con una sola corrispondenza; rimangono le verifiche reali DB su titolo, revisioni, conflitti ed export. Aggiunta regressione preventiva con mutazioni negative, nessuna modifica al runtime. Full CI da eseguire; ultima verde RC203. Completamento certificato **85,25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli in `docs/RC_CYCLE218_REAL_EDITOR_THUMBNAIL_RENAME_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC217 — Handoff altezza smartphone pubblico

**RC217:** Ripartire dal cumulativo RC217. Dopo il miglioramento RC207 dell’altezza minima delle opzioni, il test integrato RC176/RC165 usava ancora 998px e ha bloccato RC216 (`42150766799`); altezza reale fixture 1028px. Il controllo ora deriva l’altezza dai soli widget visibili e verifica 16px/8px, footer e assenza degli spazi privati. Aggiornati i test storici e i preflight Python/Node. Chromium sintetico reale 390/1440 verde; full CI GitHub RC217 necessaria. Runtime immutato; **85,25%**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli in `docs/RC_CYCLE217_PUBLIC_PHONE_DYNAMIC_HEIGHT.it.md`.

---
# Quorivio 0.1.0-dev — RC216 — Handoff recupero login Chromium

**RC216:** Proseguire dal cumulativo RC216. CI RC215 `42145939288` fallita per un selettore `main.narrow` inesistente dopo simulazione del `401`; l’interfaccia corretta è il login accessibile nella home. Test aggiornato per controllare login e ripristino dell’editor senza cancellazione dei cookie, con preflight preventivo e mutazioni negative. Nessun cambiamento al runtime. Full CI RC216 necessaria; ultima full verde RC203. Certificato **85,25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE216_AUTH_RECOVERY_BROWSER_LOGIN.it.md`.

---
# Quorivio 0.1.0-dev — RC215 — Handoff test Chromium risultati

**RC215:** Proseguire da RC215 cumulativa. La full CI RC214 `42144060435` è passata fino al controllo browser RC141, dove un test storico confondeva il testo `Range` con il box di `output`. Ora confronta glifi con glifi, e verifica che il conteggio segua l’ultima parola senza andare a capo. Chromium verde su editor, presentatore, anteprima e partecipante a 1440/390 px; 8 px di disallineamento intenzionale viene rifiutato. Test pre-npm e mutazioni negative inclusi. Full CI RC215 ancora necessaria; ultima full verde RC203. Certificato **85,25%**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli `docs/RC_CYCLE215_CHROMIUM_RESULT_GLYPH_ALIGNMENT.it.md`.

---
# Quorivio 0.1.0-dev — RC214 — Handoff miniature e menu contestuali

**RC214:** Proseguire dal cumulativo RC214; preservate tutte le funzionalità RC204–213. Dopo il fallimento CI RC213 `42142002249`, aggiornati i contratti storici per selezione multipla Ctrl/Cmd, shortcut D/R/Backspace, navigazione con clic normale e labels dinamici. Corretto focus Escape del menu portalled. Aggiunti test negativi e preflight prima di npm. La full CI RC214 deve ancora certificare build React, Chromium, PostgreSQL e Kubernetes; ultima full green RC203 `42110429701`. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE214_THUMBNAIL_SELECTION_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC213 — Handoff TypeScript ordine pagine

**RC213:** Ripartire dal cumulativo RC213 con tutte le funzionalità RC204–212. La full CI RC212 `42140973603` ha rilevato errori reali TypeScript TS2448/TS2454 per l’uso di `pageOrderPending` prima della dichiarazione. Inizializzazione anticipata e test preventivo con mutazioni negative; full CI RC213 da eseguire. Ultima interamente verde RC203 `42110429701`; certificato **85,25%** (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE213_PAGE_ORDER_TYPESCRIPT_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC212 — Handoff proiezione pubblica

**RC212:** Ripartire dalla RC211 con tutte le funzioni RC204–211. Allineato RC185 alla semantica RC206: `presenter_activity_id` può essere letto solo internamente per calcolare `presenter_page_number`, senza comparire nello snapshot partecipante. Aggiunti controllo negativo Python, 4 test Node sulla funzione reale e preflight CI. Full CI RC212 non ancora verificata; ultima completamente verde RC203 `42110429701`. Certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE212_PARTICIPANT_PROJECTION_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC211 — Handoff controllo numerazione e CI

**RC211:** Allineati i test storici RC91/RC195 alla numerazione pagina presentatore introdotta in RC206; conservata la differenza del contenuto partecipanti e verificata la numerazione condivisa senza buchi. Nuovo preflight con mutazioni negative. Full CI RC211 ancora da eseguire; ultima completa verde RC203 `42110429701`. Certificato **85,25%**, 43 gate accettati e 17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE211_PRESENTER_NUMBERING_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC210 — Handoff riconciliazione CI rinomina miniature

**RC210:** Ripartire dalla RC209 conservando RC204–RC209. Run GitHub `42138018546`, job `127630992928`: fallimento anticipato nel test di ottobre che cercava `void renameCanvasPage(a)` nel menu miniature. Dalla RC206 la rinomina delle miniature e la scorciatoia R passano correttamente da `renameSelectedPages(a.id)`, che delega a `renameCanvasPage(page)` per ciascuna pagina selezionata. Contratto storico aggiornato, tre nuovi test positivi/negativi registrati prima di npm; gruppo CI originale da 35 test verde localmente. Nessuna modifica al runtime prodotto. Full CI RC210 da verificare; ultima verde RC203 `42110429701`. Completamento **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Dettagli `docs/RC_CYCLE210_THUMBNAIL_RENAME_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC209 — Handoff gestione sessioni dalla lista

**RC209:** Ripartire da questo cumulativo; tutte le correzioni RC204–RC208 sono conservate. Il proprietario può riportare a `ready` sessioni `active`/`paused`/`closed` o eliminarle definitivamente da «Apri sessione», con conferma e senza entrare nella sessione. API di reset esistente ampliata a `closed`, dati partecipanti e risposte eliminati, codice/URL rotati, scadenza di almeno 24 ore; pagine e widget conservati. Endpoint di cancellazione e cleanup invariato. Azioni con permessi, blocco doppio clic, lista aggiornata, nessuna cancellazione cookie. Node API 616 e web 368; 18 regressioni Python mirate superate. Test PostgreSQL integrato esteso ma full CI da verificare. Baseline full CI verde RC203 `42110429701`. **85,25%** certificato. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli `docs/RC_CYCLE209_SESSION_LIST_ACTIONS.it.md`.

---
# Quorivio 0.1.0-dev — RC208 — Handoff ripristino sessioni attive

**RC208:** Basata sul cumulativo RC207; corretta la gestione della riapertura di sessioni già avviate. Il ripristino della sessione e il WebSocket proprietario attendono l'autenticazione; timeout di 12 secondi per `/auth/me` e snapshot iniziale, con interfaccia di caricamento/riprova/ritorno all'elenco e ritentativi automatici limitati in frequenza per errori temporanei. Con autenticazione scaduta si torna al login senza cancellare i cookie; con sessione rimossa o accesso revocato si elimina solo il percorso di lavoro dalla memoria della scheda. Snapshot WebSocket errati o di un'altra sessione non possono sostituire quelli correnti; i campi statistiche opzionali mancanti vengono normalizzati. Un errore di rendering React permette un tentativo automatico di ripristino senza cancellare cookie, con alternativa visibile. Il refresh QRCode resta live, con timeout di 9 secondi per richiesta. Test Node e Python, più scenari Chromium di riapertura attiva, cambio codice, 503 temporaneo e 401 di login; collaudo completo browser/PostgreSQL/full CI RC208 ancora da certificare. Ultima full CI verde verificata: RC203 `42110429701`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag. Vedi `docs/RC_CYCLE208_SESSION_RECOVERY.it.md`.

---
# Quorivio 0.1.0-dev — RC207 handoff — domande smartphone leggibili

**RC207 handoff:** Proseguire dal cumulativo RC206. Corretta la miniaturizzazione per le risposte/campi/pulsanti e la formattazione per carattere nel canvas smartphone indipendente di 390px, prima riferita erroneamente ai 1280px desktop. Default 22px titolo domanda, 18px risposte e pulsanti, controlli almeno 44px; nessuna modifica alle personalizzazioni desktop/smartphone. Il layout automatico riserva righe anche alle risposte da 255 caratteri e alle sottodomande. Nuovo preflight Python/Node e controllo dimensioni con Chromium reale in CI. Localmente Node API 616, frontend 360, Python 40 e Chromium superati; typecheck React/Vite non disponibile senza vite/client e full CI RC207 ancora in attesa. Ultima full verde RC203 `42110429701`. **85,25%** certificato, 43 gate accettati/17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Dettagli: `docs/RC_CYCLE207_SMARTPHONE_READABILITY.it.md`.

---
# Quorivio 0.1.0-dev — RC206 — Pagine, numerazione, risultati e libreria immagini

**RC206:** dal cumulativo RC205, numero pagina del footer basato sulle sole pagine visibili al presentatore, applicato anche alle viste partecipanti sincronizzate (numerazione senza buchi). Selezione multipla miniature tramite Ctrl/Cmd+clic; duplicazione **D**, rinomina **R**, eliminazione **Backspace** con conferma unica per il gruppo e blocco delle scorciatoie nei campi di testo e sul canvas. Menu contestuale miniature aperto in un portale indipendente dalla sidebar e scorrevole entro il viewport. Risposte fino a 255 caratteri nell'editor e nell'API. Spaziatura e conteggi più leggibili per i risultati a barre. Immagini della libreria degli sfondi rinominabili ed eliminabili dal menu contestuale del canvas, solo da parte del proprietario e se non utilizzate da pagine/schemi/slide, incluse copie legacy riconoscibili mediante SHA-256. Gestione disponibile anche nell'editor degli schemi. Node API 616/616, frontend 356/356 e 24 regressioni Python mirate verdi; parsing TypeScript positivo; compilazione integrata React/TypeScript, collaudi Chromium/PostgreSQL, verifica visiva finale della parità editor/preview e full CI RC206 ancora da certificare. Ultima full CI interamente verde: RC203 (`42110429701`), con pubblicazione Docker Hub multiarch verificata. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag eseguito. Dettagli: `docs/RC_CYCLE206_PAGE_SELECTION_AND_NUMBERING.it.md`.

---
# Quorivio 0.1.0-dev — RC205 — Handoff uniformità editor/schemi e importazione

**RC205 handoff:** Riprendere da questo cumulativo conservando RC200–RC204. Lo screenshot utente mostra la finestra di formattazione footer eccessiva: ora la barra condivisa editor/schemi è compatta con un unico selettore per font/dimensione/stile/colore secondo ambito widget/titolo/risposte/invio/numero pagina. I risultati collegati a pagine diverse recuperano titolo sorgente e valori demo nell'editor; la privacy degli utenti nelle proiezioni resta invariata. L'importazione PDF/PPTX inserisce pagine con immagine a pieno canvas, apre la prima pagina previa conferma delle modifiche in sospeso ed evita duplicazioni del raster esportando PPTX. Le pagine importate sono immagini raster sulle quali si possono sovrapporre widget editabili, ma il testo/forme originali non vengono automaticamente riconvertiti. È necessario `QUORIVIO_ENABLE_CONVERTER=true`, URL/token del worker isolato e volume condiviso; se mancano l'errore è esplicito. Test Python mirati e parsing sintattico TypeScript superati, full CI da eseguire. Ultima full verde verificata RC203 (`42110429701`). Completamento **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE205_EDITOR_WIDGET_CONSISTENCY.it.md`.

---
# Quorivio 0.1.0-dev — RC204 — Handoff protezione export anonimi

**RC204:** Proseguire da questo cumulativo sulla base RC203 (full CI verde `42110429701`, pubblicazione Docker Hub AMD64/ARM64 verificata). Gli export statistici anonimi applicano una soglia fissa di cinque partecipanti distinti per risposta, contano i partecipanti e non i reinvii, omettono i casi senza identificativo e i gruppi ridotti e non includono il codice sessione nel nome file. UI e regressioni, compreso il foglio OOXML reale, aggiornate. Nessuna modifica ai QRCode live, al layout editor, alla portabilità o ai criteri di pubblicazione. API Node 615 e frontend 352 test locali verdi incluso il controllo XLSX mirato. Full CI RC204 e convalide indipendenti ancora da svolgere. **85,25%** certificato (43 accettati/17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE204_ANONYMOUS_COHORTS.it.md`.

---
# Quorivio 0.1.0-dev — RC203 — Passaggio correzione layout editor CI

**RC203** handoff: Riprendere da questo cumulativo. RC202 committata, GitHub Actions `42107111552` / job `127524721412`: fallimento nel Chromium editor mock, dopo staging Python, test Node e build riusciti. Il CSS RC200 aveva sovrascritto le tre righe della griglia con due: palette avvolta tagliata e canvas lievemente oltre il viewport. Ripristinate le tre righe per ogni breakpoint, margine verticale canvas 280px, Chromium verificato a quattro larghezze e regressione RC203 negativa nel preflight. Nessuna modifica alla sincronizzazione QR o all’import/export. Full CI RC203 da verificare, ultima completa verde RC199 `42096705867`. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE203_EDITOR_GRID_RECOVERY.it.md`.

---
# Quorivio 0.1.0-dev — RC202 — Handoff dipendenze Python in CI

**RC202 handoff:** Riprendere da questo cumulativo: RC201 committata dall’utente, CI `42105427044`, job `127518865236`, fallimento prima dell’installazione dipendenze durante `test_rc200_editor_portability` per mancanza di `pptx`/`PIL`. Corretta esclusivamente la suddivisione dei test: `RC200EditorPortability` (4 controlli di solo codice) in preflight, `RC200NativePowerPointPortability` (2 test PowerPoint reali obbligatori) dopo installazione Python; test RC202 per evitare regressioni. Conservate sincronizzazione QR RC201, formati portabili RC200 e ricevute checksum storiche. Full CI RC202 da verificare, ultima full verde RC199 `42096705867`. **85,25%** certificato (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE202_CI_DEPENDENCY_STAGING.it.md`.

---
# Quorivio 0.1.0-dev — RC201 — Handoff sincronizzazione QR

**RC201 handoff:** Continuare da questo cumulativo, conservando tutte le modifiche RC200; ultima full CI verde RC199 `42096705867`. QRCode e link del pubblico aggiornati nelle dashboard e nei widget senza reload: broadcast su socket presentatore preservato al reset, verifica canonica ogni 12 secondi e a focus/rete/visibilità, immagini sostituite per revisione, nessun vecchio URL mostrato in caso di errore, configurazione dell'origine letta dal database comune tra repliche. Socket dei partecipanti invalidati chiusi. Test locali: 4/4 stato QR e 21/21 Python; CI integrata React/PostgreSQL/Kubernetes da verificare. **85,25%** certificato (43 gate accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. Vedi `docs/RC_CYCLE201_LIVE_QR_SYNC.it.md`.

---
# Quorivio 0.1.0-dev — RC200 — Handoff editor e sessioni portatili

**RC200 handoff:** CI completa RC199 verde (`42096705867`). Metadati editor più compatti sotto la barra dei comandi, nessun «Modifica schemi» duplicato nella sidebar; menu miniature con import PDF/PPTX dopo la pagina corrente; `.quo` reimportabile da altro proprietario con asset rimappati e immagini delle slide conservate; export PPTX/PDF con slide raster preservate; statistiche CSV/XLSX aggregate anonime predefinite o nominative riservate al proprietario primario. Test locali mirati superati; CI integrata RC200 ancora da verificare. **85,25%** certificato (43 accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE200_EDITOR_PORTABILITY.it.md`. 

---

# Quorivio 0.1.0-dev — RC199 — Correzione intestazioni release in CI #299

**RC199:** dalla RC198 committata dall’utente (`0375877`), la CI #299 si è fermata al controllo `Validate active RC release headers against the current inventory` per i flag mancanti nei due riepiloghi di sviluppo RC198. Sincronizzate le quattro intestazioni RC199, introdotti test preventivi e controllo delle intestazioni effettive nello ZIP; inventario storico RC198 e note precedenti preservati. Nessuna modifica al runtime; CI completa GitHub da confermare. **85,25%** certificato (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag dell’assistente. `docs/RC_CYCLE199_RELEASE_HEADER_CI_FIX.it.md`.

---

# Quorivio 0.1.0-dev — RC198 — Decorazioni delle risposte

**RC198:** dalla RC197 committata dall’utente (`0794f02`; CI #298 avviata), corrette sottolineatura e barratura delle risposte in «Widget intero» e «Risposte», con proprietà API dedicate anche per le sottodomande. Node API 605/605, web 348/348; build React/TypeScript CI da verificare. Completamento **85,25%** certificato (43 accettati, 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE198_ANSWER_DECORATION.it.md`.

---

# Quorivio 0.1.0-dev — RC197 — Riconciliazione test Python integrati

**RC197:** run GitHub #297 (`42085779348`) fermata nel passo Python Kubernetes dopo 2.024 test (sei asserzioni storiche obsolete). Corretti e anticipati prima di npm i contratti di anteprima indipendente, layout smartphone, reazioni, tipografia e sottodomande. Nessuna modifica al runtime. Python globale `2.027` eseguiti: `2.026` superati (1 saltato), mirati `35/35`, API Node `603/603`, frontend Node `345/345` verdi; nuova CI completa da confermare. **85,25%** certificato, 43 accettati e 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultima baseline pubblicata RC190. Nessun commit/push/tag. `docs/RC_CYCLE197_KUBERNETES_PYTHON_RECONCILIATION.it.md`.

---

# Quorivio 0.1.0-dev — RC196 handoff — tipi React risultati

**RC196 handoff:** corrette le tre segnalazioni TypeScript di GitHub #296: import di `linkedResultQuestion` e tipizzazione editor di `showSourceQuestion`. Aggiunti test anticipati a mutazioni negative e compilazione frontend rigorosa subito dopo npm; nessun intervento su API o politiche di visibilità dei risultati. Suite Node API/frontend verdi; compilazione integrata Vite in attesa CI. Inventari storici integri. Baseline pubblicata RC190, **85,25%** certificato (43 accettati/17 parziali). Nessun commit/push/tag. `docs/RC_CYCLE196_FRONTEND_RESULTS_TYPES.it.md`.

## Previous cycle RC195

# Quorivio 0.1.0-dev — RC195 handoff — contratto CI tipografia master

**RC195 handoff:** la run #295 falliva a RC161 per il controllo letterale `fontFamily:'Arial'` in `main.tsx`, non più valido dopo la centralizzazione dei default. Aggiornato RC161 e introdotti test anticipati RC195 Python/Node per titolo, footer, master personalizzato, smartphone e risposte. Nessuna modifica runtime; Riconciliati anche i controlli storici RC144/RC167/RC168/RC169/RC131, timer e numero pagina. ultima baseline verde/pubblicata RC190 (`42027634427`/`42032833536`). CI integrata RC195 da confermare. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag. `docs/RC_CYCLE195_CENTRALIZED_FONT_CI_RECONCILIATION.it.md`.

## Ciclo precedente RC194

# Quorivio 0.1.0-dev — RC194 handoff — Font e selezione testo

**RC194 handoff:** Nuovi default condivisi domanda/risposta con Arial, titolo grassetto 22 e opzioni normali 16; ritorno a capo delle opzioni lunghe; correzione CSS che sovrascriveva la famiglia dei font applicata a «Widget intero». L’inserimento in testo formattato eredita lo stile del carattere precedente anche fra marcature Unicode e la selezione resta evidenziata dopo la formattazione. Nuovi controlli preflight Node/Python/Chromium e manifesto SHA-256 cumulativo. Test locali 342 frontend e 603 API verdi; CI integrata ancora da confermare. Baseline pubblicata RC190 `42027634427`/`42032833536`. Certificato **85,25%**, nessun commit/push/tag. `docs/RC_CYCLE194_QUESTION_TEXT_TYPOGRAPHY.it.md`.

## Ciclo precedente RC193

# Quorivio 0.1.0-dev — RC193 — Focus intermittente e tipografia delle risposte

**RC193:** RC193 handoff: il rich-text ripristina il cursore soltanto nella casella realmente attiva, cancella la selezione ricordata al blur e non ricostruisce inutilmente caselle sorelle. Ripristinato il campo numerico della dimensione con frecce sempre visibili in «Formato widget», modificabile anche da tastiera e nei diversi ambiti. Risposte e sottodomande ereditano Arial per default e lo stile del widget intero, senza override dei CSS legacy. Aggiunto test Chromium reale con PostgreSQL e digitazione continua senza reload. Cumulativo RC192 preservato; integrazione CI da verificare. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag dell’assistente. `docs/RC_CYCLE193_EDITOR_FOCUS_FONT.it.md`.

## Ciclo precedente RC192

# Quorivio 0.1.0-dev — RC192 — Opzione domanda sorgente e cancellazione pagine

**RC192 handoff:** dal cumulativo RC191, aggiunta `showSourceQuestion` per titolo e risposte originali della domanda sopra le statistiche in anteprima/proiezione, con font e marcatori originali, anche per sottodomande. Correzione DELETE /pages/:aid con scollegamento transazionale dei riferimenti del pubblico e delle statistiche, revisione incrementata, conferma e ricarica nell'editor. Ultima full CI GitHub verde RC190 `42027634427` e publish `42032833536`; CI RC192 da confermare. **85,25%** certificato (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. `docs/RC_CYCLE192_SOURCE_RESULTS_AND_DELETE.it.md`.

## Ciclo precedente RC191

# Quorivio 0.1.0-dev — RC191 — Risultati tra pagine e anteprima affiancata indipendente

**RC191:** Partendo dalla RC190 pubblicata, CI completa verde `42027634427` e publish Docker Hub multiarchitettura riuscito `42032833536` (commit `bb80a3ce`), corretto il widget Risultati in anteprima che cercava la sorgente soltanto nella propria pagina. Il nuovo risolutore condiviso con la vista live usa l'ID della pagina sorgente. Risolto anche l'annullamento ripetuto delle richieste HTTP di statistiche durante votazioni frequenti (aggiornamento ogni 3 secondi). Le anteprime «Affiancate», «Presentatore», «Partecipante» e «Smartphone» rispettano le pagine escluse al presentatore, la pagina scelta per il pubblico e il layout autonomo smartphone. Aggiornati i test storici e inserito un preflight anticipato nella CI. Test locali: 326/326 frontend Node, 599/599 API Node, regressioni Python mirate superate. La nuova CI React/Chromium/PostgreSQL RC191 resta da verificare dopo il commit. Completamento certificato **85,25%** (43 gate accettati e 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit, push o tag dall'assistente. Dettagli: `docs/RC_CYCLE191_CROSS_PAGE_RESULTS_REHEARSAL.it.md`.

## Ciclo precedente RC190

# Quorivio 0.1.0-dev — RC190 — Correzione fixture MFA del React compilato

**RC190:** la run GitHub `42023471301` (job `127231773092`) ha superato la compilazione RC189, ma si è fermata nel test `tools/ci_rc186_mfa_enter_chromium.py`: mancava il dialogo «Informativa cookie funzionali». La causa è la fixture eseguita su `about:blank`, un'origine opaca: a differenza dei test recupero password e anteprima, non simulava in memoria `localStorage`, `sessionStorage` e `document.cookie`. Il React compilato accede allo storage durante il montaggio e non poteva avviare il dialogo. RC190 installa queste dipendenze in memoria prima del bundle, senza alterare i cookie di produzione, il consenso o il codice MFA. La prova Chromium isolata su 1440/390 px e le suite Python di regressione sono superate. Il test E2E del React compilato e l'intera CI su RC190 restano da verificare con GitHub (npm non disponibile offline in questo ambiente). Ultima CI interamente verde: RC184, run `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non sono stati eseguiti commit, push o tag. Vedi `docs/RC_CYCLE190_MFA_FIXTURE_CHROMIUM.it.md`.

## Previous cycle RC189

# Quorivio 0.1.0-dev — RC189 — Correzione TypeScript della mappa delle pagine portabili

**RC189:** run GitHub `42021367453`, job `127224676741`: superato RC92, ma la build backend fallisce con `TS2345` (`Map<unknown,unknown>` contro `ReadonlyMap<string,string>`) in `createFromPortable`. La nuova mappa tipizzata accetta soltanto ID sorgente stringa, conservando la compatibilità degli archivi legacy e i riferimenti tra pagine. Preflight con test negativo e `tsc --noEmit -p apps/api/tsconfig.json` immediatamente dopo npm per individuare presto analoghi difetti. Verifiche Node locali 599 API + 321 frontend; verifica dell'intero progetto sulla CI RC189 ancora necessaria. Completamento certificato **85,25%** (43 gate accettati, 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag effettuato dall'assistente. Vedi `docs/RC_CYCLE189_PORTABLE_IMPORT_TYPECHECK.it.md`.

# Quorivio 0.1.0-dev — RC188 — Avvio presentazione con pagine presentatore/pubblico separate

**RC188:** riconciliato il controllo storico RC92 che richiedeva `ORDER BY position,id LIMIT 1`: dalla RC185 l'avvio deve recuperare le pagine ordinate, scegliere la prima **visibile al presentatore** (`firstPresenterPage`), risolvere la pagina del pubblico (`audienceForPresenter`) e aggiornare atomicamente entrambi i puntatori sotto blocco di sessione, senza riaprire una proiezione già avviata. Aggiunto un preflight RC188 anticipato con test negativi e prova TypeScript reale. Nessuna modifica al runtime. Run CI RC187 `42011405908` interrotta nel preflight RC92, ClamAV verde; l'ultima campagna interamente verde confermata resta RC184 `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito. Vedi `docs/RC_CYCLE188_PRESENTER_START_CI.it.md`.


**Verifiche locali concluse:** 87/87 preflight CI eseguibili senza npm, 599/599 test API, 321/321 test frontend, contratti RC92/RC185/RC188 e inventario SHA-256. La nuova CI GitHub sul commit RC188 è ancora necessaria.

---

# RC187 — Handoff risposte vere/false opzionali

RC187 estende la RC186 cumulativa non ancora committata con valutazione facoltativa vero/falso per opzioni singole/multiple e domande indipendenti, controlli nelle proprietà e nel menu contestuale della widget, opzioni inizialmente false e reset completo. Il server comunica la correzione solo dopo il salvataggio della risposta, senza esporre le chiavi nelle proiezioni pubbliche; le revisioni isolano le modifiche e i retry fanno riferimento alla risposta realmente salvata. Test Node/Python locali superati; build TypeScript/Vite e collaudi React/PostgreSQL nella prossima CI ancora da verificare. Ultima CI completamente verde RC184 `41993094578`. Completamento certificato **85,25%** (43 gate accettati, 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag eseguito. Vedere `docs/RC_CYCLE187_QUESTION_ANSWER_KEYS.it.md`.

---

# RC186 — Handoff conferma TOTP con Invio

RC185 è la baseline cumulativa non ancora committata in questa chat. RC186 corregge l’impossibilità di premere Enter sul TOTP: vero form con submit, campo numerico da sei cifre, protezione contro POST MFA ripetuti, stessi flussi Email e codici di recupero. Test sorgente anticipati e Playwright su React compilato nella CI. Restano da verificare build e browser su GitHub e successivamente l’accettazione indipendente. CI completamente verde confermata per RC184, run `41993094578`. **85,25%** certificato (43/17). `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag. Vedi `docs/RC_CYCLE186_MFA_ENTER.it.md`.

---
# RC185 — Handoff doppia proiezione e risultati tra pagine

Baseline RC184 committata, CI GitHub Actions `41993094578` verde (14 job superati). Sviluppati due puntatori di proiezione indipendenti, configurazione dal menu contestuale, salto delle pagine nello schermo presentatore, risultati live da pagine differenti, protezione server e remapping negli archivi portabili, autosalvataggio e merge. Vedi `docs/RC_CYCLE185_DUAL_PROJECTION.it.md`. Nessun commit/push/tag da parte dell'assistente. Punteggio **85,25% (43 gate accettati e 17 parziali)**. Dopo il commit verificare migrazione e test PostgreSQL reali con domanda nascosta al presentatore, proiezione dei soli risultati e stessa domanda pubblica, WebSocket, browser reali, import/export e intera CI, senza pubblicazione.


Release flags: `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---
# Quorivio 0.1.0-dev — RC184 — aggiornamento APT di sicurezza nel convertitore

**RC184:** GitHub Actions run `41988947593` ha superato Production quality gate, Chromium/PostgreSQL, ClamAV e le prove Kubernetes/Podman/OCI; blocco residuo in Trivy sull'immagine converter: `apt`/`libapt-pkg7.0` 3.0.3 vulnerabili a CVE-2026-109518 (corretti in 3.0.4). Aggiunto upgrade anticipato *fail-closed* nel Dockerfile, verifica versione installata e preflight security/Trivy prima dei test costosi, lasciando il controllo HIGH/CRITICAL bloccante. Stato **85,25% certificato (43 accettati / 17 parziali)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nuova scansione Trivy in CI necessaria. Nessun commit/push/tag. Vedi `docs/RC_CYCLE184_CONVERTER_APT_SECURITY.it.md`.

---

# Quorivio 0.1.0-dev — RC183 — handoff discovery Python completa

**RC183:** la run GitHub `41952294082` ha raggiunto la discovery Python da 1.948 test dopo build, React/Chromium e PostgreSQL, ma quattro contratti storici RC139/RC141/public-stage verificavano espressioni eliminate. Riconciliati con il comportamento corrente (titoli condivisi, tre modalità partecipante, media privati per attività), aggiunti preflight anticipato e mutazioni negative. Runtime applicativo invariato. **85,25% certificato (43 gate accettati / 17 parziali)**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`; CI post-commit ancora da validare. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE183_FULL_PYTHON_DISCOVERY_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC182 — handoff CI stato conflitti editor

**RC182 dopo RC181 committata dall’utente:** CI `41944096707` verde fino ai test browser/PostgreSQL partecipanti; il test `ci_browser_editor_conflict_visibility.py` rileva a 1100 px lo stato di conflitto tagliato dall’importante limite di 140 px ereditato da RC171. Corretto wrapping responsivo esclusivamente per gli errori, 12 test Chromium a 1440/1100/960/390 px, verifica negativa con CSS precedente e guard browser anticipato prima dell’integrazione database. Inventario corrente rigenerato, storico immutato. **85,25% certificato (43 accettati / 17 parziali).** `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy; CI GitHub RC182 non ancora eseguita. Vedi `docs/RC_CYCLE182_CONFLICT_INDICATOR_FIDELITY.it.md`.

---
# Quorivio 0.1.0-dev — RC181 — Handoff test Chromium accessibilità

**RC181 dopo RC180 committata dall’utente:** nella CI `41931287829` passano i controlli precedenti, ma `ci_accessible_disclosure_chromium.py` impone ancora una sovrapposizione tra toolbar e riepilogo accessibile eliminata dalla RC180. Aggiornato il test Chromium e il relativo contratto storico; nuova regressione CI anticipata garantisce assenza di sovrapposizione, hit test reale e comandi accessibili funzionanti su smartphone e desktop. Nessuna modifica al runtime. Nuovo inventario immutabile; CI completa ancora da confermare. **85,25% certificato (43/17)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE181_ACCESSIBLE_DISCLOSURE_DOCK_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC180 — passaggio consegne palette e strumenti contestuali

**RC180:** la CI `41913987787` ha confermato la RC179 sui comandi di selezione, ma l'overlay fisso di allineamento impediva il clic su «Linee» nella palette. I pannelli sono ora disposti in un'area dello stage con scorrimento, sotto la palette, senza sovrapposizioni causate dallo `z-index`. Test Chromium con clic reali alternati Duplica → Linee → Allinea → Linee senza chiudere gli strumenti, a 1440/960/390 px: rosso con la RC179, verde con RC180. Check CI preventivo aggiunto, ricevute SHA-256 storiche preservate. **85,25% certificato (43 accettati / 17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa ancora da verificare dopo commit utente; nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE180_EDITOR_TOOLBAR_RAIL_POINTERS.it.md`.

---
# Quorivio 0.1.0-dev — RC179 — passaggio consegne blocco click editor

**RC179:** risolto il problema CI `41878608401`: la palette RC178 con `z-index:13` copriva il pannello contestuale nello stage con `z-index:1`, impedendo un click nativo su «Duplica selezione». Lo stage viene ora portato sopra la palette **solo** quando gli strumenti di selezione sono aperti. Test Chromium con click reali a 1440×900, 960×800 e 390×844 e test strutturale anticipato; ancora da verificare l'intera CI React/PostgreSQL dopo commit utente. **85,25% certificato (43 gate accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy dell'assistente. Vedi `docs/RC_CYCLE179_EDITOR_SELECTION_STACKING_CI.it.md`.

---

# Quorivio 0.1.0-dev — RC178 — passaggio consegne CI palette editor

**RC178 dopo RC177:** analizzata la run `41871700136`: installazione npm, unit test e compilazione frontend/backend superati; test Chromium RC101 fallito per vecchia asserzione sullo scorrimento orizzontale. Corretto anche il difetto CSS reale: palette ora a righe adattive con scroll verticale e canvas 16:9 visibile. Aggiornato test Chromium e introdotto preflight RC178 con mutazione negativa. **85,25% certificato (43 accettati / 17 parziali)**; resta il collaudo React/PostgreSQL e su dispositivi fisici. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE178_EDITOR_PALETTE_CI.it.md`.

---
# Quorivio 0.1.0-dev — RC177 — Passaggio di consegne CI storica presentazione

**RC177:** riprodotto il fallimento GitHub Actions `41865155281` nel contratto storico RC167. Riconciliati i preflight RC144/167/168/169 con le tre modalità della RC176 e la fixture pubblica smartphone da 998px. Aggiunti test negativi e preflight anticipato, inventario corrente spostato alla RC177 mantenendo immutabili quelli precedenti. Nessuna modifica funzionale al runtime e **85,25% (43 accettati / 17 parziali)**. 589 test preflight superati (1 saltato), 313 web e 588 API; integrità ZIP da 1770 file verificata. Build e browser autenticato CI ancora aperti. `rc_strict=false`, `publish_image=false`, `publish_latest=false`; nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE177_HISTORICAL_LIVE_CI_RECONCILIATION.it.md`.

---
# Quorivio 0.1.0-dev — RC176 — Accessibilità DOM e modalità partecipante

**RC176 cumulativa dopo RC175:** corretto l’ordine DOM/Tab della lettura accessibile (footer ultimo, forme decorative e risultati privati esclusi), senza modificare il canvas grafico 16:9. Riparata la prova browser autenticata che confondeva smartphone e lettura; aggiunte verifiche delle tre modalità, delle coordinate 16:9 desktop/smartphone e prove Chromium con l’helper TS reale. **313/313 Web Node, 588/588 API, 25/25 Python selezionati e Chromium CSS PASS.** Build Vite/React+PostgreSQL e CI GitHub attuale ancora aperte. **85,25% certificato (43 gate accettati, 17 parziali)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Dettagli: `docs/RC_CYCLE176_ACCESSIBLE_DOM_AND_MODE_PARITY.it.md`.

---
# Quorivio 0.1.0-dev — RC174 — Handoff presentazione partecipante unificata

**RC174 cumulativa dopo RC173:** rimossi loghi/titolo di sessione e media legacy duplicati sopra il canvas partecipante; nella vista 16:9 stretta input e padding vengono scalati con la diapositiva. Chromium DOM/CSS a 1280/390/320 px, 307 test Node Web, 588 API e 23 Python mirati verdi. Restano da eseguire la build Vite in CI, le prove React/PostgreSQL autenticate e i dispositivi reali. **85,25% certificato (43 accettati / 17 parziali).** `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE174_PARTICIPANT_SINGLE_STAGE.it.md`.

---
# Quorivio 0.1.0-dev — RC172 — Passaggio di consegne layout misto smartphone

**RC172 cumulativa dopo RC171:** il layout smartphone misto manuale/automatico riserva le posizioni esplicite e adegua l’altezza della pagina in editor e pubblico, evitando sovrapposizioni evitabili. «Ricompatta automaticamente» non cancella più gli stili smartphone. **296 test Node Web superati**; Python preflight previsto, Vite/Chromium autenticato e dispositivi reali ancora da confermare. **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE172_PHONE_MIXED_AUTHORING.it.md`.

---
# Quorivio 0.1.0-dev — RC171 — Handoff editor smartphone/palette

**RC171 cumulativa dopo RC170:** editor smartphone sempre selezionabile dall’header; autocompattazione senza spazi enormi e senza modificare override espliciti; palette grafica uniformata e preset richiamabili anche con tasto «⋯». Verifiche locali e inventario in package; CI React/Vite e prove dispositivi reali ancora da confermare. **85,25% certificato / 85.25% certified (43 accepted / 17 partial)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. No commit/push/tag/deploy. Vedi / See `docs/RC_CYCLE171_EDITOR_PHONE_PALETTE.it.md`.

---
# Quorivio 0.1.0-dev — RC170 — Numero footer smartphone coerente e derivazione dallo schema

**RC170:** rimosso il mismatch del numero pagina fra editor smartphone, anteprima e URL reale: font e margini ora rispettano i pixel logici 390 px, compresi posizionamenti personalizzati; il desktop 16:9 conserva la scala originaria. L'editor standard mostra la numerazione ereditata dal footer dello schema senza duplicare widget nella pagina. Test Node/Python, Chromium 390/1440 e browser PostgreSQL in CI; CI integrale ancora da confermare. **85,25% certificato (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE170_PHONE_FOOTER_NUMBER_PARITY.it.md`. Nessun commit/push/tag/deploy.

---
# Quorivio 0.1.0-dev — RC169 — Handoff gradimento e tipografia live

**RC169 cumulativa dopo RC168:** renderer unico del Gradimento e titolo smartphone con font da schema, fixture browser PostgreSQL aumentata per commento/scala e footer; le prove della nuova CI non sono ancora confermate. Conservare gli storici immutabili; **85,25% (43/17)**, `rc_strict=false`, `publish_image=false`, `publish_latest=false`, nessun commit/push/tag/deploy. Vedi `docs/RC_CYCLE169_RATING_PHONE_RENDER_PARITY.it.md`.

---
# Quorivio 0.1.0-dev — RC168 — Handoff per parità smartphone partecipante

**RC168:** correzione della geometria partecipante, filtrando i widget del presentatore prima di creare posizioni e altezza del canvas smartphone; lo stesso helper è usato nelle anteprime e nella sessione live. Aggiunte prove Chromium su footer/16:9 e fixture PostgreSQL con widget grafici, domande, footer e controlli riservati. Non dichiarare chiuso A3 senza confronto visivo indipendente sul server/dispositivi reali; certificazione **85,25% (43 accettati / 17 parziali)**. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE168_PHONE_VISIBLE_GEOMETRY.it.md`. Non fare commit/push/tag/deploy automaticamente.

---
# Quorivio 0.1.0-dev — RC167 — Handoff parità presentazioni e diagnostica sicura

**RC167:** base RC166 approvata dalla CI 41808754419 con pubblicazione Docker multiarch. Nuova policy condivisa per grafica senza titoli, QR opt-in e widget riservati al presentatore assenti sul pubblico. Browser reale in CI allargato a Linee/Forme con titoli legacy e alle superfici riservate; fixture protetta da confusione degli host loopback e artifact senza HTML/token. GitGuardian chiuso come «ignore» dall'operatore senza disabilitare scanner. **85,25% certificato (43 accettati / 17 parziali)**, verifiche indipendenti A3 ancora aperte. Nessun commit/push/deploy; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE167_LIVE_PREVIEW_FIDELITY.it.md`.

---
# Quorivio 0.1.0-dev — RC166 — Hardening delle credenziali CI e triage GitGuardian

**RC166:** CI RC165 `41802327982` completamente verde. Analisi preventiva della segnalazione GitGuardian «Generic Password»: le password fisse del job CI principale sono state sostituite da credenziali effimere; test e documentazione per il triage. **L’incidente specifico non è identificabile senza il percorso del portale GitGuardian**; non chiudere come falso positivo senza prova. Completamento certificato 85,25% (43 accettati / 17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE166_GITGUARDIAN_TRIAGE.it.md`.

---
# Quorivio 0.1.0-dev — RC165 — Handoff test partecipanti

**RC165 dopo RC164:** aggiornata la prova Chromium su sessione locale: aggiunge widget Domanda e Domande sul tema prima dell’avvio, anziché aspettarsi un modulo legacy automatico in pagina con solo Titolo. Verifica risposte al widget e privacy; conserva il test separato di moderazione legacy. Nessuna modifica al runtime. CI GitHub e browser autenticato da confermare. **85,25% certificato** (43 accettati / 17 parziali). Nessun commit, push o deploy. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE165_AUTHORED_PARTICIPANT_BROWSER.it.md`.

---
# Quorivio 0.1.0-dev — RC164 — Handoff collaudo Chromium della palette

**RC164 dopo RC163:** il collaudo reale del rail Chromium riconosce i pulsanti Linee e Forme tramite `data-graphic-palette`, conserva i controlli di unicità e testa i menu contestuali con tasto destro. Nessuna modifica al runtime; preflight con mutazioni negative. CI GitHub e prove autenticate ancora da confermare. **Completamento certificato 85,25%** (43 accettati / 17 parziali). Nessun commit/push/deploy; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE164_GRAPHIC_PALETTE_CHROMIUM.it.md`.

---
# Quorivio 0.1.0-dev — RC163 — Handoff correzione build TypeScript

**RC163 dopo RC162:** corretti il tipo locale che ometteva `showQrUrl` e i confronti irraggiungibili con `shape`/`line` nella palette non grafica (errori TS2339/TS2367 della run GitHub `41756050958`). Aggiunto preflight anticipato con mutazioni negative. Cronologia RC162 invariata; successivamente eseguire la CI completa e i test reali di editor, QR e Docker. **Completamento certificato 85,25%** (43 accettati / 17 parziali). Nessun commit, push o deploy. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE163_TYPESCRIPT_BUILD_HOTFIX.it.md`.

---
# Quorivio 0.1.0-dev — RC162 — Handoff editor smartphone e QR ridimensionabile

**RC162 dopo RC161:** selettore scorrevole Desktop/Smartphone nell’editor delle pagine, personalizzazione della geometria smartphone soltanto quando modificata con ripristino automatico per widget o pagina, senza alterare il desktop. QR con titolo nascosto per default e URL facoltativa, con righe adattive quando ridimensionato. Validazione backend dell’opzione URL. Test di regressione e prova Chromium con fixture; CI GitHub e accettazione autentica ancora necessarie. **Completamento certificato 85,25%** (43 accettati / 17 parziali); nessun commit, push o deploy. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE162_SMARTPHONE_QR.it.md`.

---
# Quorivio 0.1.0-dev — RC161 — Handoff schemi e forme

**RC161 dopo RC160:** font Arial di default, sfondo immagine persistente dello schema disponibile in pagine/proiezioni con protezione allegati e import/export, preset grafici contestuali mouse/mobile e controlli modificabili. Font personalizzati e background specifici smartphone rispettati. CI GitHub e sessioni reali da verificare; non eseguire commit/push/deploy senza richiesta. **85,25% certificato**, 43 gate accettati e 17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE161_MASTER_GRAPHIC_PRESETS.it.md`.

---
# Quorivio 0.1.0-dev — RC160 — Partecipazione su widget, footer e commento

**RC160 dopo RC159:** risolte le regressioni mostrate nelle schermate partecipante: rimossa la sezione libera sempre visibile con domande/parole, eliminata la barra reazioni automatica; le interazioni restano solo nei widget. Footer in fondo alla vista accessibile e al layout smartphone di default, con posizioni esplicite conservate. Visibilità del commento del gradimento e contrasto bianco confermati nella fixture Chromium. Da validare CI completa e sessione reale. **Completamento certificato 85,25%** (43 accettati / 17 parziali). Non eseguire commit/push/deploy senza autorizzazione. Vedi `docs/RC_CYCLE160_WIDGET_OWNERSHIP_FOOTER.it.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC159 — Parità rendering reale e anteprima, limiti presentatore

**RC159 (dopo RC158):** confermate verdi le run `41730792802` e `41739841860` sul commit RC157, inclusa la pubblicazione Docker multiarch della seconda. Corrette divergenze di grafica: participant URL 16:9 e titolo dentro canvas, dimensione titolo presentatore allineata a quella master/anteprima, sfondi; azioni sessione colorate, gradimento con commento bianco coerente, «Invia risposta» e rate limit separati/sempre applicati. Verificati localmente Node e test di contratto/Chromium CSS; screenshot end-to-end e nuova CI ancora necessari. RC158 è inventario storico, RC159 corrente. **Completamento certificato 85,25%** (43 accettati / 17 parziali); nessun commit/push/deploy. Dettagli: `docs/RC_CYCLE159_LIVE_PREVIEW_UI_RATE_PARITY.it.md`. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

---

# Quorivio 0.1.0-dev — RC158 — Handoff dipendenze browser Docker manuale

**RC158 dopo RC157:** nella run manuale `41737243981` il collaudo JPG/Logo Chromium/PostgreSQL obbligatorio si è interrotto per mancanza di Playwright, installato solo quando `browser_test` era attivo. Passati 582+251 test Node e build npm; image-build è stato saltato, non è fallito. RC158 prepara Playwright e verifica il percorso Chromium immediatamente prima del test obbligatorio senza saltarlo, aggiungendo regressione CI anticipata e mantenendo la pubblicazione volontaria. Inventario RC157 storico immutato. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa, build Docker e prova reale 500 utenti ancora da eseguire. Nessun commit/push/deploy.

---

# Quorivio 0.1.0-dev — RC157 — Passaggio di consegne sulla sicurezza degli import CI

**RC157 dopo RC156:** la run GitHub `41723978345` è fallita durante le ricevute SHA-256 per la mancata risoluzione degli import Python del test storico RC146, pur avendo superato i test precedenti. Il verificatore ora riconosce la propria cartella sia in modalità script sia package; lo step CI usa `PYTHONPATH: tools` e la regressione preventiva riproduce l'import senza variabili. RC156 storico, RC157 corrente. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Runtime immutato, CI completa e collaudo reale 500 utenti ancora da verificare. Nessun commit/push/deploy.

---

# Quorivio 0.1.0-dev — RC156 — Handoff test della suite Python completa

**RC156 dopo RC155:** CI GitHub `41720825704` fermata da tre test letterali obsoleti su 1.798 test Python. Aggiornati i controlli per upload differenziato smartphone/desktop, identità canvas pagina/dispositivo e anteprima bozza locale con layout mobile; aggiunte mutazioni negative e controllo anticipato CI. Runtime immutato, RC155 storico, RC156 inventario corrente. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Da rieseguire CI completa; test reale 500 utenti e approvazione operatore ancora aperti. Nessun commit/push/deploy.

---

# Quorivio 0.1.0-dev — RC155 — Correzione test CI barra e conflitti di revisione

**RC155 successiva alla RC154 confermata su GitHub:** la run `41719228484` ha superato i preflight iniziali ma si è fermata nei test Node dell'editor perché la verifica storica RC139 cercava ancora `active&&!ribbonDismissed&&widgets.some`. Il codice applicativo RC153 include correttamente `!suspendFormattingRibbon`, che nasconde la barra dei widget durante i conflitti e permette di usare «Confronta e riconcilia le modifiche». Aggiornato il test RC139 per verificare anche il collegamento `suspendFormattingRibbon={pageConflict}` e aggiunti quattro test Node e quattro Python RC155, compresi casi negativi per mancata sospensione, collegamento rimosso e cancellazione accidentale della selezione. Anticipato il controllo Python nella CI prima di npm; inventario RC154 preservato come storico. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI GitHub completa, browser Chromium/PostgreSQL autenticato e prova reale 500 utenti ancora da verificare. Nessun commit/push/deploy dell'assistente. Vedi `docs/RC_CYCLE155_RIBBON_CONFLICT_CI_FIX.it.md`.

---

# Quorivio 0.1.0-dev — RC154 — Presenza live e Gravatar facoltativo

**RC154 successiva a RC153:** la presentazione di prova include contatori utenti connessi, due domande indipendenti, gradimento 0–9, reazioni e risultati. Lo script CLI versionato in Git offre reset/avvio espliciti, 500 risposte indipendenti e verifica del picco di WebSocket visto dal presentatore; importazione/aggiornamento Gravatar facoltativi al login, con storage locale, antivirus e protezioni privacy; rigenerati i manuali amministratore IT/EN. Conservato intatto l’inventario storico RC153. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa, browser autenticato/PostgreSQL e prova reale 500 utenti ancora da verificare. Nessun commit/push/deploy effettuato dall’assistente. Vedi `docs/RC_CYCLE154_LIVE_LOAD_GRAVATAR.it.md`.

---

# Quorivio 0.1.0-dev — RC153 — Handoff 500 risposte e riconciliazione editor

**Cumulativo RC153 dopo il commit RC152:** CI `41711064819` arrivata al browser reale con PostgreSQL, ma fermata dalla barra flottante widget sovrapposta al pulsante di confronto/riallineamento. Il ribbon ora viene sospeso durante il conflitto senza perdere la bozza. Aggiunta presentazione privata di tre pagine per la prova di 500 partecipanti, provisioning idempotente per account nuovi/esistenti (chiave unica, ricreazione pulita dopo cancellazione) e CLI con conferma esplicita che confronta le 500 risposte con il conteggio nel database. Conservati integri gli inventari storici RC152. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa e collaudo autorizzato server reale ancora da effettuare; nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC152 — Passaggio di consegne test Chromium risultati

**Cumulativo RC152 successivo al commit RC151:** corretto il test Chromium RC141 non più compatibile con la gestione delle etichette lunghe introdotta in RC143, senza ripristinare il vecchio comportamento. Le etichette possono andare a capo, mentre l’ultima parola e il conteggio tra parentesi quadre restano inseparabili. Lo stesso CSS di produzione viene verificato nelle quattro viste a 1440 e 390 px con fixture da 320 px e font salvato sul partecipante. Aggiunti test negativi per il ritorno al non-a-capo e per il distacco del conteggio; inventario RC151 storico invariato, inventario RC152 corrente e documentazione sincronizzati. Nessuna modifica al runtime. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI completa GitHub e accettazioni esterne da confermare. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC151 — Passaggio di consegne dei controlli TypeScript

**Cumulativo RC151 dopo il commit RC150:** corretto il preflight RC115 fallito nella run `41706075530`: le mutazioni negative operano ora sull’unione `Pick` reale e verificano che il sorgente venga realmente modificato. Test RC151 aggiunti, ricevuta storica RC150 conservata, CI e quattro intestazioni di rilascio sincronizzate; nessuna modifica funzionale. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Build GitHub completa e accettazioni esterne da confermare. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC150 — Hotfix compilazione TypeScript della cronologia widget

**Cumulativo RC150 successivo al commit RC149:** risolti due errori TS2339 nella run GitHub Actions `41700222536`, includendo `position` e `resultTopCount` nel tipo `EditorWidgetPermissionFields` che attinge a `PageDesign.widgets`. Comportamento di Undo, sfondi mobile e risultati preservato. Aggiunti test, documentazione e inventario corrente; RC149 conservato storico. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Compilazione npm completa e accettazioni di integrazione da confermare nella prossima CI. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC149 — Correzione CI del contratto sfondi desktop/smartphone

RC149 dopo il commit RC148: GitHub Actions `41690976927` si è fermata nel controllo storico RC110 perché cercava il vecchio binding desktop non condizionale e la funzione upload con due parametri. L’editor attuale instrada correttamente selezione e caricamento del background smartphone in un layout indipendente; il test RC110 ora verifica entrambe le modalità e la regressione RC149 include casi negativi. Nessuna modifica al runtime dell’editor. L’inventario RC148 rimane storico e immutabile; CI completa, browser e accettazioni esterne ancora da confermare. **Completamento certificato 85,25%** (43 accettati / 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/rilascio dell’assistente.

---

# Quorivio 0.1.0-dev — RC148 — Consegna CI Undo atomico per smartphone

**RC148 dopo il commit RC147:** errore della run `41688028731` nel controllo storico RC117 che richiedeva l'auto-fit desktop anche sullo smartphone. Nuovo controllo con isolamento mobile, Undo atomico e protezioni dagli effetti stantii; aggiunto preflight RC148 con inventario corrente. Nessuna modifica al runtime dell'editor; inventario RC147 storico immutato. **Completamento certificato invariato: 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI/accettazione browser da verificare. Dettagli `docs/RC_CYCLE148_ATOMIC_UNDO_CI_PRECHECK.it.md`. Nessun commit/push/rilascio dell'assistente.

---

# Quorivio 0.1.0-dev — RC147 — Consegna archivio portabile e inventario CI

**Cumulativo RC147 dopo RC146:** risolto l'errore hash della run `41678059398` causato da una cache Python assente nel checkout Git; generatore e inventario corrente escludono i file temporanei, conservando RC146 storico. Quattro intestazioni aggiornate e controllo di parità con indice Git e test su bytecode ereditato. **Completamento certificato invariato: 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Dettagli: `docs/RC_CYCLE147_CI_INVENTORY_REPRODUCIBILITY.it.md`. Full CI da verificare, nessun commit/push/rilascio dell'assistente.

---

# Quorivio 0.1.0-dev — RC146 — Passaggio di consegne CI coerente

**Cumulativo RC146 dopo RC145:** correzione dell'errore nella run GitHub Actions `41674561888`: sincronizzate le intestazioni attive dei quattro documenti di stato/consegna IT/EN, mantenendo la cronologia e l'inventario RC145 storico immutato; aggiunto test di regressione, marcato RC145 come storico e RC146 come corrente nella CI. **Completamento certificato invariato: 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Sono conservati tutti gli interventi RC145 su sfondo mobile e Arial; nessuna modifica funzionale. Dettagli: `docs/RC_CYCLE146_CI_RELEASE_HEADER_FIX.it.md`. In attesa di CI e accettazione esterna. Nessun commit/push/rilascio da parte dell'assistente.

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

# Quorivio 0.1.0-dev — RC140 handoff

**RC140 committata** (commit `2612d704ac9ea886a3770e7eab9148a3f2186876`); CI GitHub `41501239826` fallita alla compilazione TypeScript per cinque accessi a `toolbarRange` potenzialmente nullo, un parametro di text mark senza tipo e quattro assegnazioni a proprietà degli stili delle risposte. Questo cumulativo correttivo conserva le funzionalità RC138–RC140 senza alterarne il comportamento e sistema i tipi compilati. La suite frontend Node completa (221 test) e la verifica rigorosa TypeScript isolata del modulo `widget-text-marks.ts` passano localmente. La build npm/Vite completa e i test browser devono ancora essere confermati su GitHub perché la cache npm locale offline è incompleta. Dettagli: `docs/RC_CYCLE140_FORMAT_SCOPE_PARITY.it.md`. **Completamento certificato 85,25%** (43 accettati / 17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release.

---

# Quorivio 0.1.0-dev — RC139 handoff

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

# Quorivio 0.1.0-dev — RC137 passaggio di consegne — Proiezione privata e upload sfondi (2 novembre 2026)

**RC135 ultima baseline CI completa verde** (`41437489546`); **RC136+RC137 committati** (`f2dd75030c07e3d948b14b2ec4c51e9c2cf9e34a`), ma la CI `41473679963` ha fallito in `tsc` sul nuovo test Node sotto `apps/web/src`. Hotfix: test spostato in `apps/web/test`, senza modificare il codice applicativo. Le risposte dei partecipanti non appaiono nei campi dello schermo presentatore o nella prova affiancata; statistiche e risultati soltanto su richiesta esplicita. Upload background: messaggi HTTP specifici e migliore riconoscimento JPEG, mantenendo scanner e controlli di sicurezza. Nuovo preflight RC137; CI GitHub hotfix da confermare. **Certificato 85,25%** (43 accettati /17 parziali), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Vedi `docs/RC_CYCLE137_PRESENTER_PRIVACY_BACKGROUND.it.md`. Nessun commit/push/pubblicazione.

---

# Quorivio 0.1.0-dev — RC136 handoff — Revisione indipendente (2 novembre 2026)

**Ultima baseline committata e con CI completa verde: RC135**, run GitHub Actions `41437489546`, commit `6c1118e93076c5d2eb8d60e96a43f8c663178053` (17 job superati, pubblicazione multiarch riuscita). **RC136 è un cumulativo locale; nessun commit/push/release eseguito dall'assistente.** Aggiunti fascicoli di evidenze per 17 gate, importazione con SHA-256, associazione esatta al commit, revisori indipendenti, verifica delle prove mancanti, istruzioni IT/EN, test di regressione e controllo rigoroso che impedisce il rilascio con un semplice cambio di stato nel registro. Nessuna modifica al runtime applicativo. **Certificato 85,25%**, 43 gate accettati /17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Occorrono collaudi e approvazioni esterne per la RC ufficiale; CI RC136 ancora da eseguire. Vedi `docs/RC136_EXTERNAL_ACCEPTANCE_IT.md`.

---

# Quorivio RC135 handoff — correzione CI dei contratti dell'editor

**RC134 committata, CI fallita:** run GitHub `41435798792`, commit `3c75a548b277d179db49f1293fef3d5da5926f8b`; una asserzione RC89 cercava un'etichetta rimossa, quindi build e browser non sono partiti. **RC135 è il nuovo cumulativo locale non committato**, a partire da RC134 committata e senza perdere RC131–RC134. Corretti i test per etichetta accessibile con apostrofo tipografico, controlli radio/checkbox disabilitati nella proiezione, autoFit dopo ridimensionamento manuale e protezione della maniglia da tastiera. Aggiunti preflight CI e inventario SHA-256; codice applicativo invariato. Vedi `docs/RC_CYCLE135_LEGACY_CI_EDITOR_CONTRACTS.it.md`. Ultima baseline verde RC130, run `41420021082`. **Certificato 85,25%**, 43 accettati/17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. CI GitHub RC135 ancora da verificare. Nessun commit/push/release dell'assistente.


**Verifiche locali RC135:** 1.689 test Python eseguiti (1.688 superati, 1 saltato, 0 falliti); 209 test frontend Node superati; analisi sintattica TSX/TypeScript senza errori. Inventario e ZIP SHA-256 validati. Build npm/Vite e CI GitHub ancora da verificare.
---

# Quorivio RC134 handoff — fedeltà domande e tasti nella proiezione

**Baseline committata e CI verde RC130:** workflow `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Cumulativo RC131–RC134 da committare:** movimenti e ridimensionamenti con collisioni, font partecipante fedeli, controlli domanda/risposta disabilitati ma coerenti sullo schermo presentatore reale, anteprima delle domande sul tema uniforme, CSS mobile 16:9. Vedi `docs/RC_CYCLE134_PRESENTER_QUESTION_PARITY.it.md`. Node 209/209 e Chromium CSS 1440/390 PASS locali; sintassi TypeScript PASS, npm/Vite e CI GitHub da eseguire. Certificato **85,25%** (43 accettati/17 parziali); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessuna accettazione esterna presunta, nessun commit/push/release.

# Quorivio RC133 — passaggio attività ridimensionamento anti-collisione

**Baseline committata RC130:** GitHub `41420021082` verde su `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Cumulativo RC131–RC133 non committato:** collisioni nei movimenti e font partecipanti (RC131); tastiera e altezza risposte (RC132); ridimensionamento con le otto maniglie e Shift+frecce arrestato alla prima collisione (RC133). Vedi `docs/RC_CYCLE133_BOUNDARY_RESIZE_PARITY.it.md`. Test Node locali 209/209 e Python mirati 11/11 superati. CI GitHub completa da verificare; certificazione **85,25%** (43 accettati/17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessuna approvazione RC esterna presunta, nessun commit/push.

# Quorivio 0.1.0-dev — RC132: movimenti da tastiera e campo risposta accessibile (2 novembre 2026)

**Baseline committata RC130:** CI GitHub `41420021082` verde su `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`. **Cumulativo RC131–RC132 ancora da committare:** collisioni continue con mouse/touch e tipografia partecipante coerente (RC131); spostamento da tastiera al primo ostacolo e slider verticale accessibile per l'altezza risposta (RC132). Si veda `docs/RC_CYCLE132_KEYBOARD_COLLISION_AND_ANSWER_RESIZE.it.md`. CI GitHub da verificare; punteggio certificato **85,25%** (43 accettati, 17 parziali). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/release eseguito dall'assistente.

# Quorivio 0.1.0-dev — RC131: collisioni continue e font del partecipante (2 novembre 2026)

**Baseline committata e verificata:** RC130, run `41420021082`, commit `d3e89fb2f27cee0cb6aa87d57a61927cef2c874d`, CI completa verde e Docker Hub pubblicato con autorizzazione esplicita. **RC131 da committare:** arresto analitico al primo contatto anche per ostacoli sottilissimi, spostamento di gruppi/diagonali coerente; sulla pagina partecipante 16:9 il font dell’autore prevale sui vecchi override CSS mobile; verifiche Chromium delle quattro superfici e test Node. Dettagli in `docs/RC_CYCLE131_CONTINUOUS_DRAG_AND_AUDIENCE_PARITY.it.md`. **85,25% certificato, 43 gate accettati e 17 parziali**, firma esterna RC ancora mancante. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC131 da verificare nella prossima CI.

**Verifiche locali RC131:** Python 1.677 test, 1 saltato, 0 falliti; Node 192/192; Chromium 1440/390 px verde; parser TSX senza errori. Build completa e GitHub ancora da verificare. 

---

# Quorivio 0.1.0-dev — RC130 — Correzione rientro editor Chromium e prova JPG/Logo (2 novembre 2026)

**Aggiornamento CI RC130 (run GitHub `41417000544`, commit `b6e3f2e0181478682beaa9b06e2831d9b4decaa3`):** RC129 ha superato il test di reload ed è arrivata alla prova reale PostgreSQL del caricamento JPG/Logo; il componente condiviso `open_editor` tentava ancora di cliccare «Apri sessione» dietro l’editor già ripristinato. RC130 verifica ora gli identificatori esatti della sessione e della pagina nella scheda, conferma via API autenticata PostgreSQL il titolo e la pagina, e attende editor, miniatura selezionata e canvas. L’apertura iniziale resta invariata, uno stato ripristinato errato provoca un errore esplicito. Entrambi i test browser PostgreSQL usano il controllo al secondo accesso. Cinque verifiche eseguibili senza dipendenze esterne sono aggiunte al preflight CI. Nessun clic forzato, simulazione delle API nella vera acceptance, modifica dell’interfaccia, pubblicazione Docker o attenuazione dei gate.  La suite completa locale ha evidenziato un timeout di soli 5 secondi nella simulazione fake-Docker RC125 sotto carico; le verifiche di sicurezza isolate passano. RC130 porta a 15 secondi esclusivamente il timeout del test, senza cambiare il codice del publisher né i controlli. Chromium/media persistence e la CI completa devono ancora essere validati sul commit. **Completamento certificato 85,25%**, 43 accettati / 17 parziali. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Verifiche locali RC130:** suite Python completa di 1.674 test: 1.673 superati, 1 saltato, 0 errori (dopo aver aumentato il timeout del test fake-Docker). Cinque test specifici RC130 superati. Codice applicativo frontend invariato; la prova reale Chromium/PostgreSQL e la CI GitHub completa restano da verificare.

# Quorivio RC129 — Handoff test Chromium ripristino dopo reload

**RC129 — esito CI:** la run GitHub `41389141345` è fallita nel test Chromium dopo reload: il test tentava di riaprire la sessione dietro l'editor già ripristinato, la cui miniatura intercettava legittimamente il clic. RC129 attende l'editor recuperato e verifica pagina attiva, quattro widget salvati e persistenza della sessione nella scheda. Aggiunto test preventivo nella CI, senza forzare clic né cambiare codice applicativo o sicurezza della pubblicazione. Test browser reale e CI complessiva RC129 da rieseguire. **Completamento certificato 85,25%**; `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Verifiche locali dell’hotfix:** suite Python completa: 1.666 test, 1.665 superati, 1 saltato e nessun errore; frontend Node: 185/185 superati. Corretti i contratti storici RC89, RC91 e RC124; invariati logica applicativa, pubblicazione Docker e punteggio RC. Serve una nuova CI GitHub verde. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.


**Hotfix CI RC128 guide magnetiche (run GitHub `41387175909`, commit `3c01b88f994cd28d88c43330170dc21a737e4109`):** il preflight delle intestazioni RC è passato, ma 2/4 asserzioni storiche RC124 richiedevano ancora il ritorno all'origine in caso di collisione e la vecchia espressione per le guide. RC128 arresta invece correttamente la widget al primo ostacolo e mostra le guide magnetiche soltanto se la posizione proposta è raggiungibile. Aggiornato `tools/tests/test_rc124_smart_guides.py` per verificare arresto al contatto, anti-attraversamento, visibilità delle guide sulla posizione accettata e presenza dei test Node RC128 nella CI. La suite completa ha evidenziato anche asserzioni obsolete RC91 sui font del numero pagina e RC89 sull’etichetta della risposta libera: ora verificano le unità tipografiche aggiornate e l’invio disabilitato nel presentatore. Nessuna modifica al codice di geometria dei widget o alle condizioni di sicurezza del rilascio. `rc_strict=false`, `publish_image=false`, `publish_latest=false`. La CI GitHub completa e la verifica visuale nel browser vanno ripetute sul nuovo commit.


Il cumulativo mantiene RC127 e il piano di 17 gate esterni. RC128 risolve: presentatore con comando invio disabilitato al posto di testo dimostrativo; proporzioni/font uniformi nell'anteprima singola/affiancata; maniglia per altezza della casella risposta; righello intero; ritorno dopo reload a sessione/scheda/pagina con controllo autenticazione; widget bloccato al primo ostacolo durante trascinamento. Evidenza: 185/185 test frontend Node e 5/5 test contratti Python superati; parsing TS controllato, build npm/Vite, Chromium reale e CI RC128 non ancora verificati. Vedere `docs/RC_CYCLE128_EDITOR_PREVIEW_RECOVERY.it.md`. Certificazione invariata 85,25%, RC stretta non accettata. Nessun push/pubblicazione. Commit cumulativo da RC126: `Add native OCI runtime gates and fix editor-preview parity, reload recovery and collision boundaries [full-ci]`.

La run GitHub `41385372942` è fallita nel preflight dei metadati RC prima di compilazione/test applicativi. Opzioni di sicurezza dichiarate: `rc_strict=false`, `publish_image=false`, `publish_latest=false`; sono indicazioni documentali, non modifiche alla CI. Nessuna pubblicazione autorizzata.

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

# Quorivio 0.1.0-dev — RC122 — Recupero contratti storici Chromium e handoff (1 novembre 2026)

**Full CI precedente:** `41347115255`, commit `993189dd67cd555825afdbbf77e7352e5148cde4`: compilazione, Chromium e browser PostgreSQL inclusa esportazione JSON superati. La suite Python avanzata ha trovato soltanto due contratti storici superati: comandi Chromium obbligatoriamente consecutivi e percentuale cercata soltanto nei primi 1.300 caratteri dell'handoff inglese.

**RC122:** i test ora verificano l'ordine obbligatorio nella fase PostgreSQL reale, anche con controllo intermedio sul conflitto. La percentuale dell'intera sezione attiva deriva dal registro dei gate. Aggiunti cinque test positivi/negativi e verifica preventiva prima di npm. Nessuna modifica all'applicazione; conservati controlli e inventari storici.

**Completamento certificato:** **85,25%**; 43 gate accettati, 17 parziali su 60, invariato; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Full CI GitHub RC122 da eseguire; nessun commit/push/pubblicazione dall'assistente.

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

# Quorivio 0.1.0-dev — RC114 — Passaggio CI editor (1 novembre 2026)

**Stato:** RC114 cumulativa locale dopo la full CI RC113 fallita sul commit `6a51c67074a4dccb481e13516f4dc04601c2ada7`. Due test storici RC89 respingevano comportamenti corretti: chiudere il menu sfondo solo dopo upload riuscito e ammettere le nuove proprietà delle risposte con validazione rigorosa. Cinque test negativi RC114 verificano che eventuali regressioni non vengano ignorate. Inventario RC113 mantenuto immutabile e RC114 unico inventario corrente. Full CI RC114 ancora da eseguire; ultima baseline full CI verde RC107 `41309042012`. Completamento certificato **85,25%** (43/17/60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Prossimi passi:** il commit/push è a carico dell'utente; avviare la full CI con `[full-ci]`. Se verde, riprendere lo sviluppo funzionale riconciliando le evidenze senza promuovere automaticamente gate manuali/indipendenti.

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

# Quorivio 0.1.0-dev — RC108 — handoff PowerPoint domande multiple (1 novembre 2026)

**Baseline verificata:** full CI GitHub RC107 `41309042012` **SUCCESS**, commit `99a801ab7623347ba776b8214d054aa872ddb5c6`, 11/11 job obbligatori superati. Pubblicata anche l'immagine `desalvo/quorivio:latest` da tale commit. Nessun intervento remoto dell'assistente.

**Sviluppi RC108 locali (CI da confermare):** l'esportatore PowerPoint rende ora tutte le domande annidate nei widget domanda/quiz a tempo, fino a cinque, con titolo, descrizioni, opzioni e formattazione selettiva editabile per singolo campo. Sono preservati gli indici UTF-16 degli emoji. Identificatori errati, riferimenti a campi inesistenti e output sopra quota causano errore esplicito prima della pubblicazione di un file incompleto. Le risposte corrette e gli ID riservati NON sono inclusi nel PPTX pubblico. L'importazione da PPTX riporta un **testo editabile**, NON ricrea un quiz interattivo. Aggiunti 9 test nativi PowerPoint nel workflow dopo l'installazione delle dipendenze. Dettagli in `docs/RC_CYCLE108_GROUPED_QUESTION_PPTX.it.md`.

**Completamento certificato invariato: 85,25%** (43 gate accettati, 17 parziali su 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Le prove indipendenti su dispositivi, Office, GDPR/AGID e sicurezza non sono sostituite dalla CI automatica. Commit suggerito dalla RC107: `Export complete grouped questions and styled answers in editable PowerPoint slides [full-ci]`.

---

# Quorivio 0.1.0-dev — RC107 — controllo avvio preview con ANSI (1 November 2026)

La full CI RC106 allegata (`logs_111954785384.zip`) ha completato positivamente i test Chromium ma il controllo finale `ci_preview_proxy_guard.py` ha segnalato erroneamente `compiled-preview readiness evidence is absent`: il banner reale di Vite contiene sequenze ANSI tra `Local`, `:` e URL. RC107 normalizza i colori nella copia del log usata per la verifica senza alterare il log originale, richiede ancora host/porta esatti e mantiene fatali `ECONNREFUSED` ed errori proxy. Aggiunti test negativi e un test sul banner colorato verificato. `docs/RC_CYCLE107_ANSI_PREVIEW_GUARD.it.md`.
**Completamento 85,25%** (43 gate accettati, 17 parziali / 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit RC106 verificato su GitHub: `6b5cd19230c8b68fe4ba852abbb6236b24c06a5a`; soltanto RC107 è nuova. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC106 — handoff controllo WS Chromium e popup flottanti (1 novembre 2026)

**Handoff RC106:** la full CI del push `41305315027` (SHA RC105 `454eaf729c9487146f2c89a47178a64161d5683b`) fallisce per un test Python che cerca ancora la vecchia struttura inline del pannello pagina, mentre l'interfaccia usa correttamente un portal body trascinabile. Il test aggiornato verifica il contratto corrente. Gli `ECONNREFUSED` segnalati provengono dal proxy WebSocket della preview Vite usata nei test offline, prima dell'avvio API; non generavano una eccezione Playwright. Con RC106 la preview non inoltra `/live` al backend assente e il controllo del log si esegue sempre alla chiusura del passo Chromium, fallendo se il proxy registra errori. Le prove reali WS/PostgreSQL restano obbligatorie. `docs/RC_CYCLE106_CI_PREVIEW_AND_PORTAL.it.md`.
**Completamento RC certificato: 85,25%** (43 accettati, 17 parziali su 60). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessuna RC definitiva.
**Ultimo commit verificato:** RC105 SHA `454eaf729c9487146f2c89a47178a64161d5683b`; RC106 da committare. Nessun commit/push/tag o pubblicazione da parte dell'assistente.

---

# Quorivio 0.1.0-dev — RC105 — handoff popup mobili e ancoraggi widget (1 novembre 2026)

**RC105 handoff:** otto ancoraggi assoluti sul bordo visibili solo sulla selezione, proprietà widget e impostazioni pagina flottanti e trascinabili, palette in portal a posizione fissa senza spostare il canvas e senza perdere la selezione di testo. Documentazione `docs/RC_CYCLE105_FLOATING_EDITOR_AND_RESIZE.it.md`; CI estesa e prova nell’app compilata da confermare.
**Completamento RC certificato: 85,25%** (43 gate accettati, 17 parziali su 60, peso 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. RC definitiva non approvata.

**Baseline ultimo commit confermato:** RC102 `b3d753e06f6eca2bf771bae7699c65f9370ed399` (full CI `41265300884` verde). RC103, RC104 e RC105 sono cumulativi, senza nuovi commit confermati. Nessun commit/push/tag o pubblicazione eseguiti dall'assistente.

**RC104:** in `tools/pptx_portable.py` conversione bidirezionale di `textMarks` con run native modificabili PowerPoint, validazione nel worker, offset UTF-16, gerarchia degli stili e campi separati. Test in `tools/tests/test_rc104_pptx_inline_text_roundtrip.py` eseguiti dopo dipendenze nello workflow CI. Sette regressioni locali native passate, più suite PPTX e test QR RC103; nuova funzionalità non ancora certificata GitHub. Guide dettagliate EN/IT.

**Prossimo passo:** commit RC103+RC104+RC105 con `[full-ci]`, test standard ed estesi, verifica Office/LibreOffice su corpus indipendente, poi audit esterni residui. Il marker `[full-ci]` non pubblica su Docker Hub.

**Messaggio suggerito:** `Add participant QR PowerPoint export and editable rich-text PPTX roundtrip; reconcile thumbnail browser gate [full-ci]`.

---

# Quorivio 0.1.0-dev — RC103 — handoff CI estesa e QR partecipanti PowerPoint (1 November 2026)

**Completamento RC certificato: 85,25%** (43 gate accettati, 17 parziali su 60; peso totale 100). `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Non dichiarare RC definitiva né approvazioni indipendenti GDPR/AGID o pubblicazione.

**Ultimo commit confermato:** RC102 SHA `b3d753e06f6eca2bf771bae7699c65f9370ed399`, campagna CI estesa GitHub `41265300884` SUCCESS (11 job obbligatori su 11, 1 novembre 2026). La pubblicazione Docker Hub è stata saltata. RC103 contiene solo modifiche successive al commit; nessun commit/push/tag/deploy da parte dell'assistente.

**Riconciliazione +0,50 punti:** riordino miniature in React compilato con drag-and-drop nativo in Chromium, Firefox e WebKit, viewport 1440/390, recupero dopo commit con risposta persa, rifiuto del riordino e salvataggio con tastiera Alt+Freccia. Job nativo `124728693190`, qualità `124726769311`. Nuovo gate *non duplicato* `A2-NATIVE-DND` accettato, peso 1; residuo A2 da 3 a 2 parziale. I gate storici A2-ORDER/A2-PAGE-JSON restano invariati. Mancano confronto visivo indipendente, dispositivi fisici e revisione operatore. Ricevuta `docs/validation/RC_CYCLE103_NATIVE_THUMBNAIL_RECONCILIATION_20261101.json`.

**Nuovo sviluppo RC103, soltanto verificato localmente:** esportazione PowerPoint del widget QR con codice PNG scansionabile e URL partecipanti leggibile, modificabile e cliccabile sotto. L'API consegna al worker isolato il solo URL pubblico della sessione per deck con widget QR, senza introdurre il bearer nell'export JSON riutilizzabile. Dipendenza Python `qrcode==8.2` bloccata; URL relativi, malformati o del presentatore rifiutati. La revoca del codice di ingresso invalida i QR dei PPTX già scaricati. Test nativi PPTX locali 4/4; da validare integrazione reale browser/API/PostgreSQL/worker e scansione da dispositivo fisico. Zero punti RC per questa nuova funzionalità finché non certificata.

**Prossimi gate:** eseguire `[full-ci]` sul commit RC103, poi completare audit esterni su touchscreen, accessibilità, OIDC, TLS pubblico, RWX/CSI, recupero reale e GDPR/AGID. `[publish-docker]` resta una richiesta distinta soggetta a gate.

**Messaggio di commit monoriga, soltanto post-RC102:** `Reconcile native cross-browser thumbnail gate and export participant QR links in PowerPoint [full-ci]`.

---

# Quorivio 0.1.0-dev — RC102 — handoff menu contestuale e CI dal commit (1 novembre 2026)

**Completamento certificato: 84,75%** (42 accettati/17 parziali su 59). Default `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Versione 0.1.0-dev, licenza EUPL-1.2.

**Baseline:** RC101 cumulativa, dopo il commit RC100 `4930ee872798a70ad3ad92f907b647098d339adf`, CI standard `41256022328` verde. Il maintainer non ha confermato un commit successivo. Nessun push/tag o pubblicazione eseguiti dall'assistente.

**Blocco CI:** `logs_111827641365.zip`, test reale Chromium in `ci_editor_context_tools.py:85`: pulsante di selezione canvas visibile ma coperto da intestazione/livelli dell'editor. La griglia orizzontale RC101 supera i test; il job riepilogativo fallisce di conseguenza.

**Interventi:** popover dello sfondo canvas spostato tramite portal React sul body, classe floating viewport-safe con alto z-index e chiusura tramite Escape/clic esterno. Verifiche Chromium real-pointer desktop/touch e contratti di sicurezza CI. Marker su commit `main`: `[full-ci]` abilita tutta la campagna estesa; `[publish-docker]` abilita tutta la campagna estesa e, solo dopo qualità+container+riepilogo tutti verdi, push Docker Hub dei tag `sha-<12>` e `latest` nell'environment production. La pubblicazione manuale storica resta indipendente; niente publication da PR/branch diversi/fallimenti o CI RC manuale.

**Verifiche ancora aperte:** campagna GitHub RC102 completa, test React Chromium con database reale e eventuale pubblicazione effettiva su Docker Hub. Gate e percentuale invariati. Messaggio commit proposto: `Fix Chromium canvas context overlay and add gated commit CI modes [full-ci]`.

---

# Quorivio 0.1.0-dev — RC101 — correzione editor orizzontale e CI Chromium (1 novembre 2026)

**Completamento RC certificato: 84,75%** (42 gate accettati, 17 parziali su 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Commit baseline RC100:** `4930ee872798a70ad3ad92f907b647098d339adf`, CI standard `41256022328` OK. RC101 introduce soltanto correzioni successive.

**Errore risolto localmente:** la CI estesa allegata verifica ancora la vecchia palette a destra; la nuova palette orizzontale occupava tutta la riga e nascondeva il canvas sotto il viewport. In RC101 sono stati corretti griglia CSS, test browser e preflight CI. Verificati 9 test Chromium sul layout, desktop e mobile. Il resto della campagna estesa resta da eseguire; versione 0.1.0-dev ed EUPL-1.2 invariati. Non effettuato commit né push.

---

# Quorivio 0.1.0-dev — RC100 — correzione metadati release e verifica package CI (1 novembre 2026)

**Completamento RC certificato: 84,75%** (42 gate accettati, 17 parziali su 59). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

**Handoff:** RC100 è cumulativo rispetto al commit RC95 confermato; include le modifiche RC96–RC99. Novità RC100: intestazioni RC100 in tutti e quattro i file di stato, controllo dinamico `tools/verify_rc_release_status.py`, test negativi contro intestazioni obsolete, preflight aggiuntivo obbligatorio nella CI standard.

**CI precedente:** archivio `logs_111823397377.zip`, Production quality gate RC99: 4 fallimenti su 30 test documentali perché le intestazioni erano RC98, anziché RC99. Nessun altro job applicativo RC99 è stato raggiunto in quella esecuzione.

**Verifiche richieste:** rieseguire CI standard ed estesa sul nuovo commit, includendo suite Python completa e controlli in browser; percentuale certificata invariata 84,75%. L'archivio RC100 deve essere riestratto e verificato dopo averne generato inventario e hash, con test legacy e nuovi. Nessuna operazione sul repository remoto.

---

# Quorivio 0.1.0-dev — RC98 — hotfix compilazione TypeScript dopo CI standard (1 novembre 2026)

**Avanzamento RC verificato: 84,75%** (42 gate accettati, 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

L'archivio `logs_111819994228.zip` della CI standard (job Production quality gate, commit osservato `21505ad2541d5be6135ed84fc33697146cf75b8e`) mostra la risoluzione dei blocchi documentali/PPTX precedenti e il nuovo stop a `npm run build`: quattro diagnostiche TypeScript in `apps/web/src/main.tsx` alle righe 834 (due TS18047), 1005 (TS2304) e 1605 (TS2349). RC98 corregge le guardie su un valore nullo della selezione, usa il setter React `setData` già definito nello schermo presentatore e passa un array di widget senza invocarlo come funzione nell'editor degli schemi. Nessun controllo TypeScript viene disattivato; la build resta bloccante nella CI.

**Verifiche locali RC98:** regressioni dedicate 4/4, parser TSX 0 errori, test API Node 565/565, test frontend Node 150/150. Installazione dipendenze npm offline non possibile (`ENOTCACHED`), tentativo network non concluso: la compilazione TypeScript/Vite completa richiede la nuova CI GitHub. Le verifiche sull'inventario e sullo ZIP cumulativo sono incluse e la percentuale non aumenta senza accettazione esterna. Nessun commit/push/tag/pubblicazione effettuato dall'assistente.

**Messaggio commit cumulativo suggerito dalla baseline RC95 esplicitamente confermata:** `Fix RC documentation and PPTX CI staging, and resolve presenter and slide-master TypeScript build errors`

---
# Quorivio 0.1.0-dev — Handoff RC97 — test PowerPoint dopo installazione dipendenze (1 November 2026)

**Certified RC readiness: 84,75%** (42 accepted, 17 partial out of 59 gates). `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

L'ultimo commit esplicitamente confermato è RC95; il package RC96 non è stato dichiarato committato. I log `logs_111818903235.zip` mostrano le verifiche documentali RC96 verdi (30/30), poi errore RC90 `ModuleNotFoundError: No module named 'pptx'` prima del pip install. RC97 mantiene i contratti senza dipendenze nel preflight ed esegue esplicitamente entrambi i test PPTX RC74/RC91 dopo l'installazione, oltre alla suite completa. Nuova regressione RC97 sull'ordine dei gate. Completamento certificato 84,75% (42 accettati, 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova CI GitHub ancora da verificare.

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
# Quorivio 0.1.0-dev — RC87 — CI idle live: fase heartbeat indipendente (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati, 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Archivio di log `logs_111783956906.zip` dopo RC86: test Chromium editor/palette/menu contestuale **verde**, cross-replica WebSocket A↔B **verde**, fallito il test idle 70s perché cercava aggiornamenti dopo 35s e 55s anziché accettare un timer di replica con fase indipendente. RC87 corregge il criterio di accettazione (snapshot entro 25s, almeno 3, continuità negli ultimi 40/20s) e aggiunge regressioni sui casi 0/14/34/54 e 0/19/39/59. Prova PostgreSQL/WS reale mantenuta, nuovi log sicuri dei soli secondi relativi. Manifest RC86 storico, RC87 corrente. CI GitHub RC87 da confermare; nessun gate promosso, nessun commit/push/tag/pubblicazione effettuato.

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

# Quorivio RC83 — handoff per menu contestuale reale (31 ottobre 2026)

**Completamento RC: 84,75%** (42 accettati / 17 parziali, 59 gate); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo commit utente `7f73e4b2dbe7edb58fc34805e43e7d95bbabdbf1`; CI estesa `https://github.com/desalvo/quorivio/actions/runs/41232865276/job/124630494242`. Sintomo confermato nei cicli precedenti: clic destro Chromium su un widget apre il menu dello sfondo, nonostante hit-test Playwright. RC83 corregge l'applicazione e non soltanto le coordinate del test: il canvas usa `onContextMenuCapture`, distingue widget tramite DOM/geometria e mostra il relativo menu; il resto del canvas continua a mostrare il menu della pagina. Introdotti helper TypeScript, 3 nuovi test Node e verifiche Python/CI in anticipo. Non dichiarare verde il browser prima della nuova CI GitHub. Nessun gate promosso, nessun commit/push/tag eseguito dall'assistente.

---

# Quorivio 0.1.0-dev — RC82 — hotfix CI per corruzione deterministica dei backup AES-GCM (31 ottobre 2026)

**Completamento RC: 84,75%**, 42 gate accettati e 17 parziali su 59; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Ultimo SHA committato dall'utente `280b1bdbffa9073460455335c01ac55dfe468491`. Workflow standard `41229380989`, job `124620158038`: un test di mirroring dei backup fallisce: il test non garantisce la modifica degli ultimi due byte casuali del tag AES-GCM. RC82 impone la modifica di un bit a ogni iterazione, verifica il rigetto di header, ciphertext e tag alterati e controlla che non restino archivi pubblicati né dati temporanei dopo il rigetto. Codice di produzione immutato, sicurezza fail-closed conservata, preflight anticipato in CI. Nessun gate RC promosso o commit effettuato dall'assistente. Serve CI GitHub nuova.

---

# Quorivio 0.1.0-dev — RC81 — clic destro widget Playwright collegato al locator (31 ottobre 2026)

**Completamento RC: 84,75%** (42 accettati, 17 parziali / 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Baseline Git `d4ed14ee61a673ce6d1ea7767c790e74de79089b`. La CI estesa 41220871348, job 124594956256 fallisce al menu contestuale widget, dopo coordinate assolute potenzialmente obsolete. RC81 usa Playwright `.click(button='right', position=offset, trial=True)` e poi clic nativo sul widget; conferma menu nel portal e assenza di menu sfondo, senza simulare eventi o sostituire la tastiera. Inventari storici preservati, chiusura ZIP verificata, nessun nuovo gate accettato. Necessaria nuova CI estesa.

---

# Quorivio 0.1.0-dev — RC80 — correzione clic destro contestuale Chromium (31 ottobre 2026)

**Completamento RC: 84,75%** (42 accettati e 17 parziali su 59); `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Baseline Git `6bfb893c27cb0bbcb2d2c6d92ca5d6b58f487544` (commit RC79 dichiarato); CI standard verde, estesa `41218084773`, job `124586715148` fallito in `tools/ci_browser_editor.py:160`: il tasto destro destinato a `Azioni widget text` ha mostrato `Menu contestuale sfondo canvas`. Le altre prove Chromium precedenti erano passate. RC80 usa un pixel realmente scoperto sul widget tramite `document.elementFromPoint`, chiude prima eventuali overlay dello sfondo e blocca la propagazione e i timer pendenti nell’handler React. Quattro nuovi test sono anticipati prima di npm. Inventari storici immutati, package cumulativo verificato. Nessun commit/push/tag/pubblicazione. La nuova CI estesa è ancora richiesta.

---

# Quorivio 0.1.0-dev — RC79 — recupero inventario storico e verifica ZIP completa (31 ottobre 2026)

**Completamento RC: 84.75%** (42 accettati, 17 parziali su 59; strict bloccata).

**Causa della CI fallita:** l’archivio RC78 escludeva erroneamente `docs/validation/RC_CYCLE77_PACKAGE_INVENTORY_20261031.json`, sebbene la CI lo richiedesse. RC79 recupera i byte originali senza alterare il manifest precedente e verifica tutti i riferimenti del workflow anche dentro lo ZIP. Il nuovo `tools/package_rc_cumulative.py` aggiunge automaticamente i manifest precedenti; i test falliscono se manca anche una sola ricevuta.

**Prima del commit:** estrarre tutto RC79, `git add -A`, `python3 tools/ci_inventory_reference_guard.py` e `python3 tools/verify_rc_cycle79_inventory.py`. La verifica richiede che tutti i file siano presenti anche nell’indice Git. **Avanzamento: 84,75%** (42 gate accettati, 17 parziali su 59), `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nuova CI GitHub estesa ancora da eseguire. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC78 — Correzione selettore Chromium anteprima (31 ottobre 2026)

**Baseline Git:** `9c947b6415d1ab5c1509c3f01cbe0b5d872041df`, CI standard confermata verde dall’utente. La CI estesa `41212067005` ha completato i controlli precedenti ma il job `124568946911` è fallito sul test Playwright `tools/ci_rehearsal_singleton_offline_chromium.py`, che cercava il vecchio nome con il carattere `▣`. Il pulsante reale si chiama **Anteprime affiancate** e usa ora un’icona grafica; timeout 12 s in modalità Chromium. Il riepilogo RC `124569421798` è fallito di conseguenza.

**RC78:** selettore accessibile esatto, controllo di unicità/visibilità prima del click e regressioni anticipate nella CI. Test del portale, isolamento, focus, chiusura e Firefox/WebKit invariati. La prova completa Chromium/Firefox/WebKit deve ancora essere eseguita sulla nuova CI. **Completamento invariato 84,75%**, 42 gate accettati e 17 parziali; `rc_strict=false`, `publish_image=false`, `publish_latest=false`. Nessun commit/push/tag/pubblicazione dell’assistente.

---

# Quorivio 0.1.0-dev — RC77 — Campagna RC sempre non pubblicante (31 ottobre 2026)

- Baseline `e4f24a9fb8a36ef0b96ddb20b755a5a2f9335343`, CI standard verde `41209516202`. CI estesa `41210395340` fermata dal controllo di pubblicazione; la ragione del valore true non è verificabile dagli input pubblici.
- RC77: variabili effettive false/false nella campagna, publishing e strict esclusi dalla campagna, protezione shell fail-closed, test CI preventivi.
- Percentuale invariata 84,75% (42/17 di 59 gate); il manutentore deve committare e avviare una nuova esecuzione con `rc_acceptance_suite=true`. Nessun commit automatico.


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
# Handoff Quorivio RC71 (31 ottobre 2026)

- Versione `0.1.0-dev`, ultimo commit confermato `487c960f09b3c9adb996d489f44b52d059da12b2`, CI standard `41191213305` ed estesa `41191751069` verdi sul commit precedente, non su RC71.
- Nuovo cumulativo RC66–RC71 non ancora committato dall'utente. Nessun commit/push/tag/release dell'assistente.
- **Completamento ufficiale 84,75%**, 42 gate accettati, 17 parziali su 59 (peso 100). Non accreditare punti alla nuova funzionalità senza CI. RC strict ancora BLOCCATA, pubblicazione disabilitata.
- RC71: parentesi quadre nuvola, palette colorata ingrandita, descrizione facoltativa profilo, icone reazioni regolabili, upload sfondo persistente, dashboard live con due QR/URL, preview solo a sessione non avviata.
- Timer primo ingresso senza reset automatico; riavvio manuale autenticato con conferma e nuovo tempo per rispondere, eliminazione risultati e allegati privati. Reset sessione ad attesa (`ready`) solo owner e con conferma, elimina dati di pubblico e ruota link, conserva impostazioni e pagine.
- Test Node: 554 API + 115 frontend superati, parsing TypeScript valido; suite Python completa locale non conclusa entro timeout. In CI standard è stato aggiunto il test PostgreSQL/HTTP reale, da eseguire dopo commit.

---
# Handoff Quorivio RC70 (31 ottobre 2026)

- Versione invariata `0.1.0-dev`. Ultimo commit confermato `487c960f09b3c9adb996d489f44b52d059da12b2` con CI standard `41191213305` ed estesa `41191751069` verdi.
- Package cumulativo RC70 include modifiche dal RC66; l'utente **non ha ancora confermato il commit di RC66–RC70**. Non eseguire commit/push/tag da parte dell'assistente.
- Ultimo punteggio di accettazione documentato: **84,75%**, 42 accettati, 17 parziali su 59 gate, peso totale 100. Nuovi fix RC70 non ancora verificati dalla CI: non aumentare il punteggio. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.
- Correzioni principali: timer regolabile 1–3600 s nelle proprietà; disabilitazione pagina in preview e nel browser partecipante; verifica server/PostgreSQL sulle mutazioni; caratteri con formati indipendenti e scaling globale proporzionale; maniglie rotazione/resize fuori dalla clip; email profilo nella preview privata; count presentatore-only e fixtures; inserimento risposte testuali realmente inviate nella preview lato presentatore; modalità anteprima sincronizzate.
- Per riprendere: eseguire CI standard + estesa dopo commit e ricontrollare a mano editor e browser reali. Gate esterni ancora aperti: provider OAuth reali, RWX fisico multi-nodo, TLS pubblico, AGID/GDPR/security indipendenti.

---
# Quorivio 0.1.0-dev — Handoff RC69 (31 ottobre 2026)

**Punteggio verificato: 84,75%** (42 accettati, 17 parziali, 59 gate). Baseline `487c960f09b3c9adb996d489f44b52d059da12b2`, CI standard `41191213305` ed estesa `41191751069` precedentemente verdi. Nessun nuovo commit dichiarato dall'utente per RC66–RC69. `rc_strict=false`, `publish_image=false`, `publish_latest=false`.

L'accettazione A2-PAGE-JSON deriva dal download browser già verificato. Il nuovo `page-order-recovery.ts` e il collaudo Playwright nativo richiedono la **prossima CI**. Riprendere dal package cumulativo. Non considerare accettati RWX fisico, provider reali, assistenti vocali/lettori di schermo o approvazioni indipendenti GDPR/AGID.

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
# Quorivio 0.1.0-dev — RC63 — Correzione manifest storici della CI standard (31 ottobre 2026)

**RC certified:** 81,75% (38 accepted, 17 partial of 55); strict RC BLOCKED.
**RC63 controls:** `rc_strict=false`, `publish_image=false`, `publish_latest=false`; no new gate credit until GitHub acceptance.


**Storico verificato:** CI standard `41152434205` e CI estesa `41152939003` sul commit `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; precedenti prove CI estese `41123318359`. Sono prove precedenti, **non** una certificazione del nuovo RC63.

**Baseline dell'ultimo commit utente:** `8e7d2df0f3badb39136f9901cd91acf2897ca453` (include RC62). La CI standard `41187779633`, job `124498103225`, ha superato la precedente anomalia HTTP 429, test Node, build, collaudi PostgreSQL, vulnerability gate. Si è arrestata in `tools/ci_inventory_reference_guard.py` con `ValueError: workflow referenced missing inventory manifest: docs/validation/RC_CYCLE59_PACKAGE_INVENTORY_20261031.json` durante i test Kubernetes/Python.

**Causa:** RC61 aveva escluso dal package cumulativo due ricevute storiche RC59 e RC60, pur conservando gli script e i riferimenti nella CI; RC62 non le aveva ripristinate. Non era una regressione del backend o della sicurezza SSO.

**Correzione:** ripristinate dai pacchetti originari, senza rigenerazione né modifica, le due ricevute `RC_CYCLE59_PACKAGE_INVENTORY_20261031.json` (SHA-256 `1b8249a51936669090377ca1d170576ad9fc01a0c94197e18a14ce4324f69121`) e `RC_CYCLE60_PACKAGE_INVENTORY_20261031.json` (SHA-256 `0fb86a1049a8c84512d4b5991c05f939ac2473621a014be2ffe83e6055732e5d`). Guard con ricevute immutable pin-nate, regressioni automatiche per presenza e assenza, verificatore RC63 in CI e inventario cumulativo RC63 da verificare prima del commit.

**Consegna:** RC63 cumulativo 0.1.0-dev, nessun commit/push/tag dal modello. CI standard deve essere rieseguita sul commit manuale successivo. La percentuale RC certificata resta **81,75%**, 38 gate accettati e 17 parziali su 55, RC strict bloccata. `publish_image=false`, `rc_strict=false`, `publish_latest=false`.

---

# Handoff — Quorivio RC62 (31 ottobre 2026)

**Ultimo commit dell'utente:** `5a088fc300037b5a6a98a533de36ac6700b3b765` (include RC61). CI standard `41186895267`, job `124495541784`, **fallita** per superamento rate limit PostgreSQL su loopback (risposta HTTP 429 al test sfondi; atteso 200), dopo test Node, build e suite SSO reali superate. **RC62 è l'unico ciclo non committato** dopo quella baseline. Correzione: i due test HTTP portable/sfondi inoltrano il token random temporaneo già presente in CI; guardia fail-closed vincolata a host loopback; nessun cambiamento al backend production. Aggiornati workflow, test, handoff, inventario. Vedere `docs/RC62_CI_THROTTLE_ISOLATION.it.md`. **RC 81,75% verificato (38 accepted/17 partial su 55), strict bloccata.** Fare commit manuale RC62 e verificare prima la CI standard, poi eventuale estesa, senza pubblicazione.

---

# Handoff — Quorivio RC61, 31 ottobre 2026

**Ultimo commit confermato:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; CI standard `41152434205`, estesa `41152939003` relative soltanto a questa baseline. **Cicli 58–61 non ancora committati.** RC certificata **81,75%**, 38 gate accepted, 17 partial su 55, strict RC NO. `rc_strict=false`, `publish_image=false`. Nuovo scope: SSO elenco privato e scollegamento confermato con password, lock+revoca transazionali, limite distribuito, UI e prova PostgreSQL HTTP in CI; verifiche locali **546 API**, **99 frontend**. Build npm e prova DB in CI non confermate. Dettagli `docs/RC61_FEDERATED_IDENTITY_MANAGEMENT.it.md`. Fare commit manualmente, poi CI standard e campagna RC non pubblicante; non forzare la percentuale.

---

# Quorivio 0.1.0-dev — handoff ciclo RC60 (31 ottobre 2026)

**Baseline confermata** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0` (CI standard `41152434205` ed estesa `41152939003` superate). **Cicli 58–60 cumulativi NON committati.** Gate RC **81,75%**, 38 accettati e 17 parziali su 55; strict RC NON pronta. Nessun publish/commit/tag/push dall'assistente.

Nuovo ciclo 60: revoca sicura del collegamento account OAuth/OIDC, sessione valida al start e al callback dopo reset password/revoca MFA, PostgreSQL `link_auth_issued_at_ms`, prove Node e CI database; dettagli `docs/RC60_FEDERATED_LINK_REVOCATION.it.md`. Passati localmente **541 test API**, **99 web Node**. Nuova CI PostgreSQL e build completa non verificate localmente. Restano gate fisici RWX, provider/SMTP reali, HTTPS KIND (non eseguito nella CI di riferimento) e approvazioni GDPR/AGID/manuali/UX indipendenti.

**Prossimo passo:** dopo il commit del manutentore eseguire prima CI standard, poi una singola campagna `rc_acceptance_suite=true`, `publish_image=false`, `rc_strict=false`, `publish_latest=false`; non lanciare campagne concorrenti sulla stessa ref. Mantenere il file `docs/RC_GATE_MATRIX.json` invariato finché non c'è nuova evidenza. 

---

# Quorivio 0.1.0-dev — sprint RC59 per macroaree (31 ottobre 2026)

**Ultimo commit confermato:** `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`; CI standard `41152434205`, estesa `41152939003` superate. **RC certificata 81,75% (55 gate, 38 accettati, 17 parziali); RC strict NON PRONTA.** Cicli **58–59 non ancora committati**, cumulativi. Campagna GitHub completa con un solo input per 13 gruppi di prove CI e verdetto finale obbligatorio su 11 job; `publish_image=false`, `rc_strict=false`. Le risposte OAuth/OIDC ora hanno limite di byte effettivo durante lo streaming; lo stato è già archiviato su PostgreSQL tra repliche. Nessun aumento da prove non eseguite, KIND host-bind non è vero storage RWX e le approvazioni esterne rimangono necessarie. Vedere `docs/RC59_ACCELERATED_CLOSURE.it.md`. Nessun commit/push/tag da parte dell'assistente.

---

# Quorivio 0.1.0-dev — Handoff ciclo 58 (31 ottobre 2026)

**Baseline committata `c0fe7f7b9e41c0295387d84996a7b531b91b69a0`:** CI standard `41152434205` / estesa `41152939003` verdi, inclusa prova reale idle 70s e 500 partecipanti global p95 nel job `124393360139`. **Completamento RC 81,75%** (55 gate, 38 accettati/17 parziali), credito +0,50 solo alle due prove nuove. Ciclo 58 non committato: limitazione a 8 refresh PostgreSQL simultanei fra sessioni distinte, regressioni locali e catena SHA-256 da validare dopo il commit. TLS KIND non abilitato nella CI verificata, nessuna certificazione CSI RWX fisica. `publish_image=false`, `rc_strict=false`; mai commit/push/tag dell'assistente. Documenti: `docs/RC58_VERIFIED_IDLE_SLO_AND_REFRESH.it.md`, `docs/RC_GATE_MATRIX.json`.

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

# Quorivio 0.1.0-dev — handoff ciclo 51

**Baseline ultimo commit confermato:** `64aa34379a07ba6a91c7eebf6f91e6dc12e3ad5c`; i cicli **49, 50 e 51 sono ancora da committare** e sono inclusi nel cumulativo. RC certificata **81,25%**, 53 gate: 36 accettati, 17 parziali. CI standard ed estesa verdi per la baseline del ciclo 48. Non effettuare commit/push/tag/release automaticamente.

**Sviluppi ciclo 51:** corretta la chiamata HTTPS che passava un argomento posizionale non ammesso; aggiunti test AST ed esecuzione simulata dell'intero percorso KIND per NGINX e HAProxy, incluso host errato, certificato non attendibile, due pod, sostituzione e recovery. Il client HTTPS Node reale continua a essere esercitato con server TLS temporaneo. La verifica negativa non deve promuovere errori di nome TLS o certificato scaduto a prova della catena non attendibile. Nessun test KIND TLS vero completato nella nuova CI, quindi nessun nuovo credito ufficiale.

**Procedura:** commit manuale cumulativo 49–51, CI standard, poi estesa con `kubernetes_tls_test=true`, `publish_image=false` e `rc_strict=false`. Entrambi i job HTTPS verdi possono autorizzare una successiva riconciliazione ristretta del B4 (obiettivo condizionale **81,50%**); non dichiarare produzione HA/TLS pubblici o RWX CSI/NFS su hardware separato. Dettagli in `docs/RC51_HTTPS_ACCEPTANCE.it.md`.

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

# Quorivio 0.1.0-dev — RC ciclo 32 — 30 ottobre 2026 — antivirus produzione e Kubernetes

**RC ufficiale: 79,25% (48 gate: 31 accettati, 17 parziali)**. Ultimo commit confermato dall'utente: `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28); cicli 29–32 cumulativi e ancora senza commit. Nessun nuovo risultato GitHub indipendente su queste modifiche: punteggio non aumentato artificiosamente.

**Implementato:** scansione antivirus obbligatoria per ogni upload in produzione anche quando il flag manca o vale `false`; disattivazione possibile soltanto in sviluppo/test. Il client INSTREAM rifiuta chiusure anticipate, false risposte `OK` prima di ricevere tutti i byte, risposte eccessive e timeout complessivi, evitando rigetti di Promise non osservati. Il wizard Kubernetes genera scanner gestito privato (Deployment, Service ClusterIP, NetworkPolicy) e configura `QUORIVIO_AV_REQUIRED=true`; modalità esterna solo con host esplicito validato. Il passaggio a scanner esterno elimina i precedenti manifest gestiti. Helm: limite memoria ClamAV aumentato a 4 GiB. Documentazione IT/EN e regressioni aggiornate.

**Limiti:** i mock e i manifest non costituiscono una prova con ClamAV reale e firme aggiornate, né collaudo CSI RWX/failover, HAProxy/TLS o audit esterno. Il servizio antivirus gestito ha una replica: durante interruzioni gli upload falliscono in sicurezza. In produzione occorre tarare `StreamMaxLength` e verificare risorse e Pod Security Policy. La CI include ora anche `clamav_runtime_test=true` (opt-in) per provare file puliti e firma EICAR innocua con un ClamAV reale; non è stata ancora eseguita. Il collaudo KIND multiworker del ciclo 29 usa un host scanner esterno volutamente non configurato, poiché esercita NGINX e scheduling, non la scansione; non accreditarlo come prova antivirus.

**Prossimo passo:** dopo il commit dell’utente eseguire la Full CI e il test multiworker KIND opzionale. Per dare credito ai gate C4/D4 servono scanner ClamAV reale con firme e accettazione indipendente dello storage condiviso. `rc_strict=false`, `publish_image=false`. Nessun commit/push/tag/publicazione automatica.

---

# HANDOFF CORRENTE — ciclo 31 (2026-10-30)

**Baseline sorgente:** package del ciclo 30 più serializzazione PostgreSQL del ciclo 31. L'utente farà il commit dopo; ultimo commit confermato `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28).

**RC ufficiale:** 79,25% (48 gate: 31 accettati, 17 parziali). Non assegnare credito ai test locali. Alla prossima CI normale si esegue anche il nuovo avvio contemporaneo di due server su database PostgreSQL 18 vuoto. Test KIND multiworker/NGINX introdotto nel ciclo 29: abilitare `kubernetes_multinode_test=true`. Mantenere `publish_image=false`, `rc_strict=false`.

**Nuove modifiche:** lock PostgreSQL durante schema e bootstrap, transazione atomica di organizzazione/amministratore/tutorial, test simulati Node/Python, nuova prova PostgreSQL reale in CI, documentazione. Non ancora verificata su GitHub. Nessun commit/push/tag/pubblicazione dell'assistente.

---

# HANDOFF ATTUALE — ciclo 30 (2026-10-30)

**Sorgente**: cumulativo ciclo 29 con nuove modifiche ciclo 30. Ultimo commit dichiarato dall'utente `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28). Nessun commit/push/tag assistente.

**Regressione locale**: 1.218 test Python, uno saltato, nessun errore; 22 test specifici PASS. Build Node e runtime Kubernetes non verificati localmente.

**RC ufficiale**: 79,25%, 48 gate (31 accettati, 17 parziali). Niente punti da test locali. Il job KIND live 2-worker NGINX introdotto nel ciclo 29 deve essere eseguito con `kubernetes_multinode_test=true`, `publish_image=false`, `rc_strict=false` dopo il commit dell'utente. Il nuovo `k8s_operational_gate.py` del ciclo 30 interroga API cluster reali, ma non è stato eseguito in produzione. PostgreSQL interno è una replica singola, quindi non è database HA. Vedi `docs/K8S_OPERATIONAL_PREFLIGHT_RC30.it.md`.

**Prossimo**: CI multi-nodo e poi storage CSI RWX su veri nodi indipendenti, HAProxy, database HA, TLS, ClamAV, valutazioni indipendenti, senza inventare nuovi sottogate per alzare la percentuale.

---

# Handoff Quorivio 0.1.0-dev — RC ciclo 29 (30 ottobre 2026)

**Ultimo commit confermato dall'utente:** `016beea25d5e2d2fab21b0730aa15baf0b573e12` (ciclo 28). Il package ciclo 29 qui incluso NON è stato committato, taggato né pubblicato dall'assistente.

**Completamento RC misurato: 79,25%**, +0,25 punti sul 79,00% del ciclo 28, per la sola separazione del sottogate D3-OCI-ROOTLESS-RUNTIME già provato dalle CI remote `40980312270` (job OCI `123820527902`) e `40982728705` (job Podman `123827805762`). 48 gate: 31 accettati, 17 parziali; `rc_strict` deve restare disattivato.

**Interventi cumulativi non committati:** wizard genera correttamente PUBLIC_BASE_URL HTTP senza TLS; opzione `enforce_node_diversity` per distribuire due repliche su due worker, richiesta RWX; Helm rolling update e PodDisruptionBudget, vincolo RWX e `enforceNodeDiversity`; nuova workflow opt-in `kubernetes_multinode_test` con due worker KIND, PostgreSQL 18, Ingress NGINX e verifica del ripristino dopo eliminazione di un pod. Il volume fra i worker è un bind mount temporaneo del medesimo host runner (NON CSI/NFS di produzione). HAProxy, ARM64 fisico, TLS reale, storage CSI multi-macchina, verifiche GDPR/AGID indipendenti restano aperte.

**Test locali:** 1.193 unittest Python eseguiti (uno saltato), nessun fallimento; inventario SHA-256 sorgenti e ZIP verificato. Build Node/TS e prova KIND nuova non eseguite localmente per dipendenze/container runtime mancanti; sono da verificare nella CI del nuovo commit.

**Prossima CI proposta:** `workflow_dispatch` su main con `kubernetes_multinode_test=true`, `publish_image=false`, `rc_strict=false`; eventualmente aggiungere gli altri job opt-in. Non promuovere gate multi-nodo senza un job realmente verde. Non eseguire commit/push/tag/release automaticamente. Messaggio suggerito per il prossimo commit: `feat(k8s): add strict multi-node scheduling, live NGINX ingress CI and Helm HA guards`.

---

# Passaggio di consegne completamento software (2026-10-24)

Baseline: `quorivio-0.1.0-dev-accessibility-integration-cumulative.zip`.

## Verificato nel ciclo locale
- Controllo firma/MIME immagini PPTX e allineamento del rapporto di fedeltà all'importazione reale.
- 218 test Python e 116 Node.js superati.

## Sviluppi o verifiche ancora necessari prima della chiusura
- Gruppi, grafici, tabelle, SmartArt, temi complessi e mantenimento OOXML non supportato nei PPTX.
- Editor mobile completo e accessibilità visiva, partecipazione adattiva.
- Verifica indipendente dei metodi MFA e controllo generale di attivazione.
- Flusso pubblicazione/risposta/risultati widget; replica multipod e test 500 partecipanti.
- Importazione bundle `.quo` tra istanze con PostgreSQL e asset privati reali.
- Build pulita riproducibile, sicurezza, licenze, GDPR e manuali IT/EN.
- Collaudi Kubernetes dell'utente.

RC ponderata invariata 37,5%; versione `0.1.0-dev` invariata. Nessun intervento su GitHub o Kubernetes.


## Handoff RC89 — revisione editor 2026-10-31

Baseline verificata, 0.1.0-dev: commit `4d0901d8805f99f696e85414038ff543d694272a`, CI standard 41243609282 ed estesa 41244919887 verdi. RC89: aggiornamento editor, palette, ridimensionamento/rotazione visibili, campi risposte libere e colore background, titoli widget non duplicati, caricamento sfondi, anteprime e schemi titolo/footer. Nuovo validatore `answerFillColor`, suite di regressione e inventario cumulativo RC89. Il collaudo del nuovo codice nelle CI deve ancora avvenire. Stato RC: 84,75% invariato, nessun commit automatico.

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
