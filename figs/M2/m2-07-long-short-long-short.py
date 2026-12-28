"""M2, Chapter 7, fig:rtb-long-short. A chain with equal links, the same chain with pairs, and the two orbitals that decide."""

from _m2_bands import ANTI, BACK, BOND, COPPER, FULL, beads, figure, page, say, tint

STEP, SHORT = 1.0, 0.78
PAIRS = [i * STEP + (0.11 if i % 2 == 0 else -0.11) for i in range(8)]
assert abs((PAIRS[1] - PAIRS[0]) - SHORT) < 1e-9 and abs((PAIRS[2] - PAIRS[1]) - (2 - SHORT)) < 1e-9


@figure("m2-07-long-short-long-short", size=(FULL, 3.2), kind="drawing",
        alt="Four rows. Row 1: eight atoms with equal links. Row 2: the same length, but the atoms stand in pairs, with a strong short link inside each pair and a weak long link "
            "between pairs. Row 3: like signs inside the pairs, unlike signs between them: this orbital goes down. Row 4: unlike signs inside the pairs, like signs between "
            "them: this orbital goes up.")
def rows(c):
    page(c, FULL, 3.2)
    x0 = 0.75
    for y, xs in ((7.2, [i * STEP for i in range(8)]), (5.4, PAIRS)):
        for i in range(7):
            strong = xs[i + 1] - xs[i] < 0.9
            weak = xs[i + 1] - xs[i] > 1.1
            c.segment((x0 + xs[i], y), (x0 + xs[i + 1], y), color="ink", width=3.4 if strong else 0.9 if weak else 2.0)
        for x in xs:
            c.circle((x0 + x, y), 0.24, color=COPPER, width=0.8, fill=tint(COPPER, 0.55))
    c.path([(x0 + 2, 6.7), (x0 + 3, 6.7)], color="ink", width=0.8, arrow="<->")
    c.label((x0 + 2.5, 6.66), "a", pos="below", gap=2)
    c.label((x0 + 2.5, 5.75), r"\beta_1", pos="above", gap=0)
    c.label((x0 + 3.5, 5.75), r"\beta_2", pos="above", gap=0)
    say(c, 8.6, 7.2, "equal links, equal steps", pos="right")
    say(c, 8.6, 5.61, "short and strong, long and weak:", "the chain is as long as before", pos="right")
    for y, signs, ink, words in ((3.5, [1, 1, -1, -1] * 2, BOND, ("like signs on the strong links:", "this one goes down")),
                                 (1.5, [1, -1, -1, 1] * 2, ANTI, ("unlike signs on the strong links:", "this one goes up"))):
        for i in range(7):
            strong = i % 2 == 0
            c.segment((x0 + PAIRS[i], y), (x0 + PAIRS[i + 1], y), color="ink", width=3.4 if strong else 0.9, layer=BACK)
        for x, v in zip(PAIRS, signs, strict=True):
            beads(c, x0 + x, y, [v], r=0.33, line=False)
        say(c, 8.6, y + 0.21, *words, pos="right", color=ink)
