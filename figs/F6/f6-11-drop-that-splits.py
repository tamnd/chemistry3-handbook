"""F6, Chapter 11, fig:irb-drop. The drop of 1939: a neutron comes, the drop swings, gets a waist, and two parts fly apart."""

from _f6_11 import FULL, GREY, INK, RED, SOURCE, arrow, bold, figure, math, page, say, tint

VIEW = tint(SOURCE, 0.72)


def drop(c, x, y, long, waist, tilt=0.0):
    """The outline of a drop: a circle that is drawn out by long and has a waist. tilt makes the left end larger."""
    pts = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        u = math.cos(t)
        h = math.sin(t) * (1 - waist * math.exp(-((u - 0.12) / 0.38) ** 2)) * (1 - tilt * u)
        pts.append((x + 0.95 * long * u, y + 0.95 * h / long**0.5))
    c.polygon(pts, color=SOURCE, fill=VIEW, width=1.4)


@figure("f6-11-drop-that-splits", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="Four pictures of a drop. First: a small grey ball, a neutron, comes to a round drop with the number 92. Second: the drop is long. Third: it has a waist. Fourth: two round parts fly apart, the larger with 56, barium, and the smaller with 36, krypton.")
def splits(c):
    page(c, FULL, 1.95)
    y = 2.9
    c.circle((0.25, y), 0.12, n=30, color=INK, fill=GREY)
    arrow(c, (0.42, y), (0.95, y), GREY, 1.3)
    drop(c, 2.05, y, 1.0, 0.0)
    drop(c, 4.75, y, 1.25, 0.12)
    drop(c, 7.55, y, 1.36, 0.62, 0.08)
    c.circle((10.75, y), 0.78, n=60, color=SOURCE, fill=VIEW, width=1.4)
    c.circle((12.25, y), 0.62, n=60, color=SOURCE, fill=VIEW, width=1.4)
    arrow(c, (9.9, y), (9.45, y), RED, 1.6)
    arrow(c, (12.95, y), (13.4, y), RED, 1.6)
    for x, n in ((2.05, "92"), (4.75, "92"), (7.55, "92")):
        say(c, x, 1.5, bold(n), size="small")
    say(c, 10.75, 1.5, bold("56"), size="small")
    say(c, 11.52, 1.5, "+", size="small")
    say(c, 12.25, 1.5, bold("36"), size="small")
    say(c, 0.05, 4.2, "a neutron", pos="right", color=GREY)
    for x, w in ((2.05, "uranium"), (4.75, "it swings"), (7.55, "a waist"), (10.75, "barium"), (12.25, "krypton")):
        say(c, x, 0.95, w)
    say(c, 6.73, 0.3, "the charge of the nucleus is kept: 92 = 56 + 36", color=GREY)
