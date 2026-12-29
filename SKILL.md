---
name: cruscotto-osint
description: >-
  Cruscotto OSINT del rischio disordini/conflitti per un paese (profilo di esempio: Italia). Usare quando l'utente chiede "analisi mondiale", "cruscotto", "rilevazione", "configura il cruscotto", oppure in inglese "worldwide analysis", "dashboard", "set up the dashboard", "configure the dashboard", "run the dashboard", una valutazione geopolitica con verifica multi-fonte, oppure vuole configurare, riconfigurare o automatizzare il cruscotto. Rispondi nella lingua dell'utente (italiano o inglese). Metodo v8: etichette per affermazione (FATTO / DICHIARATO DA / NON CONFERMATO), parte opposta prima di alzare un punteggio, fonti nelle lingue locali delle parti in conflitto, ordine invertito, quota per blocco, test di simmetria, revisore avvocato della parte accusata, verifica settimanale del bias, report HTML con grafici.
---

# Cruscotto OSINT — metodo v8

Sistema di monitoraggio qualitativo del rischio di disordini e conflitti rilevante per un paese. Produce ogni giorno: 8 canali con posizione 0-100, confidenza e tendenza; un canale 9 di segnali deboli; le 3 affermazioni più fragili; il confronto con la rilevazione precedente; le date sentinella; una checklist delle fonti; un log e uno storico; un'email HTML con due grafici.

È un ausilio di ragionamento, non intelligence formale. Dichiaralo sempre nei limiti.

## 0. Prima di tutto: la configurazione

