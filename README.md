# Cruscotto OSINT — metodo v8

**Versione 2.0.0** (28 dicembre 2026) · novità in [CHANGELOG.md](CHANGELOG.md)

Una skill per Claude che produce un **cruscotto quotidiano del rischio di disordini e conflitti** rilevante per un paese, con verifica multi-fonte per ogni singola affermazione. Il profilo di esempio è l'Italia.

*An Agent Skill for Claude that builds a daily, multi-source risk dashboard (social unrest and conflict) for one country. Documentation is in Italian; an Italy profile is included as an example.*

> È un ausilio di ragionamento, non intelligence formale. La scala è qualitativa e le previsioni a 1-3 mesi hanno un alto tasso di errore.

## ▶ Avvio rapido (italiano)

**Claude Code**

1. Installa la skill:
   ```bash
   git clone https://github.com/igorboano/cruscotto-osint.git ~/.claude/skills/cruscotto-osint
   ```
2. Apri una **nuova sessione** di Claude Code.
3. Scrivi: **configura il cruscotto**
4. Rispondi alle domande (lingua, paese, email, archivio, revisore). Claude scrive `config.yaml` nella cartella di lavoro.

**App Claude**

1. Scarica lo zip della skill e caricalo come skill, se il tuo piano lo permette. La cartella dentro lo zip deve chiamarsi `cruscotto-osint`.
2. Scrivi: **configura il cruscotto**
3. Rispondi alle domande come sopra. La configurazione viene salvata su Google Drive, nel file `cruscotto-osint-config` (serve il connettore Google Drive).

Frasi che avviano la configurazione, in italiano o in inglese: **configura il cruscotto** · **configure the dashboard** · **set up the dashboard**. La conversazione segue la lingua che usi.

Per la configurazione non serve Python. Serve solo per grafici ed email, vedi sotto.

## ▶ Quick start (English)

**Claude Code**

1. Install the skill:
   ```bash
   git clone https://github.com/igorboano/cruscotto-osint.git ~/.claude/skills/cruscotto-osint
   ```
2. Open a **new session** in Claude Code.
3. Type either trigger phrase: **configure the dashboard** or **configura il cruscotto**
4. Answer the setup questions (language, country, email, archive, reviewer). Claude writes `config.yaml` in the working folder.

**Claude app**

1. Download the skill zip and upload it as a skill, if your plan allows it. The folder inside the zip must be named `cruscotto-osint`.
2. Type either trigger phrase: **configure the dashboard** or **configura il cruscotto**
3. Answer the setup questions as above. The configuration is saved on Google Drive, in the file `cruscotto-osint-config` (the Google Drive connector is required).

Setup does not need Python. Python 3 with matplotlib is only needed for charts and email generation.

*Both trigger phrases work. The setup follows the language you write in. The methodology documents are in Italian.*

## Cosa fa

- **8 canali** con posizione 0-100, confidenza e tendenza, più un **canale 9** di segnali deboli. Nel profilo Italia: carburante, categorie-detonatore, clima sociale, migrazione, politica, Russia/Ucraina, Medio Oriente, energia.
- **Etichette per affermazione**: ogni evento, autore, numero e causa è `FATTO`, `DICHIARATO DA [X]` o `NON CONFERMATO`. Cento articoli che ripetono un comunicato valgono una fonte.
- **Parte opposta obbligatoria**: nessun punteggio sale senza aver cercato cosa dice l'altra parte.
- **Le 3 affermazioni più fragili** del giorno, con cosa le reggerebbe e cosa le smentirebbe.
- **Revisore come avvocato della parte accusata**: un secondo agente cerca, nella lingua della parte accusata, la sua versione di ogni attribuzione (smentite, avvisi dati in anticipo, collaborazione) e segnala dove l'analisi ha preso la cornice di un solo blocco.
- **Avvisi della parte accusata**: accanto a ogni attribuzione si riporta se l'accusato aveva avvisato o collaborato; un dato letto solo nel titolo di un feed non è mai `FATTO`.
- **Lettura diretta di fonti non occidentali** (TASS, Meduza, Asharq Al-Awsat, …) e di feed nelle lingue locali delle parti in conflitto (russo, persiano, arabo, ebraico, ucraino), per compensare lo sbilanciamento dei motori di ricerca.
- **Contro il bias occidentale (v8)**: ordine invertito nella stesura (prima la versione della parte accusata), quota per blocco misurata a ogni rilevazione (oltre il 50% di fonti occidentali un canale di conflitto non può salire), test di simmetria sulle etichette e verifica settimanale delle omissioni. Il bias si riduce e si misura, non si elimina: il report lo dichiara sempre.
- **Log, storico ed email HTML** con due grafici.

