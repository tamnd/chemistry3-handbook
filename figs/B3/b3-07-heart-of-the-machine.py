"""B3, Chapter 7, fig:rnp-heart. The RNA within 40 angstroms of the two magnesium ions of the entry 5LJ3 as bands, and the amino acids as pale dots."""

from _b3 import page, tint
from _b3_01 import lines, words
from _b3_07 import INKS, INTRON
from _b3_07_space import ball, band, paint, rows, turned
from chb.figlib import FULL, figure

INK = {"V": "#BE123C", "Z": "#1D4ED8", "U": "#B45309", "E": INKS["exon 1"], "I": "#854D0E"}
NAME = (("V", "U6"), ("Z", "U2"), ("U", "U5"), ("E", "exon 1"), ("I", "intron"))
TURN, TILT = 15, 10


@figure("b3-07-heart-of-the-machine", size=(FULL, 3.6), aspect="auto", kind="molecule-3d",
        alt="Bands of five RNAs cross in the middle of the picture around two yellow-green balls. Hundreds of pale grey dots lie around them and leave the middle free.")
def heart_of_the_machine(c):
    page(c, FULL, 3.6)
    data = {k: turned(p, TURN, TILT) for k, p in rows("heart").items()}
    x, y, s = 5.2, 4.57, 0.108
    dots = [p for k, p in data.items() if k[3] == "CA"]
    if len(dots) < 900:
        raise ValueError("amino acids are missing")
    for p in sorted(dots, key=lambda q: q[2]):
        c.circle((x + s * p[0], y + s * p[1]), 0.055, fill="#D3D8DE", color=None)
    parts = []
    for chain, ink in INK.items():
        parts += band(sorted((k[1], p) for k, p in data.items() if k[0] == chain and k[3] == "P"), ink, 3.6, lambda z: max(0.0, min(0.5, 0.15 - z / 90)))
    parts += [ball(p, 0.22, "#A3C76B", "#3F6212") for k, p in data.items() if k[3] == "MG"]
    parts = [(q[0] + (100 if q[1] == "ball" else 0), *q[1:]) for q in parts]
    paint(c, parts, x, y, s)
    for k, (chain, name) in enumerate(NAME):
        v = 8.3 - 0.55 * k
        c.segment((10.4, v), (11.0, v), color=INK[chain], width=3.6)
        words(c, 11.2, v, name, "right")
    c.circle((10.7, 5.4), 0.2, fill="#A3C76B", color="#3F6212", width=0.8)
    words(c, 11.2, 5.4, "magnesium", "right")
    c.circle((10.7, 4.85), 0.07, fill=tint("#6B7280", 0.6), color=None)
    words(c, 11.2, 4.85, "amino acid", "right")
    c.segment((10.4, 0.8), (10.4 + 20 * s, 0.8), width=1.2)
    words(c, 10.4 + 10 * s, 1.12, "2 nm")
    lines(c, 10.4, 3.4, ("nearest RNA 2.3 \u00c5,", "nearest protein 8.1 \u00c5"), "right", "mutedtext")
