"""P2, Chapter 3, fig:hea-two-cups. The heat of two cups as an area, mass times rise of temperature."""

from _p2_03 import C_WATER, HEAT_OUT

from chb.figlib import WIDE, figure, tint

CUPS = [("A", 50, 20, 0), ("B", 200, 8, 80)]             # name, mass in g, rise in K, place of its left side in g
HEAT = [m * C_WATER * t for _, m, t, _ in CUPS]
assert [round(q, -1) for q in HEAT] == [4180, 6690] and [m * t / 20 for _, m, t, _ in CUPS] == [50, 80]
assert round(20 * C_WATER) == 84


@figure("p2-03-two-cups", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Two rectangles on one scale. The width is the mass and the height is the rise of temperature. Cup A is 50 grams wide "
            "and 20 kelvin high and has 50 small squares, 4.2 kilojoules. Cup B is 200 grams wide and 8 kelvin high and has 80 "
            "small squares, 6.7 kilojoules.")
def two_cups(c):
    c.view(-38, 295, -6.5, 26.5)
    for (name, m, t, x), q in zip(CUPS, HEAT, strict=True):
        c.polygon([(x, 0), (x + m, 0), (x + m, t), (x, t)], fill=tint(HEAT_OUT, 0.75), color=HEAT_OUT, width=1.0)
        for k in range(1, m // 10):
            c.segment((x + 10 * k, 0), (x + 10 * k, t), color=HEAT_OUT, width=0.35)
        for k in range(1, t // 2):
            c.segment((x, 2 * k), (x + m, 2 * k), color=HEAT_OUT, width=0.35)
        c.text((x + m / 2, t), f"cup {name}: {q / 1000:.1f} kJ", pos="above", gap=3)
        c.text((x + m / 2, 0), f"{m} g", pos="below", gap=3, size="footnotesize")
    c.segment((-6, 0), (-6, 23), width=0.8)
    for t in (0, 10, 20):
        c.segment((-6, t), (-9, t), width=0.6)
        c.label((-9, t), str(t), pos="left", size="footnotesize", tick=True)
    c.text((-14, 25.3), "rise (K)", pos="center")
    c.text((140, -5.2), "mass of the solution", pos="center")
