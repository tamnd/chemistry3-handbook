"""Q1, Chapter 6, fig:spi-two-marbles-two-electrons. Four ways for two marbles in two bowls, three for two things without names, one if they never share."""

from _q1_06 import BACK, FULL, GREY, INK, PLUS, math, page, text, tint

from chb.figlib import figure

H = 2.6
WAYS = [(i, j) for i in (0, 1) for j in (0, 1)]                      # the bowl of marble 1 and the bowl of marble 2
SAME = sorted({tuple(sorted(w)) for w in WAYS})
APART = [w for w in SAME if w[0] != w[1]]
assert (len(WAYS), len(SAME), len(APART)) == (4, 3, 1)


def bowls(c, x, y, things):
    """Two bowls beside each other; `things` has for each bowl the names of what is in it."""
    for b, names in enumerate(things):
        u = x + 1.25 * b
        c.path([(u + 0.5 * math.cos(t * math.pi / 180), y + 0.42 * math.sin(t * math.pi / 180)) for t in range(180, 361, 6)], closed=True, color=GREY, fill=tint(GREY, 0.8), width=1.0, layer=BACK)
        for k, n in enumerate(names):
            d = (k - (len(names) - 1) / 2) * 0.44
            dark = n == "2"
            c.circle((u + d, y + 0.02), 0.2, n=40, color=INK if n else PLUS, fill=(INK if dark else "white") if n else tint(PLUS, 0.6), width=0.9)
            if n:
                c.text((u + d, y + 0.02), n, pos="center", gap=0, size="scriptsize", color="white" if dark else INK)


@figure("q1-06-two-marbles-two-electrons", size=(FULL, H), kind="drawing",
        alt="Two marbles with the numbers 1 and 2 and two bowls: both left, both right, and two ways with one in each bowl. Two dots without numbers: both left, both right, one in each. "
            "Two dots that never share a bowl: only one in each.")
def ways(c):
    page(c, FULL, H)
    for x, title, n in ((2.2, "marbles with names", "4 ways"), (6.75, "no names", "3 ways"), (11.3, "no names, never together", "1 way")):
        text(c, x, 6.2, title, INK)
        text(c, x, 0.5, n, INK, size="normalsize")
    y = [5.2, 4.1, 3.0, 1.9]
    for (i, j), v in zip([(0, 0), (1, 1), (0, 1), (1, 0)], y):
        bowls(c, 1.575, v, [[m for m, b in (("1", i), ("2", j)) if b == k] for k in (0, 1)])
    for (i, j), v in zip([(0, 0), (1, 1), (0, 1)], y):
        bowls(c, 6.125, v, [[""] * [i, j].count(k) for k in (0, 1)])
    bowls(c, 10.675, y[2], [[""], [""]])
    for x in (4.45, 9.0):
        c.segment((x, 1.0), (x, 6.0), color=tint(GREY, 0.6), width=0.6)
