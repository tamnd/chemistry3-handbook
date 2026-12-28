"""T4, Chapter 4, Section 3. Hydrogen takes the carbon out of steel, and the double wall of 1911. An idea without sizes."""

from _t4_04 import FULL, STEEL, arrow, figure, page, panel, pt, rect, tint, words

H = 2.75


def carbon(c, x0, y0, x1, y1, step=0.42):
    n, y = 0, y0
    while y < y1:
        x = x0 + (step / 2 if n % 2 else 0)
        while x < x1:
            c.circle((x, y), 0.055, color="ink", width=0.5, fill="#1F2328")
            x += step
        n, y = n + 1, y + step


@figure("t4-04-steel-and-hydrogen", size=(FULL, H), kind="drawing",
        alt="Two pieces of a wall in section. Left, one wall of steel with carbon: hydrogen goes in from the hot side, the carbon is gone near the gas, methane forms and a crack opens. Right, the double wall: a thin lining of soft steel without carbon faces the gas, hydrogen that comes through it leaves by small holes in the thick outer wall, whose carbon stays.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.6, 6.85, "one wall")
    panel(c, 6.85, 0.1, 13.35, 6.85, "two walls")
    for x in (0.35, 7.1):
        words(c, x, 5.95, "hot gas", pos="right", colour="mutedtext")
    rect(c, 2.6, 1.5, 5.4, 5.6, width=1.2, fill=tint(STEEL, 0.65))
    carbon(c, 4.15, 1.75, 5.3, 5.5)
    c.path([(2.6, 3.7), (3.0, 3.62), (3.25, 3.8), (3.6, 3.66), (3.95, 3.74)], width=2.2, color="ink")
    for y, t in ((5.0, 20), (3.1, 80), (2.0, 40)):
        pt.molecule(c, (0.9, y), "H2", r=0.2, turn=t)
        c.arrow((1.35, y), (2.95, y), width=1.0)
    pt.molecule(c, (3.5, 4.55), "CH4", r=0.17, turn=15)
    pt.molecule(c, (3.5, 2.6), "CH4", r=0.17, turn=50)
    words(c, 3.35, 0.75, ["Hydrogen takes the carbon.", "The steel cracks."])

    rect(c, 8.75, 1.5, 9.05, 5.6, width=1.0, fill=tint("#B08900", 0.5))
    for y0, y1 in ((1.5, 2.75), (2.95, 4.2), (4.4, 5.6)):
        rect(c, 9.15, y0, 12.0, y1, width=1.2, fill=tint(STEEL, 0.65))
        carbon(c, 9.4, y0 + 0.22, 11.95, y1 - 0.1)
    for y, t in ((4.3, 20), (2.85, 80)):
        pt.molecule(c, (7.6, y), "H2", r=0.2, turn=t)
        c.arrow((8.0, y), (9.05, y), width=1.0)
        arrow(c, [(9.15, y), (12.85, y)], "gone")
    c.arrow((8.0, 5.55), (8.85, 5.3), width=0.8, color="mutedtext")
    words(c, 10.1, 0.75, ["A soft lining keeps the gas in,", "and small holes let hydrogen out."])
