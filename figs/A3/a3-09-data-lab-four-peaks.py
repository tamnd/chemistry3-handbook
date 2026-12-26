"""A3, Chapter 9, fig:clm-four. The four peaks of the open files on their base lines."""

from _a3_09 import EXTRA, FIRST, OPEN, SECOND, THIRD, on_base, page, plot, spot, words
from chb.figlib import FULL, figure

H = 3.2


@figure("a3-09-data-lab-four-peaks", size=(FULL, H), kind="graph",
        alt="Four peaks drawn one over the other, all with their top near 4.93 minutes. They get higher in the order 0.10, 0.25, 0.50 and 1.00 "
            "milligrams per millilitre. All of them are a little longer at the right than at the left.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.35, 12.9, 7.3), (4.7, 5.2), (0, 1.32), (4.7, 4.8, 4.9, 5.0, 5.1, 5.2), (0, 0.4, 0.8, 1.2), x="minutes", y="signal in millions", grid=True)
    for name, ink, dash in zip(OPEN, (EXTRA, SECOND, THIRD, FIRST), ("dotted", "dash dot", "densely dashed", "solid"), strict=True):
        t, v = on_base(name)
        c.path([spot(f, a, b) for a, b in zip(t, v / 1e6, strict=True)], color=ink, width=1.6, dash=dash)
        k = int(v.argmax())
        x, y = spot(f, t[k], v[k] / 1e6)
        c.segment((x + 0.15, y), (10.2, y), color=ink, width=0.5)
        words(c, 10.3, y, f"{name} mg/mL", ink, "right")
