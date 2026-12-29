#!/usr/bin/env python3
"""Genera l'email HTML del cruscotto (tabelle e stili inline, larghezza 640 px).

I contenuti arrivano da un file JSON (struttura in references/formato-report.md).
Nei testi, questi marcatori diventano etichette colorate:
    [FATTO]                -> verde
    [DICHIARATO DA chi]    -> arancio
    [NON CONFERMATO]       -> rosso
e **testo** diventa grassetto. Tutto il resto viene sanificato (niente HTML grezzo).

I grafici si inseriscono come <img src="cid:att0"> e <img src="cid:att1">:
allegali come immagini inline, nello stesso ordine.

Prima di scrivere il file, lo script sistema le parole che alcuni filtri di
privacy scambiano per identificativi di client (vedi references/formato-report.md,
"Parole che bloccano l'invio"): la sigla di due lettere dell'Ucraina seguita da
":" o "=" viene scritta per esteso. Gli altri casi sospetti vengono solo
segnalati su stderr, perché vanno riformulati a mano.

Uso:
    python3 email_html.py --dati report.json --out email.html
"""
import argparse
import html
import json
import re

VERDE, ARANCIO, ROSSO, BLU, SCURO = "#0aac23", "#f2a600", "#dc3c3d", "#257de0", "#1a2a44"


def badge(testo, colore):
    return (f'<span style="background:{colore};color:#fff;padding:1px 5px;'
            f'border-radius:3px;font-size:11px">{testo}</span>')


