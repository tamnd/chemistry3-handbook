"""F6, Chapter 10, fig:dye-three-ways. Direct, with a clamp of metal, and as a grain that is caught in the fibre. The still picture of mordant-lets-hold."""

from _f6_10 import BLUE, FULL, GREY, INK, MADDER, SLIP, VIOLET, bold, box, figure, page, rect, say, tint

GROUND, EDGE = "#F3E9D2", "#8B7B5E"


@figure("f6-10-three-ways-to-hold", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three frames with a fibre at the left edge of each. First: violet balls touch the fibre directly. Second: orange squares sit in the fibre, and red balls sit on the squares. Third: small pale balls go into a hollow of the fibre and, "
            "inside it, become large blue grains that are wider than the opening.")
def three_ways(c):
    page(c, FULL, 2.6)
    names = (("fibre and dye", "violet on silk"), ("with a clamp", "madder on cotton"), ("caught as a grain", "indigo"))
    for k, (name, case) in enumerate(names):
        x0 = 0.05 + 4.52 * k
        box(c, x0, 1.2, x0 + 4.32, 5.75, GREY, "#F1F7FB", 1.0)
        say(c, x0 + 2.16, 6.2, bold(name), size="small")
        say(c, x0 + 2.16, 0.8, case, color=GREY)
        if k < 2:
            rect(c, x0 + 0.05, 1.25, x0 + 1.5, 5.7, EDGE, GROUND, 1.2)
            say(c, x0 + 0.75, 1.62, "fibre", color=GREY)
        for y in (2.3, 3.45, 4.6):
            if k == 0:
                c.circle((x0 + 1.86, y), 0.35, n=48, color=INK, fill=tint(VIOLET, 0.35), width=1.1)
            if k == 1:
                rect(c, x0 + 1.15, y - 0.27, x0 + 1.95, y + 0.27, SLIP, tint(SLIP, 0.55), 1.3)
                c.circle((x0 + 2.31, y), 0.35, n=48, color=INK, fill=tint(MADDER, 0.3), width=1.1)
    say(c, 3.4, 3.45, ["dye"], color=VIOLET)
    c.segment((2.28, 3.45), (3.1, 3.45), color=VIOLET, width=0.8)
    x0 = 4.57
    say(c, x0 + 3.6, 3.45, "dye", color=MADDER)
    c.segment((x0 + 2.7, 3.45), (x0 + 3.28, 3.45), color=MADDER, width=0.8)
    say(c, x0 + 3.1, 5.25, "metal", color=SLIP)
    c.segment((x0 + 1.75, 4.9), (x0 + 2.6, 5.2), color=SLIP, width=0.8)
    x0 = 9.09
    c.path([(x0 + 2.75, 5.7), (x0 + 2.75, 3.85), (x0 + 2.35, 3.85), (x0 + 2.1, 4.75), (x0 + 0.7, 4.75), (x0 + 0.7, 2.2), (x0 + 2.1, 2.2), (x0 + 2.35, 3.1), (x0 + 2.75, 3.1), (x0 + 2.75, 1.25), (x0 + 0.05, 1.25),
            (x0 + 0.05, 5.7)], closed=True, color=EDGE, fill=GROUND, width=1.2)
    say(c, x0 + 1.4, 1.62, "fibre", color=GREY)
    for u, v in ((4.0, 3.55), (3.6, 3.25), (3.2, 3.62)):
        c.circle((x0 + u, v), 0.14, n=30, color=BLUE, fill="white", width=1.1)
    c.arrow((x0 + 2.9, 3.4), (x0 + 2.2, 3.4), color=BLUE, width=1.3)
    for u, v in ((1.22, 4.1), (1.22, 2.95)):
        c.polygon([(x0 + u - 0.45, v - 0.2), (x0 + u - 0.2, v + 0.42), (x0 + u + 0.35, v + 0.36), (x0 + u + 0.48, v - 0.15), (x0 + u + 0.1, v - 0.44)], color=INK, fill=tint(BLUE, 0.2), width=1.1)
    say(c, x0 + 3.52, 4.45, ["goes in", "dissolved"], color=BLUE)
    say(c, x0 + 3.52, 2.65, ["cannot", "come out"], color=BLUE)
    say(c, 6.7, 0.3, "One question for all three: what is left after ten washings?", color=GREY)
