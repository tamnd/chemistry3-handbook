"""O2, Chapter 2, fig:add-lower-pass. The hill between ethanal and its hydrate, with a catalyst and without it. The passes are drawn by eye."""

from _o2_02 import CENTRE, FULL, K, figure, height, math, mol, page, say, share

H = 2.7
WARM = "#B45309"
LOW, UNIT = 1.75, 0.055           # the height of the C=O form on the page, and centimetres for 1 kJ/mol


def hill(top, x):
    """A smooth pass between the valleys at 0 and at the energy of the hydrate. x goes from 0 to 1."""
    g = height(K["ethanal"])
    return g * x * x * (3 - 2 * x) + top * math.sin(math.pi * x) ** 2


@figure("o2-02-lower-pass-same-valleys", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two curves from ethanal and water on the left to the hydrate on the right. The high curve is the way without a catalyst and the low one is the way with "
            "a catalyst. Both begin and end at the same places. The hydrate lies 0.5 kJ/mol lower than ethanal. The heights of the two passes have no numbers.")
def lower_pass(c):
    page(c, FULL, H)
    c.arrow((0.9, 0.7), (0.9, 6.6), width=0.5)
    c.arrow((0.9, 0.7), (13.2, 0.7), width=0.5)
    c.text((0.4, 3.6), r"\rotatebox{90}{Gibbs energy}")
    c.text((7.0, 0.3), r"\strut the way of the reaction")
    x = lambda u: 3.2 + 6.9 * u
    y = lambda g: LOW + UNIT * g
    g = height(K["ethanal"])
    for top, colour, dash, width in ((82, "ink", "solid", 1.4), (45, CENTRE, "dashed", 1.6)):
        pts = [(1.5, y(0)), *[(x(i / 80), y(hill(top, i / 80))) for i in range(81)], (12.2, y(g))]
        c.path(pts, color=colour, width=width, dash=dash)
    say(c, 6.65, y(82) + 0.3, "without a catalyst")
    say(c, 6.65, y(45) - 0.75, "with an acid", "or a base", colour=CENTRE)
    say(c, 2.55, y(0) - 0.4, "ethanal and water")
    say(c, 11.3, y(g) - 0.4, "the hydrate")
    c.arrow((9.7, y(82) - 0.2), (9.7, y(45) + 0.35), color=WARM, width=1.2)
    say(c, 9.95, y(66), "the pass comes down:", "the time is shorter", pos="right", colour=WARM)
    say(c, 10.35, y(0) + 0.85, "the valleys stay:", "the share is 55 \\%", pos="right")
