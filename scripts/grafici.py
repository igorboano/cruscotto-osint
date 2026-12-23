#!/usr/bin/env python3
"""Genera i due grafici del cruscotto (PNG, dpi 200, sfondo bianco).

(a) grafico_canali.png — barre orizzontali delle posizioni di oggi sulle 4 fasce,
    con una tacca nera sul valore della rilevazione precedente.
(b) grafico_mese.png   — andamento nel mese di: composito (media semplice c1-c8)
    e due canali "sensibili" scelti dal profilo.

Il log è un testo qualsiasi che contiene righe del tipo:
    2026-12-22 | 28 | 41 | 49 | 21 | 49 | 49 | 73 | 54 | 46
(8 canali, poi eventuale composito che viene ignorato e ricalcolato).

Esempio:
    python3 grafici.py --log log.txt --data 2026-12-23 \
        --oggi 28,40,48,21,48,49,73,54 --sensibili 7,8 \
        --nomi "Carburante/caro-vita,Categorie-detonatore,Clima sociale,Migrazione,Politica IT/UE,Russia/Ucraina,Medio Oriente/Hormuz,Energia/Gas" \
        --out ./out
"""
import argparse
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FASCE = [(0, 25, "#e8f5ea"), (25, 50, "#fdf5dc"), (50, 75, "#fde6dc"), (75, 100, "#f3dada")]
ETICHETTE_FASCE = [(12.5, "VERDE"), (37.5, "GIALLO"), (62.5, "ROSSO"), (87.5, "NERO")]
BLU, ARANCIO, VERDE = "#257de0", "#f47230", "#00b894"
RIGA = re.compile(r"(\d{4}-\d{2}-\d{2})\s*\|\s*((?:\d+\s*\|\s*){7}\d+)")


def leggi_log(percorso):
    """Restituisce {data: [c1..c8]}; l'ultima occorrenza di una data vince."""
    righe = {}
    with open(percorso, encoding="utf-8") as f:
        for linea in f:
            m = RIGA.search(linea)
            if m:
                valori = [int(v) for v in re.findall(r"\d+", m.group(2))][:8]
                righe[m.group(1)] = valori
    return righe


def fmt(x):
    return f"{x:.1f}".replace(".", ",")


def grafico_canali(oggi, prec, nomi, data, out):
    fig, ax = plt.subplots(figsize=(8, 4.6), facecolor="white")
    for a, b, c in FASCE:
        ax.axvspan(a, b, color=c, zorder=0)
    y = list(range(len(oggi)))[::-1]
    ax.barh(y, oggi, color=BLU, height=0.55, zorder=2)
    for yi, t, p in zip(y, oggi, prec):
        if p is not None:
            ax.plot([p, p], [yi - 0.36, yi + 0.36], color="black", lw=2.2, zorder=3)
            d = t - p
            etichetta = f"{t} ({d:+d})" if d else f"{t} (=)"
        else:
            etichetta = str(t)
        x = max(t, p if p is not None else t) + 1.2
        ax.text(x, yi, etichetta, va="center", fontsize=9, zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{i + 1} {n}" for i, n in enumerate(nomi)], fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.7, len(oggi) + 0.4)
    for x, l in ETICHETTE_FASCE:
        ax.text(x, len(oggi), l, ha="center", fontsize=8, color="#555")
    titolo = f"Posizione per canale - {data}"
    if any(p is not None for p in prec):
        titolo += " (tacca nera = rilevazione precedente)"
    ax.set_title(titolo, fontsize=11)
    ax.set_xlabel("Posizione 0-100")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    percorso = os.path.join(out, "grafico_canali.png")
    plt.savefig(percorso, dpi=200, facecolor="white")
    plt.close(fig)
    return percorso


def grafico_mese(righe, data, sensibili, nomi, out):
    mese = data[:7]
    date = sorted(d for d in righe if d.startswith(mese))
    x = [int(d[-2:]) for d in date]
    serie = [([sum(righe[d]) / 8 for d in date], BLU, "Composito")]
    for idx, colore in zip(sensibili, (ARANCIO, VERDE)):
        serie.append(([righe[d][idx - 1] for d in date], colore, f"c{idx} {nomi[idx - 1].split('/')[0]}"))
    fig, ax = plt.subplots(figsize=(8, 4.2), facecolor="white")
    for a, b, c in FASCE:
        ax.axhspan(a, b, color=c, zorder=0)
    tutti = []
    for valori, colore, etichetta in serie:
        tutti += valori
        ax.plot(x, valori, color=colore, lw=2.2, marker="o", ms=3, zorder=3)
        ax.text(x[-1] + 0.4, valori[-1], f"{etichetta} {fmt(valori[-1])}", color=colore,
                va="center", fontsize=9, fontweight="bold")
    basso = max(0, (min(tutti) // 10) * 10 - 10)
    alto = min(100, (max(tutti) // 10) * 10 + 15)
    ax.set_ylim(basso, alto)
    ax.set_xlim(1, 31)
    ax.set_xticks(x)
    ax.tick_params(axis="x", labelsize=7)
    ax.set_xlabel(f"Giorno ({mese})")
    ax.set_ylabel("Posizione")
    ax.set_title("Andamento del mese (composito = media semplice c1-c8)", fontsize=11)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    percorso = os.path.join(out, "grafico_mese.png")
    plt.savefig(percorso, dpi=200, facecolor="white")
    plt.close(fig)
    return percorso


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--log", required=True, help="file di testo del log")
    p.add_argument("--data", required=True, help="data di oggi AAAA-MM-GG")
    p.add_argument("--oggi", required=True, help="8 valori separati da virgola")
    p.add_argument("--sensibili", default="7,8", help="due canali per il grafico del mese")
    p.add_argument("--nomi", default=",".join(f"Canale {i}" for i in range(1, 9)),
                   help="8 nomi di canale separati da virgola")
    p.add_argument("--out", default=".", help="cartella di uscita")
    a = p.parse_args()

    oggi = [int(v) for v in a.oggi.split(",")]
    nomi = [n.strip() for n in a.nomi.split(",")]
    sensibili = [int(v) for v in a.sensibili.split(",")][:2]
    if len(oggi) != 8 or len(nomi) != 8:
        raise SystemExit("Servono esattamente 8 valori e 8 nomi.")

    righe = leggi_log(a.log)
    precedenti = sorted(d for d in righe if d < a.data)
    prec = righe[precedenti[-1]] if precedenti else [None] * 8
    righe[a.data] = oggi

    os.makedirs(a.out, exist_ok=True)
    print(grafico_canali(oggi, prec, nomi, a.data, a.out))
    print(grafico_mese(righe, a.data, sensibili, nomi, a.out))
    print(f"composito oggi: {fmt(sum(oggi) / 8)}")


if __name__ == "__main__":
    main()
