# Fonti dirette e feed RSS

Stato verificato il 23/12/2026 con uno strumento di lettura web da un ambiente cloud. I risultati possono cambiare: ricontrollali durante la configurazione guidata (passo 5) e aggiorna questo file se qualcosa smette di funzionare.

## Feed RSS da leggere per primi

| Blocco | Fonte | Feed | Stato al 23/12/2026 |
|---|---|---|---|
| Russia ufficiale | TASS (inglese) | https://tass.com/rss/v2.xml | ✅ |
| Russia ufficiale | TASS (russo) | https://tass.ru/rss/v2.xml | ✅ (non testato a fondo) |
| Russia dissenso | Meduza (inglese) | https://meduza.io/rss/en/all | ✅ copia con alcune ore di ritardo |
| Russia dissenso | Meduza (russo) | https://meduza.io/rss/all | ✅ |
| Russia ufficiale | RIA Novosti (russo) | https://ria.ru/export/rss2/archive/index.xml | ✅ con lettura dal terminale (27/12/2026) |
| Ucraina critica | Ukrainska Pravda (inglese) | https://www.pravda.com.ua/eng/rss/view_news/ | ✅ in tempo reale |
| Ucraina | Kyiv Independent | https://kyivindependent.com/news-archive/rss/ | ✅ in tempo reale |
| Non occidentale | Al Jazeera (inglese) | https://www.aljazeera.com/xml/rss/all.xml | ✅ |
| Golfo | Asharq Al-Awsat (arabo) | https://aawsat.com/feed | ✅ |
| Turchia | Anadolu (arabo) | https://www.aa.com.tr/ar/rss/default?cat=live | ⚠️ copia vecchia di giorni: usare solo se recente |

Regole:
- Chiedi i titoli delle ultime 24-36 ore con data/ora; traduci quelli in arabo o russo.
- Se lo strumento restituisce una copia salvata, annota l'orario di recupero. Scarta le copie più vecchie di 48 ore.
- Molti strumenti di lettura accettano solo indirizzi già comparsi nella conversazione: per questo gli indirizzi sono scritti per esteso qui.

## Feed v8-1 — lingue locali delle parti in conflitto

Da leggere con la shell (`curl -sL -m 30 URL`) o, in mancanza, con lo strumento di lettura web. Esito verificato il 28/12/2026 da un ambiente cloud, con i domini consentiti:

| Blocco | Fonte | Feed | Esito al 28/12/2026 |
|---|---|---|---|
| Russia locale | Fontanka (San Pietroburgo, russo) | https://www.fontanka.ru/rss-feeds/rss.xml | ✅ |
| Russia economica | Kommersant (russo) | https://www.kommersant.ru/RSS/news.xml | ✅ |
| Russia economica | RBC (russo) | https://rssexport.rbc.ru/rbcnews/news/30/full.rss | ✅ |
| Qatar | Al Jazeera in arabo | https://www.aljazeera.net/aljazeerarss/a7c186be-1baa-4bd4-9d80-a84db769f779/73d0e1b4-532f-45ef-b135-bfdff8b8cab9 | ✅ |
| Israele | Ynet (ebraico) | https://www.ynet.co.il/Integration/StoryRss2.xml | ✅ |
| Iran ufficiale | IRNA | https://www.irna.ir/rss | ❌ il sito non risponde ai collegamenti dall'estero (anche lo strumento web fallisce) |
| Iran ufficiale | Mehr News | https://www.mehrnews.com/rss | ❌ come IRNA |
| Libano / asse | Al Mayadeen (arabo) | https://www.almayadeen.net/rss | ❌ controllo anti-bot: non aggirare |
| Israele | Times of Israel | https://www.timesofisrael.com/feed/ | ❌ controllo anti-bot e robots: non aggirare |
| Ucraina, opposizione | Strana | https://strana.today/ | ⚠️ sito raggiungibile, feed RSS non trovato |

Per le fonti ❌/⚠️: una sola prova per rilevazione (procedura di riserva: pagina principale → link `rel="alternate" type="application/rss+xml"`), poi dichiararle. Il blocco iraniano resta affidato a PressTV e Tasnim.

Domini da consentire, se l'ambiente li blocca: le impostazioni di rete accettano solo il nome esatto, quindi per ogni sito servono sia la forma senza `www.` sia quella con `www.`: `fontanka.ru`, `www.fontanka.ru`, `kommersant.ru`, `www.kommersant.ru`, `rbc.ru`, `rssexport.rbc.ru`, `irna.ir`, `www.irna.ir`, `mehrnews.com`, `www.mehrnews.com`, `almayadeen.net`, `www.almayadeen.net`, `aljazeera.net`, `www.aljazeera.net`, `ynet.co.il`, `www.ynet.co.il`, `timesofisrael.com`, `www.timesofisrael.com`, `strana.today`. Nell'app Claude li imposta l'utente.

