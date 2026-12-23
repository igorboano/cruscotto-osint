# Cruscotto OSINT — metodo v7

Una skill per Claude che produce un **cruscotto quotidiano del rischio di disordini e conflitti** rilevante per un paese, con verifica multi-fonte per ogni singola affermazione. Il profilo di esempio è l'Italia.

*An Agent Skill for Claude that builds a daily, multi-source risk dashboard (social unrest and conflict) for one country. Documentation is in Italian; an Italy profile is included as an example.*

> È un ausilio di ragionamento, non intelligence formale. La scala è qualitativa e le previsioni a 1-3 mesi hanno un alto tasso di errore.

## Cosa fa

- **8 canali** con posizione 0-100, confidenza e tendenza, più un **canale 9** di segnali deboli. Nel profilo Italia: carburante, categorie-detonatore, clima sociale, migrazione, politica, Russia/Ucraina, Medio Oriente, energia.
- **Etichette per affermazione**: ogni evento, autore, numero e causa è `FATTO`, `DICHIARATO DA [X]` o `NON CONFERMATO`. Cento articoli che ripetono un comunicato valgono una fonte.
- **Parte opposta obbligatoria**: nessun punteggio sale senza aver cercato cosa dice l'altra parte.
- **Le 3 affermazioni più fragili** del giorno, con cosa le reggerebbe e cosa le smentirebbe.
- **Revisore indipendente**: un secondo agente prova a smontare le affermazioni chiave prima della pubblicazione.
- **Lettura diretta di fonti non occidentali** (TASS, Meduza, Asharq Al-Awsat, …) via feed RSS, per compensare lo sbilanciamento dei motori di ricerca.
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

Al primo avvio la skill non trova `config.yaml` e ti guida in 8 passi: lingua e paese, archivio (Drive o cartella locale), email, test delle fonti, salvataggio della configurazione, prima rilevazione di prova, automazione facoltativa. Ogni azione (creare documenti, inviare un'email di prova, programmare la rilevazione) avviene solo con il tuo sì.

In seguito puoi cambiare una singola voce ("cambia l'email", "aggiungi un canale", "passa al profilo Francia") senza rifare tutto.

I tuoi dati personali stanno solo in `config.yaml`, che il `.gitignore` esclude dal repository. **Non pubblicarlo.**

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
│   ├── metodo.md               # regole v7-1 → v7-6, scala, campane, doppia verifica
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

MIT — vedi `LICENSE`.
