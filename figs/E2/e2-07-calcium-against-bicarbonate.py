"""E2, Chapter 7: forty river waters, calcium and magnesium against hydrogencarbonate."""

from _e2_07 import COMPUTED, FINE, FULL, STUFF, Plot, figure, math, page, rows, squares, words

H = 3.45
f = lambda r, k: float(r[k] or "nan")
RIVERS = {r["river"]: (f(r, "HCO3-") / 61.017, f(r, "Ca^2+") / 20.039 + f(r, "Mg^2+") / 12.1525) for r in rows("A1/rivers-1963/extract/rivers.csv") if r["place"] != "Arnhem"}
SECOND = [(f(r, "HCO3-") / 61.017, f(r, "Ca^2+") / 20.039 + f(r, "Mg^2+") / 12.1525) for r in rows("A1/rivers-1963/extract/rivers.csv") if r["place"] == "Arnhem"]


@figure("e2-07-calcium-against-bicarbonate", size=(FULL, H), kind="graph",
        alt="A graph with both axes in powers of ten, from 0.1 to 10 to the right and from 0.2 to 20 upwards, in millimoles of charge in a litre. Forty dots lie along or above a straight line that stands for one charge for one charge. The Pecos lies far above it, the White Nile below it. The Amazon lies low on the line and the Mississippi above the middle.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.6, 1.25, 11.6, 8.0), (-1, 1), (-0.8, 1.35))
    low, high = (0.1, 0.2, 0.5, 1, 2, 5, 10), (0.2, 0.5, 1, 2, 5, 10, 20)
    squares(c, p, [math.log10(v) for v in low], [math.log10(v) for v in high])
    p.axes()
    for v in low:
        words(c, p.at(math.log10(v), 0)[0], 0.93, f"{v:g}", size=FINE)
    for v in high:
        words(c, 1.45, p.at(0, math.log10(v))[1], f"{v:g}", pos="left", size=FINE)
    words(c, 6.6, 0.4, "hydrogencarbonate, mmol of charge in a litre")
    words(c, 0.1, 8.4, "calcium and magnesium, mmol of charge in a litre", pos="right")
    p.points([-0.8, 1], [-0.8, 1], COMPUTED, 1.7)
    p.text(0.47, 0.4, "one charge", COMPUTED, pos="right")
    p.text(0.5, 0.27, "for one charge", COMPUTED, pos="right")
    places = {n: (math.log10(a), math.log10(b)) for n, (a, b) in RIVERS.items()}
    p.dots(*zip(*list(places.values()) + [(math.log10(a), math.log10(b)) for a, b in SECOND], strict=True), 2.0)
    for name, at, pos in (("Pecos", (0.0, 1.22), "left"), ("White Nile", (0.52, -0.02), "right"), ("Amazon", (-0.66, -0.32), "left"), ("Mississippi", (0.0, 0.52), "left"),
                          ("Jordan", (0.76, 1.23), "right")):
        p.dots([places[name][0]], [places[name][1]], 2.6, STUFF)
        p.show(name, at, *places[name], pos=pos)