Uso: per i canali di conflitto queste notizie si leggono PRIMA delle ricerche web e servono soprattutto per la versione della parte accusata (v8-5) e per la quota per blocco (v8-3). Traduci i titoli in italiano.

## Letture dirette (almeno 1 articolo intero, ultime 48 ore)

1. TASS — posizione ufficiale russa
2. RIA Novosti — articoli dal feed, con lettura dal terminale
3. Meduza — dissenso russo
4. PressTV — posizione ufficiale iraniana; elenco del giorno su https://www.presstv.co.uk/Latest, con lettura dal terminale
5. Tasnim — linea dei Pasdaran
6. Ukrainska Pravda — critica interna ucraina; se l'articolo intero è rifiutato, usa titoli e orari del feed e dichiara "solo feed"
7. Asharq Al-Awsat — punto di vista saudita/Golfo
8. Haaretz — vedi sotto: solo estratti
9-10. Almeno 2 articoli dai feed v8-1: uno della parte accusata nel canale Russia/Ucraina, uno nel canale Medio Oriente

Per ogni lettura: data, tesi principale, se conferma o contraddice le fonti occidentali sullo stesso elemento.

## Lettura dal terminale (se l'ambiente ha una shell)

Lo strumento di lettura web può restituire copie vecchie o non aprire alcune fonti. Se l'ambiente ha una shell e la sua rete raggiunge questi domini, leggili con una richiesta semplice (es. `curl -sL -m 30 URL`):

| Fonte | Cosa leggere | Esito il 27/12/2026, da ambiente cloud |
|---|---|---|
| RIA Novosti | feed sopra, poi gli articoli | ✅ feed e articolo intero |
| PressTV | https://www.presstv.co.uk/Latest, poi gli articoli | ✅ elenco e articolo intero |
| Al Jazeera | feed sopra | ✅ feed; articoli non provati |
| Ministero dell'Interno (sbarchi) | https://www.interno.gov.it/it/stampa-e-comunicazione/dati-e-statistiche/sbarchi-e-accoglienza-dei-migranti-tutti-i-dati, poi il PDF del cruscotto più recente collegato alla pagina (`pdftotext -layout`) | ✅ PDF letto |
| Ukrainska Pravda | feed sopra | ⚠️ feed sì, articolo intero rifiutato (403) |
| TASS | — | ❌ 403: usare lo strumento di lettura web |

Domini da consentire nelle impostazioni di rete, se l'ambiente li blocca: `ria.ru`, `www.presstv.co.uk`, `www.aljazeera.com`, `www.interno.gov.it`, `www.pravda.com.ua`. Nell'app Claude li imposta l'utente; Claude non può farlo da solo.

Regole:
- Se il dominio non è consentito o la lettura fallisce, torna allo strumento di lettura web e annota l'esito.
- Se è il sito a rifiutare (403, controllo anti-bot, robots.txt), non insistere e non cambiare browser o identità per passare: dichiaralo in checklist.

## Fonti NON leggibili in automatico (non aggirare: dichiarare)

| Fonte | Motivo (23/12/2026) | Come compensare |
|---|---|---|
| presstv.ir | regole robots.txt non raggiungibili | presstv.co.uk (vedi "Lettura dal terminale") |
| tehrantimes.com, en.mehrnews.com | regole robots.txt non raggiungibili | estratti di ricerca; dichiarare la lacuna |
| haaretz.com | lettura automatica vietata da robots.txt | solo estratti di ricerca, dichiarati come tali |
| Google News RSS | lettura automatica vietata da robots.txt | nessuna |
| Telegram (anteprima web t.me/s/) | restituisce copie vecchie di mesi | non usare per la rilevazione quotidiana |
| GDELT DOC API | errore 429 (limite per IP, condiviso negli ambienti cloud) | archiviato; riprovare solo da un IP proprio |

Limite da dichiarare: il blocco iraniano resta il più debole (solo PressTV e Tasnim: IRNA e Mehr non rispondono dall'estero).

## Riga di checklist

```
FEED RSS: [n]/20 con copia recente — [fonte: orario copia, …]; domini non consentiti: […]
LETTURE DIRETTE: TASS ✅/❌, RIA ✅/❌, Meduza ✅/❌, PressTV ✅/❌, Tasnim ✅/❌, Ukrainska Pravda ✅/⚠️ solo feed/❌, Asharq Al-Awsat ✅/❌, Haaretz (solo estratti), v8-1 russo ✅/❌, v8-1 persiano/arabo ✅/❌
QUOTA BLOCCHI: c6 occidentale n/tot (russo n, ucraino n, altri n) | c7 occidentale n/tot (iraniano n, israeliano n, arabo n, altri n) — soglia 50% ✅/❌
ATTRIBUZIONI SENZA VERSIONE DELLA PARTE ACCUSATA: n su totale
TEST DI SIMMETRIA: n etichette corrette
```
