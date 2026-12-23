"""P4, Chapter 10, fig:whl-dial. Three settings of branches and ends for each carrier."""

from _p4_10 import BACK, FORWARD, FULL, GREY, math, np, page, tint

from chb.figlib import figure

SETS = ((1.0, 2.0), (1.9, 2.0), (2.1, 2.0))
LEVEL = [1 / (e - b) if e > b else None for b, e in SETS]
assert [v and round(v) for v in LEVEL] == [1, 10, None]


@figure("p4-10-difference-dial", size=(FULL, 2.85), kind="drawing",
        alt="Three settings. Branches 1 and ends 2: the difference is minus 1 and the level is 1. Branches 1.9 and ends 2: the difference is minus "
            "0.1 and the level is 10. Branches 2.1 and ends 2: the difference is 0.1 and there is no level.")
def dial(c):
    page(c, FULL, 2.85)
    for i, ((b, e), level) in enumerate(zip(SETS, LEVEL, strict=True)):
        x0 = 0.1 + 4.6 * i
        colour = FORWARD if level else BACK
        c.rounded_rect(x0, 0.15, x0 + 4.05, 7.0, 0.15, color="light", fill="white", width=0.8)
        for k, (v, shade, words) in enumerate(((b, BACK, "branches"), (e, GREY, "ends"))):
            y = 6.35 - 0.95 * k
            c.text((x0 + 0.2, y), words, pos="right", gap=0, color=shade)
            c.polygon([(x0 + 1.85, y - 0.2), (x0 + 1.85 + 0.62 * v, y - 0.2), (x0 + 1.85 + 0.62 * v, y + 0.2), (x0 + 1.85, y + 0.2)],
                      color=shade, fill=tint(shade, 0.45), width=0.7)
            c.text((x0 + 3.9, y), f"{v:g}", pos="left", gap=0, color=shade)
        p, r = (x0 + 2.02, 2.75), 1.25                                       # a dial: middle is zero, left negative
        c.path([(p[0] + r * math.cos(a), p[1] + r * math.sin(a)) for a in np.linspace(math.pi, 0, 60)], width=1.0)
        for a in (180, 90, 0):
            u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            c.segment((p[0] + 0.9 * r * u[0], p[1] + 0.9 * r * u[1]), (p[0] + r * u[0], p[1] + r * u[1]), width=1.0)
        c.text((p[0], p[1] + r + 0.28), "0", pos="center")
        turn = 90 - 90 * math.copysign(abs(b - e) ** 0.5, b - e)              # the needle opens near zero so that 0.1 shows
        c.arrow(p, (p[0] + 0.95 * r * math.cos(math.radians(turn)), p[1] + 0.95 * r * math.sin(math.radians(turn))), color=colour, width=2.0)
        c.label((p[0], 1.95), f"\\varphi = {b - e:.2g}", pos="center", color=colour)
        c.text((p[0], 1.1), f"the level is {level:.0f}" if level else "there is no level", pos="center", color=colour)
