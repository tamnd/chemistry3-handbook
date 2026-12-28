"""Q2, Chapter 13, fig:aga-same-and-wrong. The volume of six crystals by fifteen programs, in percent from the measured one."""
from _q2_13 import CRYSTALS, CURVE, FULL, HYBRID, INK, PROGRAMS, STRUT, figure, frame, lines, num, page

OFF = {x: sorted(100 * (CURVE[p, x][0] / CURVE["measured", x][0] - 1) for p in PROGRAMS) for x in CRYSTALS}
assert all(min(v) > 0 for v in OFF.values())
assert 5 < min(OFF["Ag"]) and max(OFF["Ag"]) < 7 and 6 < min(OFF["Au"]) and max(OFF["Au"]) < 8.5


@figure("q2-13-same-and-wrong", size=(FULL, 3.0), kind="graph",
        alt="Six lines for six crystals. A black vertical line marks the measured volume. All open circles of the fifteen programs lie to the right of it: about 1 to 2 percent for magnesium, 0.6 to 1.7 for aluminium, 3 to 4 for silicon, 2.5 to 6 for copper, 5 to 7 for silver and 6 to 8 for gold.")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (-1, 9), (0, 6), (2.9, 1.1, 10.7, 6.9))
    f.axes("", "", xticks=(0, 2, 4, 6, 8), yticks=(), over=0)
    c.text((11.0, 7.25), STRUT + "15 programs, Å$^3$", pos="right", gap=-0.3, size="footnotesize", color=HYBRID)
    c.text((2.7, 7.25), STRUT + "measured, Å$^3$", pos="left", gap=0, size="footnotesize")
    for k, (x, name) in enumerate(CRYSTALS.items()):
        y = 5.5 - k
        c.segment(f(-1, y), f(9, y), color="light", width=0.6)
        for v in OFF[x]:
            c.point(f(v, y), color=HYBRID, hollow=True, r=2.2)
        h = f(0, y)[1]
        lines(c, 2.75, h + 0.2, name, num(CURVE["measured", x][0], 2), pos="left", step=0.4, size="footnotesize")
        w = [CURVE[p, x][0] for p in PROGRAMS]
        c.text((10.95, h), STRUT + f"{min(w):.2f} to {max(w):.2f}", pos="right", gap=0, size="footnotesize", color=HYBRID)
    c.segment(f(0, 0), f(0, 6), color=INK, width=2.0)
    lines(c, 6.8, 0.25, "distance from the measured volume, percent", size="footnotesize")
