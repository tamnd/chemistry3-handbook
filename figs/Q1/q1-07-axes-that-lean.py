"""Q1, Chapter 7, fig:gue-lean. Two functions as arrows of the length one, and the shadow of the second on the first."""

from _q1_07 import FULL, GAIN, INK, KINETIC, MINUS, PLUS, math, np, page, text

from chb.figlib import figure

H = 2.6
S = (2 * math.sqrt(0.2 * 1.3) / 1.5) ** 1.5
UP = math.sqrt(1 - S * S)
ANGLE = math.degrees(math.acos(S))
assert round(S, 3) == 0.561 and round(UP, 3) == 0.828 and round(ANGLE) == 56


@figure("q1-07-axes-that-lean", size=(FULL, H), kind="graph",
        alt="Two arrows of the length one from one point, with 56 degrees between them. The first lies flat. The shadow of the second on the first is 0.561 long, and its tip stands 0.828 over the first arrow. At the right: "
            "no overlap is a right angle, and an overlap of one is one arrow on the other.")
def lean(c):
    page(c, FULL, H)
    o, r = np.array([1.0, 1.55]), 4.3
    tip = o + r * np.array([S, UP])
    foot = o + (r * S, 0)
    c.arc(o, r, 0, 90, color="light", width=0.8)
    c.arrow(o, o + (r, 0), color=PLUS, width=2.0)
    c.arrow(o, tip, color=MINUS, width=2.0)
    c.segment(tip, foot, color=GAIN, width=1.5, dash="dashed")
    c.right_angle(foot, tip, o)
    low = o + (0, -0.22)
    c.segment(low, low + (r * S, 0), color=KINETIC, width=2.6)
    text(c, *(low + (r * S / 2, 0)), "shadow $S = 0.561$", INK, "below", gap=5)
    text(c, *(o + (r, 0)), r"$\phi_1$", PLUS, "right", gap=4)
    text(c, *tip, r"$\phi_2$", MINUS, "above", gap=4)
    text(c, *((tip + foot) / 2), "0.828", INK, "right", gap=5)
    c.arc(o, 0.75, 0, ANGLE, color=INK, width=0.7)
    text(c, *(o + 0.8 * np.array([math.cos(math.radians(28)), math.sin(math.radians(28))])), "56°", INK, "right", gap=2)
    for x, a, top, low in ((7.7, 90, "$S = 0$", "no overlap"), (10.7, 3, "$S = 1$", "one function twice")):
        p = np.array([x, 2.4])
        c.arrow(p, p + (1.8, 0), color=PLUS, width=1.7)
        c.arrow(p, p + 1.8 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]), color=MINUS, width=1.7)
        if a == 90:
            c.right_angle(p, p + (1, 0), p + (0, 1))
        text(c, x + 0.9, 4.9, top, INK)
        text(c, x + 0.9, 1.65, low, INK)
