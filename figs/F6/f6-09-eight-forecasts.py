"""F6, Chapter 9, fig:crd-eight-forecasts. Eight numbers foretold in 1871 against the numbers found, in percent of the number found."""

from _f6_09 import FULL, GREY, SLIP, SOURCE, figure, page, rows, say, tint

DATA = rows("data/S13/mendeleev-1871/extract/forecasts.csv")
NAMES = {"atomic weight": "atomic weight", "density of the element": "density", "density of the oxide GeO2": "density of the oxide", "boiling point of the chloride GeCl4": "boiling point of the chloride",
         "density of the chloride GeCl4": "density of the chloride"}
ELEMENT = {"Ge": "germanium", "Ga": "gallium", "Sc": "scandium"}
X = lambda v: 8.0 + 0.72 * v


@figure("f6-09-eight-forecasts", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Eight bars around a line at zero. Germanium: weight 0.4 percent too low, density 0.6 too high, density of the oxide 0.1 too low, boiling point of the chloride in degrees Celsius 4.7 too high, density of the chloride 0.7 too high. "
            "Gallium: weight 1.1 too low, density 0.0. Scandium: weight 0.1 too low. A pale field marks 3 percent on both sides.")
def eight(c):
    page(c, FULL, 2.55)
    c.polygon([(X(-3), 0.85), (X(3), 0.85), (X(3), 6.35), (X(-3), 6.35)], color=None, fill=tint(SOURCE, 0.92))
    for v in range(-3, 6):
        c.segment((X(v), 0.78), (X(v), 0.85), color=GREY, width=1.0)
        say(c, X(v), 0.53, f"$-${-v}" if v < 0 else str(v), color=GREY)
    c.segment((X(-3), 0.85), (X(5), 0.85), color=GREY, width=1.1)
    say(c, X(1), 0.15, "difference in percent", color=GREY)
    last = ""
    for k, r in enumerate(DATA):
        y, f, g = 6.0 - 0.66 * k, float(r["forecast"]), float(r["found"])
        off = 100 * (f - g) / g
        colour = SLIP if abs(off) > 3 else SOURCE
        if r["symbol"] != last:
            say(c, 0.05, y, rf"\textbf{{{ELEMENT[r['symbol']]}}}", pos="right")
            last = r["symbol"]
        say(c, X(-3) - 0.15, y, NAMES[r["property"]], pos="left", color=GREY)
        c.polygon([(X(0), y - 0.17), (X(off), y - 0.17), (X(off), y + 0.17), (X(0), y + 0.17)], color=colour, fill=tint(colour, 0.35), width=0.8)
        say(c, X(max(off, 0)) + 0.12, y, f"{r['forecast']} for {r['found']}", pos="right", color=colour)
    c.segment((X(0), 0.85), (X(0), 6.35), color="ink", width=1.2)
    assert len(DATA) == 8
