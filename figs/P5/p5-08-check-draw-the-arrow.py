"""P5, Chapter 8, fig:fcp-check-arrow. Two invented valleys and three arrows, one of them right."""

from _p5_08 import FULL, GREY, TURN, Frame, figure, morse, np, page, say, says, spring, tint

WIDE, H = 0.9 * FULL, 2.95


@figure("p5-08-check-draw-the-arrow", size=(WIDE, H), kind="graph",
        alt="Two invented valleys. The upper one has its floor further to the right. Below, a cloud lies in the lower valley. Three arrows begin in the middle of the cloud. A leans to the right and ends on the floor of the upper valley. B goes straight up and ends on its inner wall. C leans to the left.")
def draw(c):
    page(c, WIDE, H)
    f = Frame(c, (0, 10), (0, 10), (0.9, 0.95, 11.6, 7.1))
    x = np.linspace(0, 10, 500)
    low, high = 0.6 + morse(x, 3.4, 3.0, 0.55), 5.4 + morse(x, 3.6, 4.9, 0.55)
    for u, colour in ((low, "ink"), (high, "ink")):
        keep = u < 9.9
        c.path([f(a, b) for a, b in zip(x[keep], u[keep], strict=True)], color=colour, width=1.6)
    base = 0.95
    t = np.linspace(1.75, 4.25, 120)
    d = spring(0, (t - 3.0) / 0.42) ** 2
    c.path([f(a, base + 2.3 * b) for a, b in zip(t, d, strict=True)], closed=True, color=TURN, width=1.0, fill=tint(TURN, 0.7))
    top = 5.4 + float(morse(3.0, 3.6, 4.9, 0.55))
    for end, name, side in (((4.9, 5.42), "A", 0.35), ((3.0, top), "B", 0.28), ((1.35, 7.4), "C", -0.35)):
        c.arrow(f(3.0, 1.35), f(*end), width=1.5)
        a, b = f(3.0, 1.35), f(*end)
        p = a + 0.72 * (b - a)
        say(c, p[0] + side, p[1], name, pos="center", size="large")
    c.arrow((0.9, 0.95), (11.7, 0.95), width=0.9)
    c.arrow((0.9, 0.95), (0.9, 7.2), width=0.9)
    say(c, 11.6, 0.55, "length of the bond", pos="left", color="mutedtext")
    say(c, 1.05, 7.2, "energy", color="mutedtext")
    say(c, 9.0, 2.25 + 0.2, "lower state", color=GREY)
    say(c, 9.0, 5.75, "upper state", color=GREY)
    says(c, 4.0, 0.3, "invented valleys")
