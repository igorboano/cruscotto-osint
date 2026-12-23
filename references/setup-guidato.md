# Configurazione guidata

Tre modalità:
- **Configurazione completa**: al primo avvio, quando `config.yaml` non esiste, o se l'utente chiede "configura il cruscotto da capo".
- **Riconfigurazione parziale**: quando l'utente chiede di cambiare una sola cosa.
- **Controllo all'avvio**: all'inizio di ogni rilevazione, se `config.yaml` esiste.

Regole valide per tutte:
- Lingua: fai le domande nella lingua in cui scrive l'utente (italiano o inglese). La scelta "lingua del report" in `config.yaml` (`lingua_report`: `it` o `en`) è separata: il report segue quella scelta, non la lingua della chat. I file di metodo sono in italiano; traducili al volo.
- Primo avvio: i dati di base (lingua, paese, fuso, email, archivio, revisore) si chiedono in un solo messaggio, come indicato in `SKILL.md` §0; con il sì dell'utente scrivi `config.yaml`. I passi successivi si fanno uno alla volta.
- Un passo alla volta. Chiedi, aspetta la risposta, conferma, poi passa al successivo. Se hai uno strumento di domande a scelta multipla, usalo per le scelte chiuse.
- Non creare file, documenti, email o attività programmate senza un sì esplicito dell'utente per QUEL passo.
- Se uno strumento non è disponibile nell'ambiente (connettore, attività programmate, lancio di agenti), dillo con chiarezza, proponi l'alternativa e prosegui. Non bloccarti.
- Non chiedere mai password, chiavi API o codici in chat.
- `config.yaml` contiene dati personali: ricorda all'utente che non va pubblicato (il `.gitignore` del pacchetto lo esclude).

---

## Configurazione completa (8 passi)

### Passo 1 — Presentazione
In 4-5 righe: cosa fa il cruscotto (8 canali + segnali deboli, punteggio 0-100, verifica per affermazione, revisore indipendente, report via email con grafici); cosa servirà (un indirizzo email, uno spazio per log e storico, circa 10 minuti); che è un ausilio di ragionamento, non intelligence formale. Chiedi se procedere.

### Passo 2 — Domande di base
1. Lingua del report (default: italiano).
2. Paese da monitorare. Mostra i profili disponibili in `references/` (es. `profilo-italia.md`). Se il paese non ha un profilo: proponi di crearne uno copiando quello di esempio e adattandolo insieme (istituzioni, stampa schierata a due blocchi, categorie-detonatore, canali di conflitto rilevanti).
3. Città o area di interesse per le antenne locali (facoltativa).
4. Fuso orario (deducilo dal paese e chiedi conferma).
5. Indirizzo email per i report.

### Passo 3 — Archivio (log e storico)
Chiedi: Google Drive oppure cartella locale.
- **Google Drive**: verifica che il connettore Drive/Docs sia attivo. Se non lo è, spiega come collegarlo e offri la cartella locale come alternativa. Se è attivo, proponi di creare (con il sì dell'utente) una cartella "Cruscotto OSINT", un documento "log-rilevazioni" con l'intestazione e la riga `[aggiornate al —]` per le date sentinella, e una sottocartella "storico". Annota gli ID nel config: l'utente non deve copiarli a mano.
- **Cartella locale**: chiedi il percorso, crea `log-rilevazioni.md` e la cartella `storico/`.
- Se l'utente ha già un log di rilevazioni precedenti, chiedi dove si trova e usalo.

### Passo 4 — Email
Verifica che un connettore email (es. Gmail) sia collegato. Se sì, proponi un'email di prova all'indirizzo indicato, con oggetto "Cruscotto OSINT — prova di configurazione". Inviala solo dopo il sì. Se non c'è un connettore: il report verrà consegnato come file HTML nella conversazione; dillo.

### Passo 5 — Test delle fonti
Prova ogni feed di `references/fonti-e-feed.md` e mostra una tabella Fonte | Stato (✅/⚠️/❌) | Orario della copia | Nota. Se un feed fallisce, aggiorna lo stato nella tabella e avvisa l'utente; non cercare di aggirare i blocchi. Spiega in una riga che i risultati dipendono dall'ambiente da cui si legge.

### Passo 6 — Riepilogo e salvataggio
Mostra il `config.yaml` compilato (struttura in `config.example.yaml`), segnalando i campi ancora vuoti. Salvalo solo dopo il sì, in questa posizione:
- **app Claude con Google Drive**: un file di testo intitolato `cruscotto-osint-config` nella cartella del cruscotto su Drive (la cartella della skill è di sola lettura). Mantieni privato il file: non condividerlo;
- **Claude Code o cartella locale**: `config.yaml` nella cartella di lavoro.
Ricorda che non va pubblicato.

### Passo 7 — Prima rilevazione di prova
Proponi di eseguirne subito una completa. Avvisa che richiede tempo e un consumo di crediti significativo (decine di ricerche, letture dirette, revisore). Se l'utente preferisce, proponi una versione ridotta dichiarata come tale.

### Passo 8 — Automazione (facoltativa)
Chiedi se vuole una rilevazione automatica giornaliera e a che ora. Se l'ambiente offre attività programmate, preparane il testo (istruzione autosufficiente: "usa la skill cruscotto-osint con il config in [posizione] ed esegui una rilevazione completa, poi invia l'email") e creala solo dopo il sì, dicendo come si disattiva. Se non le offre, dillo e indica l'alternativa (avvio manuale, oppure Claude Code con uno scheduler locale).

Chiudi con un riepilogo di 3-4 righe: cosa è configurato, dove stanno log e storico, quando arriva la prossima rilevazione, come chiedere modifiche.

---

## Riconfigurazione parziale

Si attiva su richiesta, in qualsiasi momento, es.: "cambia l'email", "sposta l'archivio su una cartella locale", "aggiungi un canale", "passa al profilo Francia", "cambia l'orario", "cambia il modello del revisore".

1. Leggi `config.yaml`.
2. Identifica SOLO la voce da cambiare. Se la richiesta è ambigua, fai una domanda.
3. Mostra prima → dopo.
4. Se la modifica richiede un'azione (nuovo documento, test della nuova email, modifica dell'attività programmata), chiedi il sì per quell'azione.
5. Salva. Non toccare nient'altro.

Casi particolari:
- **Nuovo canale**: aggiungilo al profilo del paese (non al metodo), con fonti a due campane e almeno 2 ricerche. Avvisa che il composito cambia base e che il confronto con le rilevazioni precedenti va letto con cautela.
- **Cambio di paese**: avvisa che il log precedente non è confrontabile; proponi un nuovo log.

---

## Controllo all'avvio (ogni rilevazione)

Verifiche rapide, senza chiedere nulla se tutto è a posto:
1. `config.yaml` leggibile e campi essenziali presenti (email, archivio, profilo).
2. Profilo indicato esistente.
3. Archivio raggiungibile (documento log o cartella).
4. Connettore email disponibile (se configurato).

Se qualcosa non va:
- **Con l'utente presente**: spiega il problema in una riga e proponi di sistemare SOLO quella voce (riconfigurazione parziale).
- **In una rilevazione automatica senza nessuno davanti**: fai tutto ciò che si può fare senza la parte mancante (es. salva il report in un file se l'email non funziona) e segnala il problema nella notifica o nel report. Non riconfigurare da solo.

Se l'utente ha già una skill precedente che risponde alle stesse richieste (es. una versione personale del metodo), segnalalo: due skill con le stesse parole chiave si contendono la richiesta. Suggerisci di disattivarne una nelle impostazioni delle skill.
