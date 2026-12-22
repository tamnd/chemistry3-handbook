"""P2, Chapter 8, fig:pro-count-the-constant. The constant of a weak acid counted from the two boxes of fig:pro-strong-weak-grid."""

from _p2_08 import PROTON

from chb.figlib import FULL, figure, tint

GREY = "#C9CED6"
BOXES = (("before", 20, 5), ("after more water", 3, 2))          # whole molecules, split ones
assert [s * s / w for _, w, s in BOXES] == [1.25, 4 / 3] and 5 / 25 == 0.2 and 2 / 5 == 0.4


@figure("p2-08-count-the-constant", size=(FULL, 1.9), kind="particles",
        alt="Two fractions made of particles. Before, five oxonium ions times five ions of the base stand over twenty whole molecules, and "
            "that is 1.25. After more water, two times two stand over three, and that is 1.33. The split part went from 20 to 40 percent.")
def count_the_constant(c):
    def ion(x, y, sign):
        c.circle((x, y), 0.3, n=36, fill=tint(PROTON, 0.25) if sign > 0 else GREY, width=0.8)
        c.segment((x - 0.14, y), (x + 0.14, y), width=1.1)
        if sign > 0:
            c.segment((x, y - 0.14), (x, y + 0.14), width=1.1)

    def whole(x, y):
        c.circle((x - 0.08, y), 0.24, n=30, fill=GREY, width=0.6)
        c.circle((x + 0.22, y), 0.14, n=24, fill=tint(PROTON, 0.25), width=0.6)
    for k, (name, n, s) in enumerate(BOXES):
        x0, half = 11.0 * k, 3.5
        for j in range(s):
            step = 0.66
            ion(x0 + half - 0.55 - step * j, 4.0, +1)
            ion(x0 + half + 0.55 + step * j, 4.0, -1)
        c.label((x0 + half, 4.0), r"\times", pos="center")
        c.segment((x0 + 0.1, 3.3), (x0 + 2 * half - 0.1, 3.3), width=1.0)
        per = 10 if n > 10 else n
        for j in range(n):
            whole(x0 + half + 0.66 * (j % per - (per - 1) / 2), 2.6 - 0.75 * (j // per))
        c.label((x0 + 7.2, 3.3), rf"= {s * s / n:.2f}", pos="right", gap=0)
        c.text((x0 + half, 5.4), name, pos="center")
        c.text((x0 + half, 0.7), rf"{100 * s // (n + s)}\,\% split", pos="center")