## Requisiti

- Claude (app o Claude Code) con ricerca web e lettura di pagine web.
- Facoltativi, consigliati: connettori Google Drive/Docs (log e storico) e Gmail (invio del report); la possibilità di lanciare un agente separato (revisore); le attività programmate (rilevazione automatica).
- Per gli script: Python 3 con `matplotlib`.

## Installazione

1. Scarica o clona questo repository.
2. Aggiungi la cartella `cruscotto-osint` come skill nel tuo ambiente Claude:
   - **Claude Code**: copia la cartella in `~/.claude/skills/` (personale) o in `.claude/skills/` del progetto;
   - **app Claude**: carica la cartella compressa (.zip) come skill, se il tuo piano o la tua organizzazione lo consente.
3. Scrivi a Claude: **"configura il cruscotto"**.

## Configurazione guidata

Al primo avvio la skill non trova la configurazione (il file `cruscotto-osint-config` su Drive, oppure `config.yaml` in Claude Code) e ti guida in 8 passi: lingua e paese, archivio (Drive o cartella locale), email, test delle fonti, salvataggio della configurazione, prima rilevazione di prova, automazione facoltativa. Ogni azione (creare documenti, inviare un'email di prova, programmare la rilevazione) avviene solo con il tuo sì.

In seguito puoi cambiare una singola voce ("cambia l'email", "aggiungi un canale", "passa al profilo Francia") senza rifare tutto.

I tuoi dati personali stanno solo nella configurazione: `config.yaml` in Claude Code, il file `cruscotto-osint-config` su Drive nell'app Claude. Il `.gitignore` esclude `config.yaml` dal repository. **Non pubblicarlo.**

## Uso

- "analisi mondiale" / "fai la rilevazione": rilevazione completa.
- "aggiornami su Hormuz": analisi mirata, dichiarata come parziale.
- "configura il cruscotto" / "cambia …": configurazione e riconfigurazione.

## Struttura

```
cruscotto-osint/
├── SKILL.md                    # istruzioni operative per Claude
├── config.example.yaml         # modello di configurazione (senza dati personali)
├── references/
│   ├── metodo.md               # regole v8-1 → v8-6 e v7-1 → v7-6, scala, campane, doppia verifica
│   ├── profilo-italia.md       # canali, fonti e ricerche per l'Italia (esempio)
│   ├── fonti-e-feed.md         # feed RSS testati e fonti non leggibili in automatico
│   ├── setup-guidato.md        # configurazione guidata e riconfigurazione
│   └── formato-report.md       # log, storico, struttura JSON dell'email
└── scripts/
    ├── grafici.py              # i due grafici PNG
    └── email_html.py           # l'email HTML da un JSON
```

## Aggiungere un paese

Copia `references/profilo-italia.md` in `references/profilo-<paese>.md` e sostituisci istituzioni, stampa schierata (due blocchi speculari), categorie-detonatore e ricerche. Oppure chiedi alla configurazione guidata di crearlo con te.

## Fonti e limiti noti

Lo stato dei feed e delle fonti bloccate (robots, paywall, limiti di frequenza) è in `references/fonti-e-feed.md`, verificato a dicembre 2026 da un ambiente cloud. Il risultato dipende da dove gira Claude: la configurazione guidata lo riverifica. La skill **non aggira** blocchi, paywall o regole robots: li dichiara come lacune.

## Licenza

[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0) — vedi `LICENSE`.

Uso, modifica e condivisione sono gratuiti per scopi non commerciali; l'uso commerciale non è consentito. Il codice è pubblico, ma questa non è una licenza open source in senso stretto. Le versioni pubblicate in precedenza con licenza MIT restano utilizzabili secondo quella licenza.