1. Cerca la configurazione, in quest'ordine:
   - se è disponibile un connettore Google Drive: un file intitolato `cruscotto-osint-config` (è la posizione consigliata nell'app Claude, dove la cartella della skill è di sola lettura);
   - un file `config.yaml` nella cartella di lavoro dell'utente o nella cartella della skill (Claude Code);
   - dove l'utente indica.
2. **Se non esiste** → non fare una rilevazione. Apri subito la configurazione iniziale, nella lingua dell'utente (se scrive in inglese, fai le domande in inglese): in **un solo messaggio** chiedi i dati di base: lingua del report, paese (default Italia), fuso orario (default Europe/Rome), email di destinazione, archivio (Google Drive oppure cartella locale, con il percorso), revisore (opus o sonnet). Quando l'utente risponde, riepiloga i dati e chiedi un sì per salvare la configurazione. Con il sì, salvala nella posizione indicata in `references/setup-guidato.md` e conferma dove l'hai salvata. Il resto (connettori, test delle fonti, automazione) segue `references/setup-guidato.md`, un passo alla volta e solo su richiesta.
3. **Se l'utente chiede di cambiare qualcosa** ("cambia l'email", "aggiungi un canale", "passa al profilo X") → segui la sezione "Riconfigurazione parziale" di `references/setup-guidato.md`.
4. **Se esiste** → esegui il controllo rapido (sezione "Controllo all'avvio" di `references/setup-guidato.md`), poi la rilevazione.

`config.yaml` contiene dati personali (email, ID di file). Non mostrarlo in un report, non includerlo mai in un repository pubblico.

## 1. Leggere il metodo e il profilo

- Leggi per intero `references/metodo.md` (regole v8-1 → v8-6, poi v7-1 → v7-6, scala, campane, doppia verifica). Prevalgono le v8, poi le v7, poi il resto. Tieni presente il motivo della v8: autore, revisore e motore di ricerca condividono un orientamento verso le fonti occidentali; va ridotto e misurato, e dichiarato come limite.
- Leggi il profilo del paese indicato in `config.yaml` (`profilo`), es. `references/profilo-italia.md`: canali, fonti, antenne deboli e l'elenco delle ricerche obbligatorie.
- Leggi `references/fonti-e-feed.md`: feed RSS da leggere e fonti non leggibili in automatico.

## 2. Raccolta (nell'ordine)

1. **Feed RSS** (`references/fonti-e-feed.md`), inclusi i feed v8-1 nelle lingue locali delle parti in conflitto (procedura di riserva se un indirizzo non risponde): leggili con lo strumento di lettura web, chiedendo i titoli delle ultime 24-36 ore con data/ora. Annota l'orario della copia. Scarta le copie più vecchie di 48 ore.
2. **Ricerche** del profilo (minimo quelle elencate, es. 33 per l'Italia). Per i canali di conflitto cerca PRIMA le fonti non occidentali, poi quelle occidentali: la narrativa occidentale non è il frame, è il contrappeso. Scarta gli articoli dell'anno precedente.
3. **Letture dirette**: almeno 1 articolo intero delle ultime 48 ore per ciascuna fonte elencata in `references/fonti-e-feed.md` (sezione "Letture dirette"), più almeno 2 dai feed v8-1. URL presi dai feed o dalle ricerche. Se l'ambiente ha una shell, segui anche la sezione "Lettura dal terminale" dello stesso file.
4. Fonti bloccate (robots, paywall): **non aggirarle**. Dichiarale nella checklist con il motivo.

Se non c'è tempo o spazio per la raccolta completa, dichiaralo in testa al report: mai presentare un'analisi parziale come completa.

## 3. Verifica per affermazione (v7-1, v7-2, v8-3, v8-4, v8-5)

Ogni affermazione che sposta un punteggio, diventa trigger o data sentinella si scompone in EVENTO / AUTORE / NUMERI / CAUSA, e ogni elemento riceve un'etichetta:
- **FATTO**: confermato da baricentri opposti o da prove pubbliche verificabili;
- **DICHIARATO DA [X]**: una sola fonte primaria, gli altri la riprendono (cento articoli che ripetono un comunicato valgono una fonte);
- **NON CONFERMATO**: fonte unica di un solo blocco, oppure contraddetta. Scrivi "NON CONFERMATO — fonte unica, blocco [X]".

Distingui sempre intraday da chiusura (prezzi) e data dell'evento da data della notizia.

Prima di alzare un canale, o di abbassarlo di 2+ punti, cerca esplicitamente la posizione della parte opposta. Per gli attacchi con vittime cerca anche l'eventuale rivendicazione del presunto autore (v7-2). Se non la trovi: "parte opposta non raggiunta" e la confidenza non può essere ALTA. Accanto a ogni attribuzione riporta anche se la parte accusata aveva avvisato, notificato o collaborato (es. avviso del controllo del traffico aereo); per le attribuzioni che spostano un punteggio fai almeno una ricerca nella sua lingua. Un dato preso solo dal titolo di un feed va segnato "(solo titolo del feed)" e non può essere FATTO (v8-5). La politica estera USA è variabile obbligatoria in ogni valutazione di sicurezza europea.

**Test di simmetria (v8-4):** per ogni attribuzione ed etichetta che sposta un punteggio chiediti che etichetta e che parole useresti se lo stesso fatto, con le stesse prove, fosse attribuito all'altra parte; se la risposta è diversa, correggi.

**Quota per blocco (v8-3):** nei canali di conflitto conta le fonti primarie per blocco (definizioni in `metodo.md`). Se le occidentali superano il 50%, quel canale non può salire e la confidenza è al massimo MEDIA.

## 4. Stesura

Per i canali 1-8, in prosa breve: fatti con fonte ed etichetta (nei canali di conflitto con l'ordine invertito della v8-2: prima la versione della parte accusata, poi chi accusa, poi il contrappeso occidentale); paragrafo ANTENNE DEBOLI; riga `Posizione: [0-100] | Confidenza | Tendenza`; Nota. Canale 9: 3-5 segnali BASSO/MODERATO/ELEVATO.
Poi, in quest'ordine: **Le 3 affermazioni più fragili** (cosa la regge, cosa la smentirebbe, quanto pesa) → **Riepilogo** (canali sotto pressione, trigger 24-72 ore, detonatore 1-3 mesi, cosa è salito/sceso, antenne deboli) → **Confronto con l'ultima rilevazione** (tabella Canale | Precedente | Oggi | Delta | Nota) → **Date sentinella** (3-5) → **Limiti e checklist fonti** (✅/⚠️/❌ per canale, più le righe FEED RSS, LETTURE DIRETTE, QUOTA BLOCCHI, ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA e TEST DI SIMMETRIA; formato in `references/fonti-e-feed.md`). Dichiara sempre il limite del bias occidentale condiviso da motore di ricerca, autore e revisore. Con un ❌ l'analisi è incompleta: dillo.

Composito = media semplice dei canali 1-8 (arrotondata; tra parentesi un decimale).

## 5. Revisore indipendente, avvocato della parte accusata (v7-4, v8-6) — ogni rilevazione

Se è disponibile uno strumento per lanciare un agente separato, lancialo (modello da `config.yaml`, `revisore.modello`). Passagli max 7 affermazioni: quelle che spostano un canale di 2+ punti, i trigger delle prossime 72 ore, le attribuzioni di responsabilità su eventi di sicurezza (se nessuna supera la soglia, le 5 più rilevanti). Il suo ruolo è fare da AVVOCATO DELLA PARTE ACCUSATA, non solo controllare date e numeri. Dagli queste istruzioni:
1. per ogni attribuzione almeno 2 ricerche nella lingua della parte accusata (russo, persiano, arabo, ebraico, ucraino…), sulle sue testate locali e ufficiali, e la VERSIONE DELLA PARTE ACCUSATA (smentita, spiegazione alternativa, avvisi dati in anticipo, collaborazione, silenzio);
2. niente "posizione non trovata" senza quelle ricerche: in quel caso elenca query e lingua;
3. segnala dove l'analisi ha adottato la cornice di un solo blocco (parole, ordine, omissioni), anche se date e numeri sono giusti, e applica il test di simmetria alle 3 affermazioni più importanti;
4. poi etichetta corretta, fonte primaria, cosa la smentirebbe, le 3 più fragili; max ~700 parole.
Applica le correzioni PRIMA di scrivere log ed email e dichiarale nella sezione "Cosa ha corretto il revisore", con la versione della parte accusata per ogni attribuzione. Annota token, strumenti, durata. Se il revisore non è disponibile, dichiaralo come limite.

## 5b. Verifica settimanale del bias (v8-6b)

Una volta a settimana (giorno da `config.yaml`, `audit.giorno`; default domenica), se puoi lanciare un agente separato: dagli gli storici degli ultimi 7 giorni e i feed non occidentali; chiedigli di rileggere i report usando SOLO fonti non occidentali e di contare omissioni della versione della parte accusata, etichette asimmetriche e notizie non occidentali rilevanti mancanti, con 3-5 esempi e una proposta di regola se un errore si ripete. Riporta il risultato nel log e nell'email di quel giorno.

## 6. Archivio, storico, email

- **Log**: aggiungi in fondo al documento log un blocco `=== RILEVAZIONE [data] (metodo v8) ===` con la riga `[data] | c1 | … | c8 | composito`, confidenze, tendenze, note sintetiche, correzioni del revisore, righe LETTURE DIRETTE, QUOTA BLOCCHI, ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA, REVISORE (e AUDIT SETTIMANALE nel giorno previsto). Aggiorna la riga `[aggiornate al …]` delle date sentinella. Rileggi per verificare; se fallisce riprova una volta, poi segnalalo.
- **Storico**: salva l'analisi completa come documento `Rilevazione_[AAAA-MM-GG]`.
- **Grafici**: `python3 scripts/grafici.py --log <testo_log.txt> --oggi c1,...,c8 --data AAAA-MM-GG --out <cartella>`. Guarda i PNG prima di inviarli.
- **Email**: componi i contenuti in un file JSON (struttura in `references/formato-report.md`) e genera l'HTML con `python3 scripts/email_html.py --dati report.json --out email.html`. Invia con il connettore email all'indirizzo di `config.yaml`: grafici come allegati inline (`cid:att0`, `cid:att1`, nello stesso ordine). Nel testo scrivi sempre "Ucraina"/"ucraino" per esteso, mai la sigla di due lettere seguita da ":" o "=": i filtri di privacy la scambiano per un identificativo di client e bloccano l'invio (lo script la corregge e segnala altri casi su stderr; vedi "Parole che bloccano l'invio" in `references/formato-report.md`). Se l'invio è bloccato lo stesso, crea una bozza senza destinatario e dillo all'utente: non aggirare il filtro.

Dettagli di formato: `references/formato-report.md`.

## 7. Analisi in chat (non programmata)

Se l'utente chiede un'analisi al volo e una rilevazione completa è stata fatta da poco, puoi partire da quella più un aggiornamento mirato, ma devi dichiarare in testa che l'aggiornamento è parziale e su quali fonti si basa. Applica comunque etichette, parte opposta e limiti.
