"""B1, Chapter 1, fig:cel-crust. One hundred atoms of a human body and one hundred of the crust of the Earth, each as a square."""

from _b1 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib.elements import element

COLOURS = "real"
BODY = {"H": 63, "O": 26, "C": 9.5, "N": 1.1}               # percent of the atoms
CRUST = {"O": 60.5, "Si": 20.5, "Al": 6.2}
SHOWN = ({"H": 63, "O": 26, "C": 10, "N": 1}, {"O": 60, "Si": 21, "Al": 6, "": 13})
for true, drawn in zip((BODY, CRUST), SHOWN, strict=True):
    assert sum(drawn.values()) == 100 and all(abs(true[s] - drawn[s]) <= 0.5 for s in true)
S, COLUMNS = 0.476, 25


@figure("b1-01-cell-against-crust", size=(FULL, 2.45), kind="graph",
        alt="Two fields of one hundred squares, one for each atom. The human body: 63 H, 26 O, 10 C and 1 N. The crust of the Earth: 60 O, 21 Si, 6 Al and 13 of all other elements together.")
def f(c):
    page(c, FULL, 2.45)
    for top, drawn, words in ((5.62, SHOWN[0], "a human body"), (2.5, SHOWN[1], "the crust of the Earth")):
        c.text((0.75, top), STRUT + "100 atoms of " + words, pos="above right", gap=1)
        row = [s for s, n in drawn.items() for _ in range(n)]
        for k, s in enumerate(row):
            x, y = 0.75 + S * (k // 4 + 0.5), top - S * (k % 4 + 0.5)
            h = S / 2 - 0.015
            box = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
            if s:
                e = element(s)
                c.polygon(box, fill="#" + e.fill, color="ink", width=0.4)
                c.label((x, y), rf"\mathrm{{{s}}}", pos="center", color="#" + e.ink, size="footnotesize", tick=True)
            else:
                c.polygon(box, fill="#E5E7EB", color="muted", width=0.4)
        at = 0
        for s, n in drawn.items():
            wide = n / 4 * S
            c.text((0.75 + at + max(wide, 0.5) / 2, top - 4 * S), STRUT + (f"{n} {s}" if s else f"{n} others"), pos="below", gap=1)
            at += wide
