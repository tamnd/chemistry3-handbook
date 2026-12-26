"""P5, Chapter 3, fig:rgd-many-directions. The 2J + 1 directions of the angular momentum for J = 0 to 3."""

from _p5_03 import FULL, GREY, TURN, figure, math, page, say

H = 2.75
UNIT = 0.78


@figure("p5-03-many-directions", size=(FULL, H), kind="drawing",
        alt="Four groups of arrows that start from one point beside an upright axis. J = 0 has no arrow, only a point; J = 1 has three arrows, J = 2 five and J = 3 seven. In each group the arrows have the same length and point to heights that differ by one step.")
def draw(c):
    page(c, FULL, H)
    y = 3.75
    for j, x in enumerate((1.0, 3.4, 6.5, 10.3)):
        size = UNIT * math.sqrt(j * (j + 1))
        c.segment((x, y - max(size, 0.6) - 0.1), (x, y + max(size, 0.6) + 0.1), color=GREY, width=0.8, dash="dashed")
        if j:
            c.arc((x, y), size, -90, 90, color="light", width=0.8)
        for m in range(-j, j + 1):
            h = UNIT * m
            tip = (x + math.sqrt(size * size - h * h), y + h)
            if j:
                c.segment((x, y + h), tip, color="light", width=0.7)
                c.arrow((x, y), tip, color=TURN, width=1.6)
        c.circle((x, y), 0.07, fill="ink", color="ink")
        mid = x + size / 2
        say(c, mid, 0.72, f"$J = {j}$", pos="center", size="normalsize")
        say(c, mid, 0.28, "1 state" if j == 0 else f"{2 * j + 1} states", pos="center", color="mutedtext")
