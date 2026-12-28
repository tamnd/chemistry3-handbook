"""B3, Chapter 6, fig:trx-turn-machine. The two strands of DNA and the message in the RNA polymerase of E. coli, entry 6ALH, as bands through the phosphorus atoms, and the protein as a cloud of every fifth amino acid; places from data/B3/reading-machine/extract. The moving figure is interactive/turn-the-machine."""

import csv
from pathlib import Path

from _b3 import page, tint
from _b3_01 import words
from _b3_06 import MACHINE, PRINTED, READ, RNA
from _b3_07_space import ball, band, paint, turned
from chb.figlib import FULL, figure

FOLDER = Path(__file__).resolve().parents[2] / "data" / "B3" / "reading-machine" / "extract"
INKS = {"A": PRINTED, "B": READ, "R": RNA}


def read(name):
    with open(FOLDER / f"{name}.csv", newline="", encoding="utf-8") as f:
        return [(r["chain"], int(r["number"]), r.get("atom", "CA"), (float(r["x_A"]), float(r["y_A"]), float(r["z_A"]))) for r in csv.DictReader(f)]


def look(c, x, y, scale, turn, tilt, cloud):
    parts = []
    for _, _, _, p in cloud:
        q = turned(p, turn, tilt)
        parts.append(ball(q, 0.105, tint(MACHINE, 0.62 + max(0.0, min(0.3, 0.15 - q[2] / 400))), "white"))
    rows = read("strands")
    for chain, ink in INKS.items():
        sugar = {n: turned(p, turn, tilt) for ch, n, a, p in rows if ch == chain and a == "C1'"}
        tip = {n: turned(p, turn, tilt) for ch, n, a, p in rows if ch == chain and a in ("N1", "N3")}
        for n in sugar:
            a, b = sugar[n], tip[n]
            parts.append((a[2] + 40, "band", a, b, tint(ink, 0.35), 1.6))
        parts += [(z + 40, *more) for z, *more in band([(n, sugar[n]) for n in sorted(sugar)], ink, 3.0)]
    mg = next(turned(p, turn, tilt) for ch, n, a, p in rows if a == "MG")
    parts.append(ball((mg[0], mg[1], 500), 0.17, "#4D9A2A", "white"))
    paint(c, parts, x, y, scale)


@figure("b3-06-turn-the-machine", size=(FULL, 3.45), aspect="auto", kind="molecule-3d",
        alt="A cloud of pale teal dots, the protein. Through it runs a DNA double helix from the right. In the middle its strands part, a short purple piece of RNA is paired with the dark strand, and behind it the two strands join again and leave upwards at an angle. A green ion marks the working place.")
def turn_the_machine(c):
    page(c, FULL, 3.45)
    cloud = read("protein")
    if len(cloud) != 631:
        raise ValueError("the table has other numbers")
    s = 0.058
    look(c, 5.2, 4.15, s, 0, 0, cloud)
    for k, (ink, t) in enumerate(((READ, "read strand"), (PRINTED, "printed strand"), (RNA, "message"), (MACHINE, "protein"))):
        c.segment((10.6, 8.2 - 0.5 * k), (11.1, 8.2 - 0.5 * k), color=tint(ink, 0.55) if ink == MACHINE else ink, width=3.0)
        words(c, 11.25, 8.2 - 0.5 * k, t, "right")
    c.circle((10.85, 6.2), 0.14, fill="#4D9A2A", color="white", width=0.8)
    words(c, 11.25, 6.2, "magnesium ion", "right")
    c.segment((11.0, 0.5), (11.0 + 40 * s, 0.5), width=1.2)
    words(c, 11.0 + 20 * s, 0.8, "4 nm")
