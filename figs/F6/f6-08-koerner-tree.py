"""F6, Chapter 8, fig:smo-koerner-tree. From each of the three patterns with two marks to the patterns with three marks."""

from _f6_08 import FULL, GREY, INK, SOURCE, arrow, canvas, figure, pattern, ring, say

TWO = {"ortho": (0, 1), "meta": (0, 2), "para": (0, 3)}
THREE = [(0, 1, 2), (0, 1, 3), (0, 2, 4)]
NEXT = {name: sorted({pattern((*pair, k)) for k in range(6) if k not in pair}) for name, pair in TWO.items()}
assert {name: len(v) for name, v in NEXT.items()} == {"ortho": 2, "meta": 3, "para": 1}
assert sorted({p for v in NEXT.values() for p in v}) == sorted(pattern(t) for t in THREE)


@figure("f6-08-koerner-tree", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Above are three rings with two marks: ortho, meta and para. Below are three rings with three marks: three neighbours in a row; two neighbours and one apart; every second place. Two arrows start at ortho, three at meta and one at para.")
def tree(c):
    canvas(c, FULL, 2.75)
    xs = {"ortho": 3.2, "meta": 7.2, "para": 11.2}
    below = {pattern(t): (3.2 + 4.0 * k, t) for k, t in enumerate(THREE)}
    for name, x in xs.items():
        ring(c, x, 5.35, 0.7, dict.fromkeys(TWO[name], "Br"), disc=0.22)
        say(c, x + 1.05, 5.55, name, pos="right", color=SOURCE)
        say(c, x + 1.05, 5.13, rf"\textbf{{{len(NEXT[name])}}}", pos="right", color=SOURCE)
        for p in NEXT[name]:
            u = below[p][0]
            arrow(c, (x + 0.16 * (u > x) * 1.5 - 0.16 * (u < x) * 1.5, 4.32), (u - 0.18 * (u - x) / 4, 2.6), INK)
    for x, t in below.values():
        ring(c, x, 1.55, 0.7, dict.fromkeys(t, "Br"), disc=0.22)
    for (x, _), words in zip(below.values(), ("three in a row", "steps 1, 2, 3", "every second place"), strict=True):
        say(c, x, 0.25, words)
    say(c, 0.05, 5.35, "two marks", pos="right", color=GREY)
    say(c, 0.05, 1.55, "three marks", pos="right", color=GREY)
