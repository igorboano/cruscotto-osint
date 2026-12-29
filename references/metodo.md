# Metodo v8 — regole generali

Valido per qualsiasi paese. I canali, le fonti e le ricerche specifiche stanno nel profilo del paese (es. `profilo-italia.md`).

Ordine di prevalenza: regole v8-1 → v8-6, poi regole v7, poi il resto di questo file.

## Perché esiste la v8

La v7 aveva etichette per affermazione, parte opposta, affermazioni fragili e revisore indipendente. Non bastava. In un caso reale l'analisi ha riportato l'identificazione di un missile abbattuto in un paese NATO (fonte: la polizia di quel paese) ma ha omesso che i controllori di volo del paese accusato avevano avvisato in anticipo (fonte: una testata locale nella lingua dell'accusato). Il revisore ha corretto molti dettagli senza accorgersene. Causa: autore, revisore e motore di ricerca condividono lo stesso orientamento verso le fonti occidentali, dovuto all'addestramento del modello e a motori di ricerca basati negli USA. Un controllo che verifica date e numeri conferma la cornice invece di metterla alla prova.

Questo bias non si può eliminare. La v8 lo riduce cambiando tre cose: **cosa entra** (fonti lette direttamente, nelle lingue locali), **in che ordine si scrive** (prima la versione della parte accusata) e **come si misura** (quota per blocco, test di simmetria, verifica settimanale). Il limite resta e va dichiarato.

---

## REGOLA v8-1 — Fonti che non passano dal motore di ricerca

Oltre ai feed della v7, si leggono direttamente (shell, se disponibile; altrimenti strumento di lettura web) i feed nelle lingue locali delle parti in conflitto elencati in `fonti-e-feed.md` (sezione "Feed v8-1"). Per i canali di conflitto si usano PRIMA delle ricerche web. Se un feed non risponde: si apre la pagina principale del sito e si cerca il link RSS (`rel="alternate" type="application/rss+xml"`); se non c'è o il dominio è bloccato, si dichiara "[fonte] non raggiunta — [motivo]". I blocchi del sito (403, anti-bot, robots) non si aggirano.

## REGOLA v8-2 — Ordine invertito nella stesura

Nei canali di conflitto ogni elemento si scrive in quest'ordine: (1) versione della parte accusata o del blocco non occidentale, con la sua fonte; (2) versione di chi accusa; (3) contrappeso occidentale; (4) etichetta. La narrativa occidentale non è la cornice, è il contrappeso. Non si apre un canale con la versione occidentale se esiste quella della parte opposta.

## REGOLA v8-3 — Quota per blocco, misurata a ogni rilevazione

Per i canali di conflitto si contano le fonti primarie (quella da cui viene ogni elemento etichettato) per blocco:
- **occidentale**: governi e forze armate di USA, UE, Regno Unito, NATO; media e agenzie con sede in quei paesi (Reuters, AP, AFP, BBC, CNN, Fox, FT, Bloomberg, WSJ, NYT…); think tank occidentali (ISW, IISS, CSIS…);
- **russo ufficiale**; **russo locale/critico** (es. Fontanka, Kommersant, RBC, Meduza, Moscow Times);
- **ucraino**; **iraniano**; **iraniano di opposizione**; **israeliano**; **arabo/Golfo**; **turco**; **altro**.

Se in un canale le fonti primarie OCCIDENTALI superano il 50% del totale, quel canale NON può salire e la confidenza è al massimo MEDIA. Il conteggio va nella checklist e nell'email.

## REGOLA v8-4 — Test di simmetria

Per ogni attribuzione ed etichetta che sposta un punteggio: "Se lo stesso fatto, con le stesse prove, fosse attribuito all'altra parte, che etichetta e che parole userei?". Se la risposta è diversa, si correggono etichetta o parole. Si controllano verbi ("dichiara" per una parte, "conferma" per l'altra), aggettivi, ordine delle notizie, a chi si concede il beneficio del dubbio.

## REGOLA v8-5 — Avvisi e collaborazione della parte accusata

Quando un evento di sicurezza viene attribuito a una parte, si riporta SEMPRE, accanto all'attribuzione, se quella parte ha avvisato, notificato o collaborato (preavvisi, avvisi del controllo del traffico aereo, notifiche diplomatiche o militari) e con quali parole; altrimenti "nessun avviso o collaborazione della parte accusata trovato". Per ogni attribuzione che diventa trigger o sposta un punteggio si fa almeno una ricerca nella lingua della parte accusata, sulle sue testate locali. Un dato letto solo dal titolo di un feed si scrive "(solo titolo del feed)" e non può essere FATTO.

## REGOLA v8-6 — Revisore avvocato della parte accusata e verifica settimanale

(a) A ogni rilevazione il revisore indipendente fa da avvocato della parte accusata o di quella più debole nell'analisi (vedi v7-4).
(b) Una volta a settimana un agente separato rilegge i report degli ultimi 7 giorni usando SOLO fonti non occidentali e conta: omissioni della versione della parte accusata, etichette asimmetriche, notizie non occidentali rilevanti assenti. Il risultato va nel log ("AUDIT SETTIMANALE [data]: omissioni n, asimmetrie n, notizie mancanti n — esempi") e nell'email di quel giorno. Serve a vedere se il bias cala nel tempo.
(c) Le segnalazioni dell'utente sono il controllo finale: ogni errore segnalato diventa una regola scritta.

---

# Regole v7 (in vigore, aggiornate)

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

AVVISI E COLLABORAZIONE DELLA PARTE ACCUSATA (dettagli in v8-5): quando un evento di sicurezza viene attribuito a una parte, si cerca e si riporta SEMPRE, accanto all'attribuzione, se quella parte ha avvisato, notificato o collaborato (preavvisi, avvisi del controllo del traffico aereo, notifiche diplomatiche o militari) e con quali parole; se non si trova nulla si scrive "nessun avviso o collaborazione della parte accusata trovato". Esempio: un missile abbattuto in un paese vicino viene identificato dalla polizia di quel paese, ma i controllori di volo del paese accusato avevano avvisato in anticipo di un "oggetto non identificato": l'avviso va riportato accanto all'identificazione, perché pesa sulla lettura dell'intenzionalità. Per ogni attribuzione che diventa trigger o sposta un punteggio si fa almeno una ricerca nella lingua della parte accusata, privilegiando le sue testate locali. Un dato letto solo dal titolo di un feed, senza aprire l'articolo, si scrive con la dicitura "(solo titolo del feed)" e non può essere etichettato FATTO.

## REGOLA v7-3 — Le 3 affermazioni più fragili

Ogni report contiene una sezione fissa, prima del riepilogo: "Le 3 affermazioni più fragili di oggi". Per ciascuna: cosa la regge (fonte primaria, tipo di prova), cosa la smentirebbe, quanto pesa sul punteggio.

## REGOLA v7-4 — Revisore indipendente, avvocato della parte accusata

Dopo la stesura, un agente separato (che non ha scritto l'analisi) esamina solo: le affermazioni che spostano un canale di 2+ punti rispetto alla rilevazione precedente, quelle che diventano trigger delle prossime 72 ore, le attribuzioni di responsabilità su eventi di sicurezza. Massimo 7 affermazioni.

Il revisore non controlla solo date e numeri: fa da AVVOCATO DELLA PARTE ACCUSATA, o di quella il cui punto di vista nell'analisi è più debole. Perché: autore e revisore usano lo stesso motore di ricerca e lo stesso orientamento, quindi un controllo che verifica solo date e numeri conferma la cornice invece di metterla alla prova. Per questo il revisore:
1. per ogni attribuzione fa almeno 2 ricerche nella lingua della parte accusata, privilegiando le sue testate locali e ufficiali, e scrive la VERSIONE DELLA PARTE ACCUSATA (smentita, spiegazione alternativa, avvisi dati in anticipo, collaborazione, silenzio);
2. non può scrivere "posizione non trovata" senza aver fatto quelle ricerche; in quel caso elenca le query e la lingua;
3. segnala dove l'analisi ha adottato la cornice di un solo blocco (parole, ordine delle notizie, omissioni), anche se date e numeri sono corretti;
4. poi, per ogni elemento: etichetta, fonte primaria, cosa la smentirebbe; infine le 3 più fragili. Le sue correzioni si applicano PRIMA di scrivere il log e inviare l'email; nel report si dichiara cosa ha corretto. Se il revisore non è disponibile, lo si dichiara come limite.

## REGOLA v7-5 — Formato del report

Email HTML con due grafici inline: (a) barre orizzontali della posizione per canale sulle 4 fasce colorate, con tacca della rilevazione precedente; (b) andamento di composito e dei due canali più sensibili del profilo nel mese, dal log. Poi: tabella punteggi con delta, affermazioni fragili, canali in prosa breve con etichette colorate, date sentinella, limiti e checklist, stato di log e storico. Il composito è la media semplice dei canali 1-8 (pesi non definiti). Dettagli in `formato-report.md`.

## REGOLA v7-6 — Lettura diretta delle fonti non occidentali e critiche

Gli estratti di un motore di ricerca (spesso basato negli USA) sottorappresentano le fonti non occidentali e restituiscono spesso articoli dell'anno precedente. A ogni rilevazione:

- si leggono PRIMA i feed RSS elencati in `fonti-e-feed.md`;
- si legge PER INTERO almeno 1 articolo delle ultime 48 ore per ogni fonte della lista "Letture dirette";
- REGOLA 48 ORE: lo strumento di lettura può restituire una copia salvata con ritardo; si annota l'orario della copia e si scarta ciò che ha più di 48 ore;
- le fonti non leggibili in automatico (robots, paywall, blocchi) NON si aggirano: si dichiarano con il motivo;
- si leggono per intero anche almeno 2 articoli dai feed v8-1 (uno della parte accusata nel canale 6, uno nel canale 7), se raggiungibili;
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

- Confidenza ALTA = due o più campane forti convergono (e, nei canali di conflitto, quota occidentale non oltre il 50%, v8-3).
- Confidenza MEDIA = campane discordi, o una debole.
- Confidenza BASSA = una sola voce disponibile, stima provvisoria.

## Simmetria delle fonti

Nessuna fonte è neutrale: ognuna va etichettata per inclinazione. La neutralità sta nel METODO di incrocio, non nella singola testata.

Fonti statali e di parte (di OGNI lato): citate per attribuzione diretta alla fonte primaria, mai come fatto, mai via intermediari. Pari scetticismo verso tutte le parti. Non trattare le fonti occidentali come "neutrali" e quelle avversarie come "propaganda": entrambe sono orientate (test di simmetria, v8-4).

Distinguere TONO da FATTO: un quotidiano può pubblicare sia cronaca (peso fattuale) sia editoriali militanti (peso di opinione). Il fatto si conferma incrociando i due schieramenti opposti più un'agenzia; l'opinione serve a leggere il CLIMA.

## Regola di doppia verifica

Nessuna fonte stabilisce il fatto da sola, NEMMENO le agenzie di servizio: anche queste commettono errori grossolani. L'agenzia è il PRIMO INDIZIO del fatto, da confermare.

- FATTI INTERNAZIONALI: confermare con canali internazionali multipli e di baricentro opposto (es. Reuters/AP/AFP, BBC, CNN, Fox News, Al Jazeera), mai una sola.
- FRONTE INTERNO: confermare sulle due ali della stampa schierata (favorevole e critica al governo) e sui canali istituzionali competenti per materia. Il fatto è solido quando converge da: agenzia + due ali + fonte istituzionale.

Se la conferma incrociata non si ottiene: notizia NON confermata, si abbassa la confidenza; non si alza né si abbassa il punteggio sulla base di una fonte sola.

## Regola di copertura totale

TUTTE le fonti nominate in ciascun canale del profilo — principali e antenne deboli — vanno cercate a ogni rilevazione, senza scorciatoie. Se una non produce risultati: "Antenna [nome] non raggiunta — lacuna informativa". Un'analisi che salta fonti è incompleta e va dichiarato.

Minimo operativo: 2 ricerche per canale (lingua locale + inglese); almeno 3 per i canali di conflitto, di cui almeno una nella lingua di ciascuna parte, più una nella lingua della parte accusata per ogni attribuzione (v8-5).

## Canale 9 — Rischi emergenti / cigni neri

Canale-rete per ciò che gli altri 8 non coprono. Aree: grandi potenze non coperte; minacce cyber a infrastrutture critiche; disastri naturali; epidemie; terrorismo e sicurezza interna; conflitti lontani che producono flussi migratori o instabilità. Fonti suggerite: ACLED, Crisis Group (CrisisWatch), CFR Global Conflict Tracker, CSIRT nazionale, ENISA, Europol, protezione civile, bollettini meteo, Bellingcat. NON dare punteggio 0-100: 3-5 segnali con livello BASSO / MODERATO / ELEVATO e una frase di motivazione.

## Limiti da dichiarare sempre

- Scala qualitativa, non misurata; ausilio di ragionamento, non intelligence formale.
- Legge bene i fenomeni socio-economici organizzati; resta debole su spontanei e cigni neri.
- Dieta informativa tendenzialmente sbilanciata verso fonti occidentali/inglesi: l'equilibrio va mantenuto attivamente. Motore di ricerca, autore e revisore condividono lo stesso orientamento: le regole v8 lo riducono e lo misurano, non lo eliminano.
- Attribuzioni senza versione della parte accusata: quante e quali.
- Quota per blocco dei canali di conflitto e feed v8-1 non raggiunti.
- Previsioni a 1-3 mesi ad alto tasso di errore.
- Nessuna fonte singola fa fede.
- Per ogni canale: quali antenne deboli sono state cercate e quali non raggiunte.
