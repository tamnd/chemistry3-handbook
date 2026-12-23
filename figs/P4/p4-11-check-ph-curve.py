"""P4, Chapter 11, fig:hel-check-ph-curve. Three curves for a check question. Invented reactions."""

from _p4_11 import FULL, NEW, frame, math, page

from chb.figlib import figure

LG = math.log10
CURVES = (lambda x: LG(10 ** -4.0 + 10 ** (x - 13.5)), lambda x: 0.4 - 0.62 * x, lambda x: LG(10 ** (0.2 - x) + 10 ** (x - 12.2)))


@figure("p4-11-check-ph-curve", size=(FULL, 2.1), kind="graph",
        alt="Three small graphs of the rate, in powers of ten, against the pH from 0 to 14. Curve 1 is flat and rises on the right. Curve 2 is a "
            "straight line that falls. Curve 3 falls, turns in a sharp corner and rises.")
def curves(c):
    page(c, FULL, 2.1)
    for i, law in enumerate(CURVES):
        x = 0.75 + 4.45 * i
        f = frame(c, (0, 14), (-7, 1), (x, 1.0, x + 3.5, 4.5))
        f.axes("\\mathrm{pH}", "k'" if i == 0 else "", "", "", xticks=(0, 7, 14), yticks=(), over=0.25)
        f.curve(law, 0, 14 if i != 1 else 11.6, color=NEW, n=300)
        c.text((x + 1.75, 4.95), f"curve {i + 1}", pos="center")