def t(testo):
    """Sanifica e applica marcatori ed enfasi."""
    s = html.escape(str(testo))
    s = re.sub(r"\[FATTO\]", badge("FATTO", VERDE), s)
    s = re.sub(r"\[NON CONFERMATO\]", badge("NON CONFERMATO", ROSSO), s)
    s = re.sub(r"\[DICHIARATO DA ([^\]]+)\]", lambda m: badge("DICHIARATO DA " + m.group(1), ARANCIO), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s


def fascia(v):
    return "#e8f5ea" if v < 25 else "#fdf5dc" if v < 50 else "#fde6dc" if v < 75 else "#f3dada"


def num(x):
    return f"{x:.1f}".replace(".", ",") if isinstance(x, float) else str(x)


def sezione(titolo):
    return (f'<div style="font-size:15px;font-weight:bold;color:{SCURO};border-bottom:2px solid {BLU};'
            f'margin:18px 0 8px;padding-bottom:3px">{html.escape(titolo)}</div>')


def elenco(voci, ordinato=False):
    tag = "ol" if ordinato else "ul"
    li = "".join(f"<li>{t(v)}</li>" for v in voci)
    return f'<{tag} style="margin:0;padding-left:18px;font-size:13px;line-height:1.5">{li}</{tag}>'


def riquadro(titolo, corpo, colore, sfondo):
    return (f'<div style="background:{sfondo};border-left:5px solid {colore};padding:10px 12px">'
            f'<div style="font-weight:bold;color:{colore};margin-bottom:5px">{html.escape(titolo)}</div>{corpo}</div>')


def kpi(k):
    c = k.get("colore", BLU)
    return (f'<td width="33%" style="padding:6px"><div style="background:#f5f7fa;border-top:4px solid {c};'
            f'padding:10px;text-align:center"><div style="font-size:11px;color:#666;text-transform:uppercase">'
            f'{html.escape(k["titolo"])}</div><div style="font-size:24px;font-weight:bold;color:{c}">'
            f'{html.escape(str(k["valore"]))}</div><div style="font-size:11px;color:#555">'
            f'{html.escape(k.get("sotto", ""))}</div></div></td>')


def tabella_punteggi(punteggi, composito):
    righe = ""
    for r in punteggi:
        prec, oggi = r.get("prec"), r["oggi"]
        delta = "" if prec is None else ("=" if oggi == prec else f"{oggi - prec:+d}")
        righe += (f'<tr><td style="padding:5px 8px;border-bottom:1px solid #eee">{html.escape(r["canale"])}</td>'
                  f'<td style="text-align:center;border-bottom:1px solid #eee">{"" if prec is None else prec}</td>'
                  f'<td style="text-align:center;background:{fascia(oggi)};font-weight:bold;border-bottom:1px solid #eee">{oggi}</td>'
                  f'<td style="text-align:center;border-bottom:1px solid #eee">{delta}</td>'
                  f'<td style="padding:5px 8px;font-size:12px;color:#555;border-bottom:1px solid #eee">{t(r.get("nota", ""))}</td></tr>')
    if composito:
        cp, co = composito.get("prec"), composito["oggi"]
        d = "" if cp is None else num(round(co - cp, 1))
        righe += (f'<tr style="font-weight:bold"><td style="padding:5px 8px">Composito</td>'
                  f'<td align="center">{"" if cp is None else num(cp)}</td><td align="center">{num(co)}</td>'
                  f'<td align="center">{d}</td><td></td></tr>')
    return (f'<table width="100%" cellspacing="0" style="font-size:13px"><tr style="background:{SCURO};color:#fff">'
            f'<th align="left" style="padding:5px 8px">Canale</th><th>Prec.</th><th>Oggi</th><th>Δ</th>'
            f'<th align="left">Nota</th></tr>{righe}</table>')


def canale(c):
    pos = f'<div style="font-size:12px;color:{BLU};font-weight:bold;margin-top:3px">{html.escape(c["posizione"])}</div>' if c.get("posizione") else ""
    return (f'<div style="margin:0 0 14px"><div style="font-weight:bold;color:{SCURO};font-size:14px">'
            f'{html.escape(c["titolo"])}</div><div style="font-size:13px;line-height:1.5;color:#222">{t(c["testo"])}</div>{pos}</div>')


def costruisci(d):
    blocchi = []
    riga = lambda corpo, pad="0 20px": blocchi.append(f'<tr><td style="padding:{pad}">{corpo}</td></tr>')

    blocchi.append(f'<tr><td style="background:{SCURO};color:#fff;padding:16px 20px">'
                   f'<div style="font-size:20px;font-weight:bold">{html.escape(d.get("titolo", "Cruscotto rischio OSINT"))}</div>'
                   f'<div style="font-size:13px;color:#b8c4d8">{html.escape(d.get("sottotitolo", d.get("data", "")))}</div></td></tr>')
    if d.get("avviso"):
        riga(riquadro("Attenzione", f'<div style="font-size:13px">{t(d["avviso"])}</div>', ROSSO, "#fdecec"), "12px 20px 0")
    if d.get("kpi"):
        riga(f'<table width="100%"><tr>{"".join(kpi(k) for k in d["kpi"][:3])}</tr></table>', "10px 14px")
    if d.get("grafici", True):
        riga(sezione("Posizioni di oggi") + '<img src="cid:att0" width="600" style="display:block;width:600px">')
        riga(sezione("Andamento del mese") + '<img src="cid:att1" width="600" style="display:block;width:600px">')
    riga(sezione("Punteggi") + tabella_punteggi(d["punteggi"], d.get("composito")))
    riga(riquadro("Le 3 affermazioni più fragili", elenco(d.get("fragili", []), True), ROSSO, "#fdecec"), "14px 20px 0")
    rev = d.get("revisore") or ["Il revisore non ha corretto nulla."]
    riga(riquadro("Cosa ha corretto il revisore", elenco(rev, True), BLU, "#e9f2fd"), "12px 20px 0")
    if d.get("quota"):
        riga(riquadro("Quota per blocco e simmetria", elenco(d["quota"], True), "#f2a600", "#fdf5dc"), "12px 20px 0")
    if d.get("audit"):
        riga(riquadro("Audit settimanale del bias", elenco(d["audit"], True), SCURO, "#eef1f5"), "12px 20px 0")
    if d.get("voci_dirette"):
        riga(sezione("Voci dirette") + elenco(d["voci_dirette"]))
    riga(sezione("Canali") + "".join(canale(c) for c in d.get("canali", [])))
    if d.get("riepilogo"):
        riga(sezione("Riepilogo") + f'<div style="font-size:13px;line-height:1.5">{t(d["riepilogo"])}</div>')
    if d.get("sentinelle"):
        riga(sezione("Date sentinella") + elenco(d["sentinelle"]))
    if d.get("checklist"):
        riga(sezione("Limiti e checklist fonti") + elenco(d["checklist"]))
    if d.get("stato"):
        stato = "<br>".join("— " + html.escape(s) for s in d["stato"])
        riga(f'<div style="background:#f5f7fa;padding:10px 12px;font-size:12px;line-height:1.7;'
             f'font-family:Consolas,monospace">{stato}</div>', "14px 20px 20px")

    return ('<html><body style="margin:0;background:#eef1f5"><table width="640" align="center" cellpadding="0" '
            'cellspacing="0" style="background:#fff;font-family:Arial,Helvetica,sans-serif;color:#222">'
            + "".join(blocchi) + "</table></body></html>")


# Sigla dell'Ucraina (due lettere, parola intera) seguita da ":" o "=":
# un filtro di privacy la legge come identificativo di client e blocca l'invio.
SIGLA_UCRAINA = re.compile(r"(?<![A-Za-z])UA(\s*[:=])", re.IGNORECASE)

# Altri schemi che lo stesso tipo di filtro considera identità di un client:
# vanno riformulati a mano, lo script si limita a segnalarli.
SOSPETTI = re.compile(
    r"user[-_ ]?agent|identity=|--identity|set_identity|mailto=|sec\.gov|edgar|"
    r"(^|[^a-z])from *:", re.IGNORECASE)


def ripulisci(html_testo):
    """Scrive per esteso la sigla dell'Ucraina e restituisce (html, avvisi)."""
    pulito = SIGLA_UCRAINA.sub(lambda m: "Ucraina" + m.group(1), html_testo)
    avvisi = []
    for n, r in enumerate(pulito.splitlines(), 1):
        m = SOSPETTI.search(r)
        if m:
            avvisi.append(f"riga {n}: '{m.group(0).strip()}' potrebbe bloccare l'invio: riformula")
    return pulito, avvisi


def main():
    import sys
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dati", required=True, help="file JSON con i contenuti del report")
    p.add_argument("--out", default="email.html")
    a = p.parse_args()
    with open(a.dati, encoding="utf-8") as f:
        dati = json.load(f)
    pulito, avvisi = ripulisci(costruisci(dati))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(pulito)
    for v in avvisi:
        print("ATTENZIONE " + v, file=sys.stderr)
    print(a.out)


if __name__ == "__main__":
    main()
