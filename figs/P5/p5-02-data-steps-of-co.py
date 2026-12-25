"""P5, Chapter 2, fig:jmp-data-steps. The areas of the bands of two molecules against the number of steps."""

import csv
from pathlib import Path

from _p5_02 import FULL, GREY, MARK, SHAKE, TURN, Frame, figure, math, page, say, says

H = 2.9
AREAS = {"CO": [], "HCl": []}
with open(Path(__file__).resolve().parents[2] / "data" / "P5" / "overtones" / "extract" / "overtones.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["kind"] == "dipole":
            AREAS[row["molecule"]].append(float(row["area_cm"]))


@figure("p5-02-data-steps-of-co", size=(FULL, H), kind="graph",
        alt="A graph of the area of a band against the number of steps from 1 to 4, in powers of ten. Points for carbon monoxide fall from 10 to the minus 17 to 10 to the minus 24, and points for hydrogen chloride lie close to them. The fourth point of each molecule is a ring.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0.6, 4.6), (-25, -16), (2.2, 1.15, 10.4, 6.9))
    for e in range(-25, -15):
        c.segment(f(0.6, e), f(4.6, e), color="light", width=0.6)
        if e % 2:
            say(c, 2.05, f(0, e)[1], f"$10^{{{e}}}$", pos="left", size="footnotesize")
    c.segment(f(0.6, -25), f(4.6, -25), width=0.9)
    c.segment(f(0.6, -25), f(0.6, -16), width=0.9)
    for n in range(1, 5):
        c.tick(f(n, -25), (0, 1))
        say(c, *(f(n, -25) - (0, 0.3)), str(n), pos="center")
    for name, areas, colour, dash, shift in (("carbon monoxide", AREAS["CO"], SHAKE, "solid", (-0.25, -0.3)), ("hydrogen chloride", AREAS["HCl"], TURN, "dashed", (0.25, 0.3))):
        pts = [f(k + 1, math.log10(a)) for k, a in enumerate(areas)]
        c.path(pts, color=colour, width=1.1, dash=dash)
        for p in pts[:3]:
            c.circle(p, 0.1, color=colour, width=0.5, fill=colour, layer=MARK)
        c.circle(pts[3], 0.11, color=colour, width=1.2, fill="white", layer=MARK)
        q = pts[1 if shift[0] > 0 else 2] + shift
        say(c, *q, name, color=colour, pos="right" if shift[0] > 0 else "left", size="normalsize")
    c.circle((10.9, 3.4), 0.11, color=GREY, width=1.2, fill="white", layer=MARK)
    say(c, 11.1, 3.4, "not in the")
    say(c, 11.1, 3.0, "table")
    say(c, 0.1, 7.25, "area for one molecule, cm", color="mutedtext")
    say(c, 10.4, 0.4, "number of steps", pos="left", color="mutedtext")
    says(c, 5.2, 0.4, "calculated, lists of ExoMol")
