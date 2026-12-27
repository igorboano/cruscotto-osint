# Metodo v7 — regole generali

Valido per qualsiasi paese. I canali, le fonti e le ricerche specifiche stanno nel profilo del paese (es. `profilo-italia.md`).

Le regole v7-1 → v7-6 PREVALGONO su qualsiasi altra parte di questo file in conflitto.

Perché esiste la v7: con le versioni precedenti, più testate che riportavano lo stesso EVENTO venivano contate come conferma anche dell'AUTORE o dei NUMERI, che invece venivano da una sola fonte primaria ripresa da tutti.

---

## REGOLA v7-1 — Etichetta per ogni affermazione (non per canale)

Ogni affermazione che sposta un punteggio, o che diventa trigger o data sentinella, si scompone in quattro elementi: EVENTO (è successo?), AUTORE/ATTRIBUZIONE (chi è stato), NUMERI (quanti, quanto), CAUSA (perché). Ogni elemento riceve UNA etichetta:

- **FATTO** = confermato da baricentri opposti, oppure da prove pubbliche verificabili (dati ufficiali, video verificati, registri).
- **DICHIARATO DA [X]** = una fonte primaria identificata; gli altri la riprendono. Va scritto chi è X.
- **NON CONFERMATO** = fonte unica di un solo blocco, oppure contraddetta.

"Più fonti confermano" è ammesso SOLO se le fonti confermano lo STESSO elemento in modo indipendente. Cento articoli che ripetono un comunicato valgono una fonte. La ridondanza conferma gli EVENTI, non le attribuzioni.

Si distingue sempre il dato INTRADAY dal dato di CHIUSURA (prezzi) e la DATA dell'evento dalla data della notizia.

## REGOLA v7-2 — Nessun punteggio sale senza la parte opposta

Prima di alzare un canale (o di abbassarlo di 2 o più punti) si cerca esplicitamente cosa dice la parte opposta sull'affermazione specifica che motiva il cambio. Se non viene trovata: si scrive "parte opposta non raggiunta" e la confidenza del canale non può essere ALTA.

RIVENDICAZIONI: per ogni attacco con vittime si cerca anche che cosa ha dichiarato il presunto autore (rivendicazione, smentita o silenzio), prima di scrivere "nessuna rivendicazione trovata". Una rivendicazione di altri attacchi nello stesso luogo o giorno NON è la rivendicazione di quell'evento: si riportano entrambe le cose e si dice se il legame è provato.

## REGOLA v7-3 — Le 3 affermazioni più fragili

Ogni report contiene una sezione fissa, prima del riepilogo: "Le 3 affermazioni più fragili di oggi". Per ciascuna: cosa la regge (fonte primaria, tipo di prova), cosa la smentirebbe, quanto pesa sul punteggio.

## REGOLA v7-4 — Revisore indipendente

