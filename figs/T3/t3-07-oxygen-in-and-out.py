"""T3, Chapter 7, fig:cgr-oxygen-in-and-out. Hydrogen and oxygen for each atom of carbon, for sugar and what can be made from it."""

from _t3 import GONE, GREY, MARK, MASS, WATER, arrow, page, words
from _t3_03 import Paper
from _t3_07 import OLD, YOUNG, atom, math

from chb.figlib import FULL, figure


@figure("t3-07-oxygen-in-and-out", size=(FULL, 3.3), kind="graph",
        alt="A map. Across: atoms of oxygen for one atom of carbon, from 0 to 1. Up: atoms of hydrogen for one atom of carbon. "
            "Glucose and lactic acid stand at 1 and 2, polylactide at 0.67 and 1.33, HMF at 0.5 and 1, ethanol at 0.5 and 3, plant "
            "fat at 0.12 and 1.9, ethene and polyethylene at 0 and 2. Arrows lead from glucose over ethanol to ethene, and from "
            "glucose to polylactide.")
def views(c):
    page(c, FULL, 3.3)
    f = Paper(c, (1.6, 12.2), (1.6, 7.4), (0, 1.1), (0, 3.5))
    f.bottom([0, 0.25, 0.5, 0.75, 1.0], "atoms of oxygen for one atom of carbon")
    f.left([0, 1, 2, 3], "atoms of hydrogen for one atom of carbon", grid=True)
    P = {"sugar": (1, 2), "PLA": (2 / 3, 4 / 3), "HMF": (0.5, 1), "ethanol": (0.5, 3), "fat": (6 / 51, 98 / 51), "PE": (0, 2)}
    for k, ink in (("sugar", YOUNG), ("PLA", MASS), ("HMF", MASS), ("ethanol", MASS), ("fat", GREY), ("PE", OLD)):
        c.circle(f.at(*P[k]), 0.12, fill=ink, color=ink, layer=MARK)
    def way(a, b, ink):
        p, q = f.at(*P[a]), f.at(*P[b])
        d = math.dist(p, q)
        u = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        arrow(c, [(p[0] + 0.2 * u[0], p[1] + 0.2 * u[1]), (q[0] - 0.2 * u[0], q[1] - 0.2 * u[1])], colour=ink, width=1.5)
    way("sugar", "ethanol", GONE)
    way("ethanol", "PE", WATER)
    way("sugar", "PLA", WATER)
    q = f.at(*P["sugar"])
    words(c, q[0], q[1] + 0.65, ["glucose,", "lactic acid"], colour=YOUNG)
    q = f.at(*P["ethanol"])
    words(c, q[0], q[1] + 0.32, "ethanol")
    q = f.at(*P["PLA"])
    words(c, q[0] + 0.25, q[1] - 0.12, "polylactide", pos="right")
    q = f.at(*P["HMF"])
    words(c, q[0] - 0.2, q[1] - 0.22, "HMF", pos="left")
    q = f.at(*P["PE"])
    words(c, q[0] + 0.15, q[1] - 0.75, "ethene, polyethylene", pos="right")
    q = f.at(*P["fat"])
    words(c, q[0] + 0.25, q[1] - 0.08, "plant fat; oil is near it", pos="right")
    words(c, f.at(0.72, 2.9)[0], f.at(0.72, 2.9)[1], "CO₂ leaves", pos="right", colour=GONE)
    words(c, f.at(0.24, 2.62)[0], f.at(0.24, 2.62)[1], "water leaves", pos="left", colour=WATER)
    words(c, f.at(0.80, 1.65)[0], f.at(0.80, 1.65)[1] + 0.15, "water leaves", pos="left", colour=WATER)
