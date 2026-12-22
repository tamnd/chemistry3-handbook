"""F2, Chapter 13, fig:was-tray. A tray that can hold what the largest bottle can lose."""

from _f2_13 import GOOD, SOLVENT, STEEL, tint, waste, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-tray-under-bottles", size=(0.9 * FULL, 2.05), kind="drawing",
        alt="Left: three closed waste bottles stand in a tray. Right: one of them has a crack, and its liquid lies in the tray, below the edge. The floor stays dry. The tray "
            "measures 40 by 30 by 5 centimetres.")
def tray(c):
    c.view(0, 12.06, 0.1, 4.6)
    for x0, leak in ((0.4, False), (6.5, True)):
        c.segment((x0 - 0.3, 1.35), (x0 + 5.4, 1.35), width=1.1)
        if leak:
            c.polygon([(x0 + 0.03, 1.42), (x0 + 5.07, 1.42), (x0 + 5.12, 1.78), (x0 - 0.02, 1.78)], fill=tint(SOLVENT, 0.6), color=None)
        c.path([(x0 - 0.05, 2.1), (x0, 1.4), (x0 + 5.1, 1.4), (x0 + 5.15, 2.1)], color=STEEL, width=2.2)
        for i in range(3):
            x = x0 + 0.95 + 1.6 * i
            low = leak and i == 1
            waste(c, x, 1.47, 1.3, 2.7, 0.08 if low else (0.7, 0.62, 0.4)[i], SOLVENT)
            if low:
                c.path([(x + 0.3, 2.9), (x + 0.12, 2.55), (x + 0.34, 2.3), (x + 0.15, 1.95), (x + 0.3, 1.6)], width=1.2)
    words(c, 2.95, 0.85, ["the tray: 40 cm by 30 cm,", "5 cm high"], step=0.42)
    words(c, 9.05, 0.85, ["one bottle leaks,", "and the floor stays dry"], step=0.42, color=GOOD)
