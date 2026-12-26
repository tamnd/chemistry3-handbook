"""F6, Chapter 8, fig:smo-answer-tree. The six acids and the three bases of the puzzle, with the count of the lines."""

from _f6_08 import FULL, GREY, INK, SOURCE, canvas, figure, itertools, pattern, polar, ring, say

# places of the two amino groups when the acid group is at the top (place 0)
ACIDS = [p for p in itertools.combinations(range(1, 6), 2)]
KIND = {(0, 1): "ortho", (0, 2): "meta", (0, 3): "para"}
SIX = sorted({min(p, tuple(sorted(6 - k for k in p))) for p in ACIDS})
assert len(SIX) == 6
GROUPS = {name: [p for p in SIX if KIND[pattern(p)] == name] for name in ("meta", "ortho", "para")}
assert [len(v) for v in GROUPS.values()] == [3, 2, 1]
DRAWN = {(1, 3): (3, 5), (1, 4): (2, 5)}                     # the mirror image of a ring is the same ring, and here it leaves more room
assert all(tuple(sorted(6 - k for k in p)) == q for p, q in DRAWN.items())
MELT = {"meta": 63, "ortho": 99, "para": 140}


@figure("f6-08-answer-tree", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Six rings above, each with COOH at the top and two NH2: three of them lead with lines to the base that melts at 63 degrees, meta; two lead to the base that melts at 99 degrees, ortho; one leads to the base that melts at 140 degrees, para.")
def tree(c):
    canvas(c, FULL, 2.75)
    xs = iter([1.15 + 2.23 * k for k in range(6)])
    for name, group in GROUPS.items():
        places = [next(xs) for _ in group]
        x0 = sum(places) / len(places)
        for x, pair in zip(places, group, strict=True):
            p = ring(c, x, 5.3, 0.5, free=False)
            c.segment(p[0], (x, 5.98), color=INK, width=1.2)
            c.text((x, 6.2), r"$\mathrm{COOH}$", size="scriptsize", color=SOURCE)
            for k in DRAWN.get(pair, pair):
                u, v = polar(60 * k, 0.72)
                c.segment(p[k], (x + u, 5.3 + v), color=INK, width=1.2)
                a, b = polar(60 * k, 0.98 if k != 3 else 0.92)
                c.text((x + a * (1.0 if k == 3 else 1.06), 5.3 + b), r"$\mathrm{NH_2}$", size="scriptsize")
            c.segment((x, 4.05), (x0 + 0.16 * (x - x0), 3.2), color=GREY, width=1.0)
        a, b = sorted(group[0])
        d = min(b - a, 6 - b + a)
        p = ring(c, x0, 1.95, 0.5, free=False)
        for k in (0, d):
            u, v = polar(60 * k, 0.72)
            c.segment(p[k], (x0 + u, 1.95 + v), color=INK, width=1.2)
            a, b = polar(60 * k, 0.92 if k in (0, 3) else 1.04)
            c.text((x0 + a, 1.95 + b), r"$\mathrm{NH_2}$", size="scriptsize")
        say(c, x0, 0.42, rf"{MELT[name]} \textdegree C: \textbf{{{len(group)}}}, {name}", color=SOURCE)
