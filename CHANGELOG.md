# Changelog

Versioni pubblicate di `cruscotto-osint`. Ogni aggiornamento è una nuova versione completa (numerazione `MAGGIORE.MINORE.CORREZIONE`): maggiore = cambia il metodo, minore = nuove funzioni o fonti, correzione = sistemazioni.

## v2.0.0 — 28 dicembre 2026 — Metodo v8

Motivo: autore, revisore e motore di ricerca condividevano lo stesso orientamento verso le fonti occidentali; i controlli della v7 verificavano date e numeri ma non la cornice. Il bias non si elimina: la v8 lo riduce e lo misura.

- **Metodo v8** (`references/metodo.md`): sei regole nuove che prevalgono sulle v7.
  - v8-1 fonti nelle lingue locali delle parti in conflitto, lette direttamente;
  - v8-2 ordine invertito nella stesura dei canali di conflitto (prima la versione della parte accusata);
  - v8-3 quota per blocco: oltre il 50% di fonti primarie occidentali un canale di conflitto non può salire e la confidenza è al massimo MEDIA;
  - v8-4 test di simmetria sulle etichette;
  - v8-5 avvisi e collaborazione della parte accusata sempre accanto alle attribuzioni; ricerca nella sua lingua; un dato letto solo nel titolo di un feed non è mai FATTO;
  - v8-6 revisore come avvocato della parte accusata e verifica settimanale del bias.
- **Fonti** (`references/fonti-e-feed.md`): 10 feed nuovi con esito verificato il 28/12/2026 (funzionano Fontanka, Kommersant, RBC, Al Jazeera in arabo, Ynet; non raggiungibili IRNA, Mehr, Al Mayadeen, Times of Israel, Strana); nota sui domini da consentire con e senza `www.`.
- **Profilo Italia**: ricerche 17, 22 e 24 in russo, persiano e arabo; nuove fonti nei canali 6 e 7.
- **Report**: righe QUOTA BLOCCHI, ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA, TEST DI SIMMETRIA, AUDIT SETTIMANALE; `scripts/email_html.py` aggiunge i box "Quota per blocco e simmetria" e "Audit settimanale del bias".
- **Configurazione**: nuovo campo `audit.giorno`; revisore predefinito `sonnet`.

## v1.1.0 — 25 dicembre 2026

- Licenza da MIT a PolyForm Noncommercial 1.0.0.
- Letture dal terminale (RIA, PressTV, Viminale) e ricerca obbligatoria delle rivendicazioni.
- Sigla dell'Ucraina per esteso nelle email per evitare il blocco dei filtri privacy.
