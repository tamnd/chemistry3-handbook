"""E3, Chapter 9, fig:nos-scale. Six thresholds of smell and one of taste in water, on a scale of powers of ten."""

from _e3_09 import (
    FULL,
    GREY,
    SMELL,
    TASTE,
    dot,
    figure,
    graph,
    math,
    page,
    powers,
    table,
    words,
)

SMELLS = {"4-vinylguaiacol": "clove", "furaneol": "caramel", "guaiacol": "smoke", "furfural": "bread", "furfuryl alcohol": "burnt sugar"}


@figure("e3-09-scale-of-thresholds", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Seven rows with a point each on a scale of powers of ten in milligrams per litre. Geosmin 0.00001, 4-vinylguaiacol 0.003, "
            "furaneol 0.01, guaiacol 0.02, furfural 0.28, furfuryl alcohol 1.9 and, for taste, sucrose 3400.")
def scale(c):
    page(c, FULL, 2.85)
    known = {r["name"]: r["threshold"] for r in table("coffee")}
    rows = [("geosmin", 1.0e-5), *[(n, known[n]) for n in SMELLS], ("sucrose (taste)", 0.010 * 342.3 * 1000)]
    ticks, names = powers(-6, 5)
    f = graph(c, (-6, 5), (0, 7), (3.7, 1.25, 13.0, 6.9), ticks, [], "threshold in water, in mg/L", xl=names)
    assert 8 < math.log10(rows[-1][1] / rows[0][1]) < 9
    for k, (name, v) in enumerate(rows):
        x, y = f.P((math.log10(v), 6.5 - k))
        color = TASTE if "taste" in name else SMELL
        c.segment((3.7, y), (x, y), color=color, width=1.4)
        dot(c, (x, y), "full", color, 0.11)
        words(c, 3.5, y, name, "left", color)
        shown = "10 ng/L" if v < 1e-4 else f"{v / 1000:.1f} g/L" if v > 1000 else f"{v:.3f}" if v < 0.1 else f"{v:.2f}" if v < 1 else f"{v:.1f}"
        words(c, x + 0.25, y, shown, "right", GREY)
