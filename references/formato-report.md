# Formato di report, log ed email

## Riga di log

Una riga per rilevazione, poi un blocco di note:

```
=== RILEVAZIONE 2026-12-23 (metodo v8) ===

2026-12-23 | 28 | 40 | 48 | 21 | 48 | 49 | 73 | 54 | 45
[composito = media semplice canali 1-8 (45,1)]

Confidenza: c1=ALTA, c2=MEDIA, …
Tendenza: c1=salita, c2=stabile, …
Note: fatti principali con etichette; correzioni del revisore; LACUNE: …
LETTURE DIRETTE: TASS ✅, RIA ❌ (motivo), …
QUOTA BLOCCHI: c6 occidentale 4/11 (russo 3, ucraino 3, altri 1) | c7 occidentale 5/12 (iraniano 3, israeliano 2, arabo 2) — soglia 50% ✅
ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA: 1 su 4
AUDIT SETTIMANALE (solo il giorno previsto): omissioni n, asimmetrie n, notizie mancanti n — esempi
REVISORE: modello opus | token 206692 | strumenti 26 | durata 82 s | correzioni 8
```

In testa al log tieni una riga delle date sentinella che si aggiorna a ogni rilevazione:

```
[aggiornate al 2026-12-23] 24/12 …; 28/12 …; 29/12 …
```

`scripts/grafici.py` riconosce qualsiasi riga `AAAA-MM-GG | n | n | n | n | n | n | n | n` (8 canali; il composito, se presente, viene ignorato e ricalcolato).

## Storico

Un documento per rilevazione, `Rilevazione_AAAA-MM-GG`, con l'analisi completa: canali, affermazioni fragili, riepilogo, confronto, date sentinella, limiti e checklist, correzioni del revisore.

## Email

Oggetto: `Cruscotto rischio [data]`. Corpo HTML generato da `scripts/email_html.py` a partire da un JSON:

```json
{
  "data": "2026-12-23",
  "titolo": "Cruscotto rischio OSINT",
  "sottotitolo": "Mercoledì 23 dicembre 2026 · metodo v8 · revisore sonnet",
  "avviso": "",
  "kpi": [
    {"titolo": "Composito", "valore": "45", "sotto": "45,1 · ieri 45,5", "colore": "#257de0"},
    {"titolo": "Canale più caldo", "valore": "73", "sotto": "7 Hormuz · ROSSO", "colore": "#f47230"},
    {"titolo": "Trigger più vicino", "valore": "24/12", "sotto": "tregua RU-UA", "colore": "#dc3c3d"}
  ],
  "punteggi": [
    {"canale": "1 Carburante/caro-vita", "prec": 28, "oggi": 28, "nota": "pompa giù, Brent su"}
  ],
  "composito": {"prec": 45.5, "oggi": 45.1},
  "fragili": ["**Affermazione.** Cosa la regge… Cosa la smentirebbe… Peso…"],
  "revisore": ["Correzione 1", "Versione della parte accusata: …"],
  "voci_dirette": ["TASS (23/12): tesi del giorno…"],
  "quota": ["QUOTA BLOCCHI: c6 occidentale 4/11 …", "ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA: 1 su 4", "TEST DI SIMMETRIA: 2 etichette corrette"],
  "audit": [],
  "canali": [
    {"titolo": "1 — Carburante / caro-vita",
     "testo": "Prezzo medio self 1,866 [FATTO]; stima consumatori [DICHIARATO DA Codacons]; cifra X [NON CONFERMATO].",
     "posizione": "28 | ALTA | in salita"}
  ],
  "riepilogo": "**Sotto pressione:** … **Trigger 24-72 ore:** …",
  "sentinelle": ["**24/12:** …"],
  "checklist": ["c.1 ✅ … ⚠️ …", "FEED RSS: 8/10 …", "LETTURE DIRETTE: …"],
  "stato": ["LOG: confermato", "STORICO: confermato", "RICERCHE COMPLETATE: 33/33",
            "FEED RSS: 16/20", "LETTURE DIRETTE: 8/10", "FONTI NON RAGGIUNTE: …",
            "ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA: 1 su 4",
            "REVISORE: modello opus · token · strumenti · secondi · correzioni"]
}
```

Marcatori nel testo: `[FATTO]` (verde), `[DICHIARATO DA chi]` (arancio), `[NON CONFERMATO]` (rosso), `**grassetto**`. Il resto viene sanificato.

Allegati: `grafico_canali.png` e `grafico_mese.png` come immagini inline, in quest'ordine (`cid:att0`, `cid:att1`). Se il connettore email non supporta immagini inline, allegali normalmente e imposta `"grafici": false` nel JSON.

### Parole che bloccano l'invio

Alcuni filtri di privacy (per esempio un plugin che protegge l'indirizzo dell'account) bloccano l'invio se nel corpo trovano parole che sembrano l'identità di un client, vicino all'indirizzo del destinatario. Nel cruscotto il caso tipico è la sigla di due lettere dell'Ucraina seguita da due punti (es. "Stato maggiore" + sigla + ":"): il filtro la legge come un identificativo di client.

- Scrivi sempre "Ucraina" o "ucraino" per esteso, anche nelle etichette (`[DICHIARATO DA Stato maggiore ucraino]`). Le forme con trattino come "RU-UA" seguite da uno spazio non creano problemi.
- `scripts/email_html.py` sostituisce comunque la sigla seguita da ":" o "=" e segnala su stderr altri schemi sospetti (user agent, `identity=`, `mailto=`, intestazioni tipo "From:"): riformulali prima di inviare.
- Se l'invio viene bloccato lo stesso, non cercare di aggirare il filtro: crea una bozza senza destinatario (senza allegati) e segnalalo all'utente.

Colori: fasce VERDE `#e8f5ea`, GIALLO `#fdf5dc`, ROSSO `#fde6dc`, NERO `#f3dada`; barre e composito `#257de0`; canali sensibili `#f47230` e `#00b894`; etichette FATTO `#0aac23`, DICHIARATO `#f2a600`, NON CONFERMATO `#dc3c3d`.
