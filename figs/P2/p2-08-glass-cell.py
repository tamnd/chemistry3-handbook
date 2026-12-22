"""P2, Chapter 8, fig:pro-glass-cell. The idea of the measurement of 1949: one glass cell, two electrodes and a voltage."""

from _p2_08 import BASE, places

from chb.figlib import FULL, figure, tint


@figure("p2-08-glass-cell", size=(FULL, 2.3), kind="apparatus",
        alt="A schematic glass cell in a water bath. The solution holds as many ammonia molecules as ammonium ions, drawn as open and filled dots. "
            "Two electrodes stand in it, and wires lead from them to an instrument that shows a voltage. A thermometer stands in the bath.")
def glass_cell(c):
    c.polygon([(1.6, 0.2), (12.4, 0.2), (12.4, 4.7), (1.6, 4.7)], fill=tint(BASE, 0.9), color=None, layer=0)
    c.path([(1.6, 5.7), (1.6, 0.2), (12.4, 0.2), (12.4, 5.7)], width=1.1)
    c.path([(3.0, 6.0), (3.0, 1.0), (9.4, 1.0), (9.4, 6.0)], width=1.1)
    c.polygon([(3.0, 1.0), (9.4, 1.0), (9.4, 4.2), (3.0, 4.2)], fill=tint(BASE, 0.72), color=None, layer=0)
    for x in (4.2, 8.2):
        c.polygon([(x - 0.14, 1.9), (x + 0.14, 1.9), (x + 0.14, 6.4), (x - 0.14, 6.4)], fill="muted", width=0.7)
    for k, p in enumerate(places(16, (4.75, 1.4, 7.65, 3.8), 0.55, seed=4)):
        c.circle(p, 0.16, n=24, fill=BASE if k % 2 else "white", color=BASE, width=0.9)
    c.path([(4.2, 6.4), (4.2, 7.7), (5.0, 7.7)], width=1.0)
    c.path([(8.2, 6.4), (8.2, 7.7), (7.4, 7.7)], width=1.0)
    c.polygon([(5.0, 7.0), (7.4, 7.0), (7.4, 8.4), (5.0, 8.4)], fill="white", width=1.1)
    c.label((6.2, 7.7), "E", pos="center")
    c.path([(10.9, 7.0), (10.9, 1.5)], color="accent", width=2.0)
    c.circle((10.9, 1.4), 0.22, n=24, fill="accent", color="accent")
    for y, words in ((7.7, "a voltage, to a hundred-thousandth of a volt"), (6.4, "a thermometer"), (3.4, "as many NH₃ (open) as NH₄⁺ (filled)"), (0.8, "a water bath, from 0 to 50 °C")):
        c.text((13.0, y), words, pos="right", gap=0)
    for y, x in ((7.7, 7.6), (6.4, 11.1), (3.4, 7.9), (0.8, 12.0)):
        c.segment((x, y), (12.8, y), color="muted", width=0.6)