Dopo la stesura, un agente separato (che non ha scritto l'analisi) cerca di SMONTARE solo: le affermazioni che spostano un canale di 2+ punti rispetto alla rilevazione precedente, quelle che diventano trigger delle prossime 72 ore, le attribuzioni di responsabilità su eventi di sicurezza. Massimo 7 affermazioni. Le sue correzioni si applicano PRIMA di scrivere il log e inviare l'email; nel report si dichiara cosa ha corretto. Se il revisore non è disponibile, lo si dichiara come limite.

## REGOLA v7-5 — Formato del report

Email HTML con due grafici inline: (a) barre orizzontali della posizione per canale sulle 4 fasce colorate, con tacca della rilevazione precedente; (b) andamento di composito e dei due canali più sensibili del profilo nel mese, dal log. Poi: tabella punteggi con delta, affermazioni fragili, canali in prosa breve con etichette colorate, date sentinella, limiti e checklist, stato di log e storico. Il composito è la media semplice dei canali 1-8 (pesi non definiti). Dettagli in `formato-report.md`.

## REGOLA v7-6 — Lettura diretta delle fonti non occidentali e critiche

Gli estratti di un motore di ricerca (spesso basato negli USA) sottorappresentano le fonti non occidentali e restituiscono spesso articoli dell'anno precedente. A ogni rilevazione:

- si leggono PRIMA i feed RSS elencati in `fonti-e-feed.md`;
- si legge PER INTERO almeno 1 articolo delle ultime 48 ore per ogni fonte della lista "Letture dirette";
- REGOLA 48 ORE: lo strumento di lettura può restituire una copia salvata con ritardo; si annota l'orario della copia e si scarta ciò che ha più di 48 ore;
- le fonti non leggibili in automatico (robots, paywall, blocchi) NON si aggirano: si dichiarano con il motivo;
- in checklist si riportano i feed letti con copia recente e le letture dirette riuscite.

---

## Scala a 4 livelli

- VERDE (0-25): sorveglianza ordinaria
- GIALLO (25-50): tensione che monta
- ROSSO (50-75): innesco imminente (24-72 ore)
- NERO (75-100): crisi già in atto / rottura (è l'evento, non la vigilia)

## Tre dati per canale

1. POSIZIONE (0-100): dove siamo sulla scala.
2. CONFIDENZA (ALTA / MEDIA / BASSA): quanto fidarsi del giudizio.
3. TENDENZA (in salita / stabile / in calo): previsione a 1-3 mesi.

## Principio della campana debole

Se un canale ha una sola voce forte (l'altra difficile da reperire), NON si sposta il punteggio per finta equità: si ABBASSA LA CONFIDENZA.

L'assenza di informazione NON è assenza di rischio. Dove la campana è debole, il rischio può essere sottostimato, mai il contrario.

- Confidenza ALTA = due o più campane forti convergono.
- Confidenza MEDIA = campane discordi, o una debole.
- Confidenza BASSA = una sola voce disponibile, stima provvisoria.

## Simmetria delle fonti

Nessuna fonte è neutrale: ognuna va etichettata per inclinazione. La neutralità sta nel METODO di incrocio, non nella singola testata.

Fonti statali e di parte (di OGNI lato): citate per attribuzione diretta alla fonte primaria, mai come fatto, mai via intermediari. Pari scetticismo verso tutte le parti. Non trattare le fonti occidentali come "neutrali" e quelle avversarie come "propaganda": entrambe sono orientate.

Distinguere TONO da FATTO: un quotidiano può pubblicare sia cronaca (peso fattuale) sia editoriali militanti (peso di opinione). Il fatto si conferma incrociando i due schieramenti opposti più un'agenzia; l'opinione serve a leggere il CLIMA.

## Regola di doppia verifica

Nessuna fonte stabilisce il fatto da sola, NEMMENO le agenzie di servizio: anche queste commettono errori grossolani. L'agenzia è il PRIMO INDIZIO del fatto, da confermare.

- FATTI INTERNAZIONALI: confermare con canali internazionali multipli e di baricentro opposto (es. Reuters/AP/AFP, BBC, CNN, Fox News, Al Jazeera), mai una sola.
- FRONTE INTERNO: confermare sulle due ali della stampa schierata (favorevole e critica al governo) e sui canali istituzionali competenti per materia. Il fatto è solido quando converge da: agenzia + due ali + fonte istituzionale.

Se la conferma incrociata non si ottiene: notizia NON confermata, si abbassa la confidenza; non si alza né si abbassa il punteggio sulla base di una fonte sola.

## Regola di copertura totale

TUTTE le fonti nominate in ciascun canale del profilo — principali e antenne deboli — vanno cercate a ogni rilevazione, senza scorciatoie. Se una non produce risultati: "Antenna [nome] non raggiunta — lacuna informativa". Un'analisi che salta fonti è incompleta e va dichiarato.

Minimo operativo: 2 ricerche per canale (lingua locale + inglese); almeno 3 per i canali di conflitto.

## Canale 9 — Rischi emergenti / cigni neri

Canale-rete per ciò che gli altri 8 non coprono. Aree: grandi potenze non coperte; minacce cyber a infrastrutture critiche; disastri naturali; epidemie; terrorismo e sicurezza interna; conflitti lontani che producono flussi migratori o instabilità. Fonti suggerite: ACLED, Crisis Group (CrisisWatch), CFR Global Conflict Tracker, CSIRT nazionale, ENISA, Europol, protezione civile, bollettini meteo, Bellingcat. NON dare punteggio 0-100: 3-5 segnali con livello BASSO / MODERATO / ELEVATO e una frase di motivazione.

## Limiti da dichiarare sempre

- Scala qualitativa, non misurata; ausilio di ragionamento, non intelligence formale.
- Legge bene i fenomeni socio-economici organizzati; resta debole su spontanei e cigni neri.
- Dieta informativa tendenzialmente sbilanciata verso fonti occidentali/inglesi: l'equilibrio va mantenuto attivamente.
- Previsioni a 1-3 mesi ad alto tasso di errore.
- Nessuna fonte singola fa fede.
- Per ogni canale: quali antenne deboli sono state cercate e quali non raggiunte.
