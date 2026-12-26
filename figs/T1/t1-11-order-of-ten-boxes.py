"""T1, Chapter 11, Section 1. The mill for old paper: the order of its ten boxes, found by the two rules of the text."""

from _t1 import BACK, ROUND, page, tint, words
from _t1_11 import badge, mill

from chb.figlib import FULL, figure

H = 3.55
NEEDS = dict(A="", B="AD", C="B", D="C", E="D", F="EH", G="F", H="FG", I="G", J="I")


def order(needs):
    """The two rules: strike out what is ready; else walk backwards until a box comes twice, and take the loop as one box."""
    done, turns = set(), []
    group = {k: k for k in needs}                                        # the big box to which each box belongs
    while len(done) < len(needs):
        big = {}
        for k in needs:
            big.setdefault(group[k], set()).add(k)
        waits = {g: {group[n] for k in m for n in needs[k] if n not in done} - {g} for g, m in big.items() if not m <= done}
        ready = sorted((g for g, w in waits.items() if not w), key=lambda g: min(big[g]))
        if ready:
            turns.append("".join(sorted(big[ready[0]])))
            done |= big[ready[0]]
            continue
        way = [next(iter(sorted(waits)))]
        while way.count(way[-1]) < 2:
            way.append(sorted(waits[way[-1]])[0])
        loop = way[way.index(way[-1]):]
        for k in needs:
            if group[k] in loop:
                group[k] = loop[-1]
    return turns


assert order(NEEDS) == ["A", "BCD", "E", "FGH", "I", "J"]
assert order({**NEEDS, "B": "ADH"}) == ["A", "BCDEFGH", "I", "J"]
assert order({**NEEDS, "F": "E", "C": "BH"}) == ["A", "BCDEFGH", "I", "J"]


@figure("t1-11-order-of-ten-boxes", size=(FULL, H), kind="drawing",
        alt="The ten boxes of the mill. Upper row: A shred, B soak, C sieve, D thicken, E blend. Lower row from right to left: F spread, G press, I dry, J wind, with H tank below F and G. A band lies round B, C and D, and another one round F, G and H. The turns are: A 1, the band of B, C and D 2, E 3, the band of F, G and H 4, I 5, J 6.")
def way(c):
    page(c, FULL, H)
    xs, y1, y2, y3 = (1.55, 4.1, 6.65, 9.2, 11.95), 6.2, 3.3, 1.25
    for x0, b0, x1, b1 in ((xs[1] - 1.05, y1 - 0.75, xs[3] + 1.05, y1 + 1.6), (xs[3] - 1.05, 0.5, 13.3, y2 + 0.8)):
        c.rounded_rect(x0, b0, x1, b1, 0.3, color=ROUND, width=1.2, dash="dashed", fill=tint(ROUND, 0.9), layer=BACK)
    at = mill(c, xs, y1, y2, y3)
    for k, n in (("A", 1), ("E", 3), ("I", 5), ("J", 6)):
        badge(c, at[k][0] - 0.78, at[k][1] + 0.62, n)
    badge(c, xs[1] - 1.05, y1 + 1.6, 2)
    badge(c, xs[3] - 1.05, y2 + 0.8, 4)
    words(c, 3.2, 1.55, ["The circles count the turns.", "A loop is solved as one box."], colour="mutedtext")
    words(c, xs[2], y1 + 1.2, "water", colour=ROUND)
