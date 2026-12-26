"""P5, Chapter 3, fig:rgd-turns-and-stretches. Hydrogen chloride as two balls on a spring, in a slow and in a fast turn."""

from _p5_03 import FULL, GREY, SHAKE, TURN, atom, figure, math, page, say, says

from chb.figlib.physics import spring

H = 2.2


@figure("p5-03-turns-and-stretches", size=(FULL, H), kind="structure",
        alt="Two molecules of hydrogen chloride with a spring as bond. The left one turns slowly, with a short arrow as a bow, and its spring is short. The right one turns fast, with a long arrow, and its spring is clearly longer.")
def draw(c):
    page(c, FULL, H)
    y = 2.7
    for x, length, name, sweep, low in ((3.3, 1.75, "a slow turn, $J$ = 1", 16, "the bond is short"), (10.0, 2.75, "a fast turn, $J$ = 11", 42, "the bond is longer")):
        cl, h = (x - 0.06 * length, y), (x + 0.94 * length, y)
        spring(c, (cl[0] + 0.3, y), (h[0] - 0.22, y), 7, 0.3, 0.12)
        atom(c, *cl, "Cl", r=0.42)
        atom(c, *h, "H", r=0.26)
        r = 0.94 * length + 0.4
        c.path([(x + r * math.cos(math.radians(10 + sweep * k / 30)), y + r * math.sin(math.radians(10 + sweep * k / 30))) for k in range(31)], color=TURN, width=1.6, arrow="->")
        c.segment((cl[0], y - 0.65), (cl[0], y - 1.15), color="light", width=0.8)
        c.segment((h[0], y - 0.45), (h[0], y - 1.15), color="light", width=0.8)
        c.arrow((cl[0], y - 1.0), (h[0], y - 1.0), color=SHAKE, width=1.0, both=True)
        say(c, (cl[0] + h[0]) / 2, y - 1.4, low, pos="center", color=SHAKE)
        say(c, x + 0.44 * length, 0.75, name, pos="center", size="normalsize")
    c.segment((6.4, 0.6), (6.4, 5.0), color=GREY, width=0.6)
    says(c, 13.2, 0.3, "drawn, much too large")
