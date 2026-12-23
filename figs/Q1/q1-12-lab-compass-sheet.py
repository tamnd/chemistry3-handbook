"""Q1, Chapter 12, fig:huc-lab-compass-sheet. The sheet of the lab with the ring of five; 1 cm of the sheet is 0.33 cm here."""

from _q1_12 import BACK, FULL, KINETIC, MARK, POTENTIAL, STRUT, corners, math, page, ring, sticks

from chb.figlib import figure


@figure("q1-12-lab-compass-sheet", size=(FULL, 3.2), kind="drawing",
        alt="A sheet of paper with a circle of radius 10 centimetres, the horizontal line alpha through its centre and a line straight down. A pentagon stands on its lowest corner, and an angle of 72 "
            "degrees is marked at the centre. A ruler at the right shows a corner 3.1 centimetres below the line: x is 0.62.")
def sheet(c):
    page(c, FULL, 3.2)
    at, cm = (5.0, 4.05), 0.33
    c.polygon([(0.9, 0.3), (9.3, 0.3), (9.3, 7.85), (0.9, 7.85)], color="muted", fill="white", width=0.9, layer=BACK)
    c.circle(at, 10 * cm, color=POTENTIAL, width=1.2)
    c.segment((1.2, at[1]), (9.1, at[1]), color="ink", width=1.0)
    c.label((1.35, at[1]), r"\alpha", pos="above", gap=3)
    p = corners(5, 10 * cm, at)
    c.segment(at, p[0], color="muted", width=1.0)
    c.segment(at, p[1], color="muted", width=1.0)
    sticks(c, p, ring(5), width=1.6)
    for i, q in enumerate(p):
        c.circle(q, 0.09, color=None, fill=POTENTIAL, layer=MARK)
    c.circle(at, 0.06, color=None, fill="ink", layer=MARK)
    c.arc(at, 0.75, -90, -18, color=KINETIC, width=1.2)
    c.label((at[0] + 0.92 * math.cos(math.radians(-54)), at[1] + 0.92 * math.sin(math.radians(-54))), r"72^\circ", pos="below right", gap=0, color=KINETIC, tick=True)
    c.label((at[0], at[1] - 5 * cm), r"10\ \mathrm{cm}", pos="left", gap=4, tick=True, size="footnotesize")
    # the ruler beside the corner
    depth = 10 * math.cos(math.radians(72))
    assert round(depth, 1) == 3.1 and round(depth / 5, 2) == 0.62
    x = p[1][0] + 0.35
    c.segment((x, at[1]), (x, p[1][1]), color=KINETIC, width=1.6)
    for y in (at[1], p[1][1]):
        c.segment((x - 0.12, y), (x + 0.12, y), color=KINETIC, width=1.6)
    c.segment((x + 0.1, (at[1] + p[1][1]) / 2), (9.6, 4.75), color=KINETIC, width=0.6)
    c.label((9.65, 4.95), r"3.1\ \mathrm{cm}", pos="right", gap=0, color=KINETIC)
    c.label((9.65, 4.3), r"x = 3.1/5 = 0.62", pos="right", gap=0)
    c.text((9.65, 1.0), STRUT + "first corner", pos="right", gap=0, color="muted")
    c.segment((9.55, 1.0), (p[0][0] + 0.15, p[0][1] + 0.03), color="muted", width=0.6)
