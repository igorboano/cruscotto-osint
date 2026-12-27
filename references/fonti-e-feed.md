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

## Letture dirette (almeno 1 articolo intero, ultime 48 ore)

1. TASS — posizione ufficiale russa
2. RIA Novosti — articoli dal feed, con lettura dal terminale
3. Meduza — dissenso russo
4. PressTV — posizione ufficiale iraniana; elenco del giorno su https://www.presstv.co.uk/Latest, con lettura dal terminale
5. Tasnim — linea dei Pasdaran
6. Ukrainska Pravda — critica interna ucraina; se l'articolo intero è rifiutato, usa titoli e orari del feed e dichiara "solo feed"
7. Asharq Al-Awsat — punto di vista saudita/Golfo
8. Haaretz — vedi sotto: solo estratti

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

Limite da dichiarare: il blocco iraniano resta il più debole (solo PressTV e singoli articoli Tasnim).

## Riga di checklist

```
FEED RSS: [n]/10 con copia recente — [fonte: orario copia, …]
LETTURE DIRETTE: TASS ✅/❌, RIA ✅/❌, Meduza ✅/❌, PressTV ✅/❌, Tasnim ✅/❌, Ukrainska Pravda ✅/⚠️ solo feed/❌, Asharq Al-Awsat ✅/❌, Haaretz (solo estratti)
```
