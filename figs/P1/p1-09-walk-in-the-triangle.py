"""P1, Chapter 9, fig:bon-walk-in-the-triangle. How two elements find their place, for copper, salt and quartz."""

from _p1_09 import CHI, METAL, in_triangle, region, triangle

from chb.figlib import FULL, figure

HIGH = 0.62
CASES = (("Na", "Cl", "\\mathrm{NaCl}", "#2F5F94"), ("Si", "O", "\\mathrm{SiO}_2", "#1C6B53"), ("Cu", "Cu", "\\mathrm{Cu}", METAL))
assert [region(a, b) for a, b, *_ in CASES] == ["ions", "shared", "metal"]


@figure("p1-09-walk-in-the-triangle", size=(FULL, 2.9), kind="map",
        alt="The triangle of bonding with the elements sodium, copper, silicon, chlorine and oxygen on its base. From "
            "sodium a line goes up to the right and from chlorine one goes up to the left. They meet in the ionic "
            "region, at sodium chloride. The lines from silicon and oxygen meet in the covalent region, at quartz. "
            "Copper has one point on the base.")
def walk_in_the_triangle(c):
    c.aspect = "auto"
    c.view(0.25, 4.0, -0.6 * HIGH, 3.4 * HIGH)
    at = triangle(c, high=HIGH)
    for a, b, name, colour in CASES:
        p = at(*in_triangle(a, b))
        for s in dict.fromkeys((a, b)):
            if a != b:
                c.path([at(CHI[s], 0), p], color=colour, width=1.3)
                c.point(at(CHI[s], 0), r=2.0, color=colour)
                x, y = at(CHI[s], 0)
                place, side = ((x - 0.06, y + 0.12), "left") if s == "Na" else ((x, y), "above left" if s == a else "above right")
                c.label(place, f"\\mathrm{{{s}}}", pos=side, gap=2, size="footnotesize")
        c.point(p, r=2.8, color=colour)
        c.label(p, name, pos="right" if a != b else "above", gap=4)
    c.label((0.55, 3.13 * HIGH), "\\Delta\\chi", pos="above")
    c.text((2.27, -0.46 * HIGH), "mean electronegativity")
