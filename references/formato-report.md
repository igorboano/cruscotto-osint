# Formato di report, log ed email

## Riga di log

Una riga per rilevazione, poi un blocco di note:

```
=== RILEVAZIONE 2026-12-23 (metodo v7) ===

2026-12-23 | 28 | 40 | 48 | 21 | 48 | 49 | 73 | 54 | 45
[composito = media semplice canali 1-8 (45,1)]

Confidenza: c1=ALTA, c2=MEDIA, …
Tendenza: c1=salita, c2=stabile, …
Note: fatti principali con etichette; correzioni del revisore; LACUNE: …
LETTURE DIRETTE: TASS ✅, RIA ❌ (motivo), …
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
  "sottotitolo": "Mercoledì 23 dicembre 2026 · metodo v7 · revisore opus",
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
  "revisore": ["Correzione 1", "Correzione 2"],
  "voci_dirette": ["TASS (23/12): tesi del giorno…"],
  "canali": [
    {"titolo": "1 — Carburante / caro-vita",
     "testo": "Prezzo medio self 1,866 [FATTO]; stima consumatori [DICHIARATO DA Codacons]; cifra X [NON CONFERMATO].",
     "posizione": "28 | ALTA | in salita"}
  ],
  "riepilogo": "**Sotto pressione:** … **Trigger 24-72 ore:** …",
  "sentinelle": ["**24/12:** …"],
  "checklist": ["c.1 ✅ … ⚠️ …", "FEED RSS: 7/9 …", "LETTURE DIRETTE: …"],
  "stato": ["LOG: confermato", "STORICO: confermato", "RICERCHE COMPLETATE: 32/32",
            "FEED RSS: 7/9", "LETTURE DIRETTE: 6/8", "FONTI NON RAGGIUNTE: …",
            "REVISORE: modello opus · token · strumenti · secondi · correzioni"]
}
```

Marcatori nel testo: `[FATTO]` (verde), `[DICHIARATO DA chi]` (arancio), `[NON CONFERMATO]` (rosso), `**grassetto**`. Il resto viene sanificato.

Allegati: `grafico_canali.png` e `grafico_mese.png` come immagini inline, in quest'ordine (`cid:att0`, `cid:att1`). Se il connettore email non supporta immagini inline, allegali normalmente e imposta `"grafici": false` nel JSON.

Colori: fasce VERDE `#e8f5ea`, GIALLO `#fdf5dc`, ROSSO `#fde6dc`, NERO `#f3dada`; barre e composito `#257de0`; canali sensibili `#f47230` e `#00b894`; etichette FATTO `#0aac23`, DICHIARATO `#f2a600`, NON CONFERMATO `#dc3c3d`.
