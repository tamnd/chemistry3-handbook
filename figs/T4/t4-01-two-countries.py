"""T4, Chapter 1, Section 3. Dyes from coal tar in four countries, 1878 (gardner1915, pages 58, 59 and 223)."""

from _t4_01 import BACK, FULL, GREY, MASS, RIGHT, figure, page, rect, says, tint, words

H = 3.0
LAND = [("Germany", 2.0, 17, 84), ("England", 0.45, 6, 31), ("France", 0.35, 5, None), ("Switzerland", 0.35, 4, None)]
assert round(sum(v for _, v, _, _ in LAND), 2) == 3.15 and round(100 * 2.0 / 3.15) == 63


@figure("t4-01-two-countries", size=(FULL, H), kind="graph",
        alt="A table with four columns. Value in 1878: Germany 2.0 million pounds, England 0.45, France 0.35, Switzerland 0.35, drawn as bars. Works: 17, 6, about 5 and 4, drawn as small chimneys. Share of fully trained chemists in 1902: Germany 84 percent, Britain 31 percent, no numbers for the other two.")
def way(c):
    page(c, FULL, H)
    xs = [4.3, 7.0, 9.5, 12.0]
    c.rounded_rect(0.1, 1.95, 13.35, 3.35, 0.1, color=None, width=0, fill=tint(GREY, 0.92), layer=BACK)
    words(c, 0.3, 5.0, ["value in 1878,", "million pounds"], pos="right")
    words(c, 0.3, 2.65, ["works", "in 1878"], pos="right")
    words(c, 0.3, 1.2, ["fully trained", "chemists in 1902"], pos="right")
    k = 1.25
    c.segment((3.2, 3.9), (13.1, 3.9), width=1.0)
    for x, (name, v, n, s) in zip(xs, LAND):
        words(c, x, 7.25, name)
        rect(c, x - 0.6, 3.9, x + 0.6, 3.9 + k * v, width=0.9, fill=tint(MASS, 0.25))
        words(c, x, 3.9 + k * v + 0.25, f"{v:g}" if v != 2 else "2.0")
        for j in range(n):
            i, r = j % 9, j // 9
            u, w = x + 0.24 * (i - (min(n - 9 * r, 9) - 1) / 2), 2.5 - 0.42 * r
            c.path([(u - 0.07, w), (u + 0.07, w), (u + 0.045, w + 0.32), (u - 0.045, w + 0.32)], closed=True, color="ink", width=0.7, fill=tint(GREY, 0.3))
        words(c, x, 3.1, ("about 5" if name == "France" else str(n)))
        if s:
            rect(c, x - 0.95, 1.1, x + 0.95, 1.4, width=0.8, fill="#ffffff")
            rect(c, x - 0.95, 1.1, x - 0.95 + 1.9 * s / 100, 1.4, width=0.8, fill=tint(RIGHT, 0.25))
            words(c, x, 0.8, rf"{s} \%" + (" (Britain)" if name == "England" else ""))
        else:
            words(c, x, 1.2, "?", colour=GREY)
    says(c, 13.2, 0.3, "counted and estimated by people of the trade")
