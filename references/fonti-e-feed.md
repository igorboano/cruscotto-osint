# Fonti dirette e feed RSS

Stato verificato il 23/12/2026 con uno strumento di lettura web da un ambiente cloud. I risultati possono cambiare: ricontrollali durante la configurazione guidata (passo 5) e aggiorna questo file se qualcosa smette di funzionare.

## Feed RSS da leggere per primi

| Blocco | Fonte | Feed | Stato al 23/12/2026 |
|---|---|---|---|
| Russia ufficiale | TASS (inglese) | https://tass.com/rss/v2.xml | ✅ |
| Russia ufficiale | TASS (russo) | https://tass.ru/rss/v2.xml | ✅ (non testato a fondo) |
| Russia dissenso | Meduza (inglese) | https://meduza.io/rss/en/all | ✅ copia con alcune ore di ritardo |
| Russia dissenso | Meduza (russo) | https://meduza.io/rss/all | ✅ |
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
2. RIA Novosti — se raggiungibile
3. Meduza — dissenso russo
4. PressTV (articoli su presstv.co.uk) — posizione ufficiale iraniana
5. Tasnim — linea dei Pasdaran
6. Ukrainska Pravda — critica interna ucraina
7. Asharq Al-Awsat — punto di vista saudita/Golfo
8. Haaretz — vedi sotto: solo estratti

Per ogni lettura: data, tesi principale, se conferma o contraddice le fonti occidentali sullo stesso elemento.

## Fonti NON leggibili in automatico (non aggirare: dichiarare)

| Fonte | Motivo (23/12/2026) | Come compensare |
|---|---|---|
| presstv.ir | regole robots.txt non raggiungibili | articoli su presstv.co.uk trovati via ricerca |
| tehrantimes.com, en.mehrnews.com | regole robots.txt non raggiungibili | estratti di ricerca; dichiarare la lacuna |
| haaretz.com | lettura automatica vietata da robots.txt | solo estratti di ricerca, dichiarati come tali |
| Google News RSS | lettura automatica vietata da robots.txt | nessuna |
| Telegram (anteprima web t.me/s/) | restituisce copie vecchie di mesi | non usare per la rilevazione quotidiana |
| GDELT DOC API | errore 429 (limite per IP, condiviso negli ambienti cloud) | archiviato; riprovare solo da un IP proprio |

Limite da dichiarare: il blocco iraniano resta il più debole (solo singoli articoli PressTV/Tasnim trovati via ricerca).

## Riga di checklist

```
FEED RSS: [n]/9 con copia recente — [fonte: orario copia, …]
LETTURE DIRETTE: TASS ✅/❌, RIA ✅/❌, Meduza ✅/❌, PressTV ✅/❌, Tasnim ✅/❌, Ukrainska Pravda ✅/❌, Asharq Al-Awsat ✅/❌, Haaretz (solo estratti)
```
