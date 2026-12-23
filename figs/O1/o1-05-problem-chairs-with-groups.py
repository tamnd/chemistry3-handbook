"""O1, Chapter 5, fig:trn-problem-menthols. Menthol and three relatives. The corner 0 has OH, 1 has the isopropyl group, 4 the methyl group."""

from _o1_05r import COST, chair, draw_chair, page, words

from chb.figlib import FULL, figure

H = 3.5
FOUR = (("menthol", "down", "up", "down"), ("neomenthol", "up", "up", "down"), ("isomenthol", "down", "up", "up"), ("neoisomenthol", "up", "up", "up"))
NAMES = ("OH", "CH(CH3)2", "CH3")
HIGH = [q[3] > 0 for q in chair()]


def cost(ways, flipped=False):
    """The sum of the costs of the upright groups, in this chair or in the other."""
    return sum(COST[n] for n, w, k in zip(NAMES, ways, (0, 1, 4), strict=True) if ((w == "up") == HIGH[k]) != flipped)


assert [(round(cost(w), 1), round(cost(w, True), 1)) for _, *w in FOUR] == [(0, 20.0), (3.6, 16.3), (7.1, 12.8), (10.8, 9.2)]


@figure("o1-05-problem-chairs-with-groups", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four chairs, each with an OH group, an isopropyl group on the next corner and a methyl group two corners away on the other side. A: all three outward. "
            "B: the OH group upright. C: the methyl group upright. D: OH and methyl upright.")
def menthols(c):
    page(c, FULL, H)
    for k, (_, *ways) in enumerate(FOUR):
        x, y = 3.1 + 6.7 * (k % 2), 6.6 - 4.3 * (k // 2)
        draw_chair(c, (x, y), {j: {w: n} for j, w, n in zip((0, 1, 4), ways, NAMES, strict=True)}, 1.05)
        words(c, x - 2.6, y + 1.3, rf"\textbf{{{'ABCD'[k]}}}")
