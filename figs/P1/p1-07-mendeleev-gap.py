"""P1, Chapter 7, fig:per-mendeleev-gap. Mendeleev's forecast for the element under silicon, and the element that Winkler found.
The numbers are those that Mendeleev prints in The Principles of Chemistry."""

from _p1_07 import ACC, tint

from chb.figlib import FULL, figure

ROWS = (("atomic weight", "about 72", "72.3"),
        ("density of the metal (g/cm³)", "5.5", "5.469"),
        ("density of the oxide XO₂ (g/cm³)", "4.7", "4.703"),
        ("the chloride XCl₄ boils at", "about 90 °C", "86 °C"),
        ("density of the chloride (g/cm³)", "1.9", "1.887"))


@figure("p1-07-mendeleev-gap", size=(FULL, 2.3), kind="drawing",
        alt="Left: a column of the table with silicon, an empty place with a question mark, and tin. Right: five properties of the missing "
            "element, foretold by Mendeleev in 1871 and measured on germanium in 1886. All five agree within a few percent.")
def gap(c):
    for y, s, m in ((3.6, "Si", "28"), (2.1, "?", ""), (0.6, "Sn", "118")):
        c.polygon([(0, y - 0.7), (1.5, y - 0.7), (1.5, y + 0.7), (0, y + 0.7)], fill=tint(ACC, 0.9) if m else "white", width=1.0, color="ink" if m else ACC)
        c.label((0.75, y + (0.15 if m else 0)), rf"\mathrm{{{s}}}", pos="center", size="large", color="ink" if m else ACC)
        if m:
            c.text((0.75, y - 0.4), m, pos="center", size="small")
    c.text((7.95, 4.15), "foretold, 1871", pos="center", color=ACC)
    c.text((10.8, 4.15), "found, 1886", pos="center")
    c.segment((2.1, 3.75), (12.1, 3.75), width=0.8)
    for i, (name, a, b) in enumerate(ROWS):
        y = 3.25 - 0.72 * i
        c.text((2.1, y), name, pos="right", gap=0)
        c.text((7.95, y), a, pos="center", color=ACC)
        c.text((10.8, y), b, pos="center")
    c.view(-0.2, 12.4, -0.3, 4.5)
