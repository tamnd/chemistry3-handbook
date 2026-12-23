"""Q1, Chapter 1, fig:col-charges. The sum of two costs for one, two and three charges, each with its lowest place."""

from _q1 import MINUS, PLUS, SQUARE, page
from _q1_01 import A0, RY, graph, total

from chb.figlib import FULL, figure

IONS = ((1, "H", PLUS), (2, "He$^{+}$", MINUS), (3, "Li$^{2+}$", SQUARE))
assert [round(A0 / z, 1) for z, _, _ in IONS] == [52.9, 26.5, 17.6] and [round(z * z * RY, 1) for z, _, _ in IONS] == [13.6, 54.4, 122.5]


@figure("q1-01-charge-two-three-four", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="Three curves of the sum against r. For hydrogen the lowest place is at 53 picometres and minus 14 electronvolts, for the "
            "helium ion at 26 picometres and minus 54, and for the lithium ion at 18 picometres and minus 122. Each curve is a "
            "narrower and lower valley than the one before.")
def charges(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 120), (-130, 30), (1.4, 1.25, 12.9, 6.6), (0, 20, 40, 60, 80, 100, 120), (-120, -80, -40, 0), "$r$ in pm", "sum in eV", zero=True)
    for z, name, colour in IONS:
        lo = next(r / 100 for r in range(400, 6000) if total(r / 100, z=z) < 30)
        f.curve(lambda r, z=z: total(r, z=z), lo, 120, color=colour, width=1.9)
        q = f(A0 / z, -z * z * RY)
        c.points([q], color=colour, r=2.8)
    c.text(f(56, 11), "H: 53 pm, −14 eV", pos="right", gap=0, color=PLUS)
    c.text(f(45, -25), "He$^{+}$: 26 pm, −54 eV", pos="right", gap=0, color=MINUS)
    c.text(f(34, -116), "Li$^{2+}$: 18 pm, −122 eV", pos="right", gap=0, color=SQUARE)
