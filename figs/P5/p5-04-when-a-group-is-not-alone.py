"""P5, Chapter 4, fig:shk-not-alone. The two stretches of carbon dioxide and of water, beside the level of a single bond."""

from _p5_04 import (
    BACK,
    FULL,
    GREY,
    SHAKE,
    Frame,
    atom,
    figure,
    math,
    page,
    say,
    says,
    upright,
)

H = 3.1


def dance(c, x, y, middle, end, angle, together):
    """A molecule of three atoms and the arrows of one stretch: both bonds longer at once, or one longer and one shorter."""
    long = 0.95 if end == "O" else 0.75
    for s in (-1, 1):
        a = math.radians(angle)
        u = (s * math.sin(a / 2), -math.cos(a / 2))
        p = (x + long * u[0], y + long * u[1])
        c.segment((x, y), p, color=GREY, width=1.8, layer=BACK)
        atom(c, *p, end, 0.24 if end == "O" else 0.19)
        way = 1 if together or s > 0 else -1
        q = 0.3 if way > 0 else 0.85
        r = 0.85 if way > 0 else 0.3
        c.arrow((p[0] + q * u[0], p[1] + q * u[1]), (p[0] + r * u[0], p[1] + r * u[1]), color=SHAKE, width=1.4)
    atom(c, x, y, middle, 0.26)


@figure("p5-04-when-a-group-is-not-alone", size=(FULL, H), kind="drawing",
        alt="Two pairs of dances. Left, carbon dioxide: one level for a single C=O, computed at 1957, splits into two, 1333 for the dance in which both bonds get longer together and 2349 for the dance in which one gets longer and the other shorter. Right, water: the two levels 3657 and 3756 stay close to the level of a single O-H, computed at 3707.")
def draw(c):
    page(c, FULL, H)
    for x0, name, low, high, one, word, y0, atoms, angle in ((1.0, "carbon dioxide", 1333, 2349, 1957, "one C=O", 1100, ("C", "O"), 180), (8.0, "water", 3657, 3756, 3707, "one O-H", 3050, ("O", "H"), 104.5)):
        f = Frame(c, (0, 1), (y0, y0 + 1450), (x0, 0.95, x0 + 5.0, 6.2))
        ticks = (1200, 1600, 2000, 2400) if x0 < 2 else (3200, 3600, 4000, 4400)
        upright(c, f, ticks, "wavenumber, cm⁻¹")
        a, b = f(0.02, one), f(0.29, one)
        c.segment(a, b, color=GREY, width=1.6)
        say(c, a[0], a[1] - 0.3, word, color=GREY)
        for v, together in ((low, True), (high, False)):
            p, q = f(0.36, v), f(0.5, v)
            c.segment(b, p, color=GREY, width=0.7, dash="dashed")
            c.segment(p, q, color=SHAKE, width=2.0)
            down = -0.27 if together else 0.27
            say(c, p[0], p[1] + down, str(v), color=SHAKE)
            y = f(0, v)[1] if x0 < 2 else (2.2 if together else 5.0)
            dance(c, x0 + (4.35 if x0 < 2 else 4.15), y, *atoms, angle, together)
        say(c, x0 + 2.4, 7.3, name, pos="center", size="normalsize")
    says(c, 13.3, 0.2, "measured levels in orange, computed ones in grey, the arrows drawn")
