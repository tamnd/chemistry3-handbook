"""M1, Chapter 3, fig:avg-light-gel. The mass averages of two bottles, by two methods for each."""

from _m1_03 import FULL, GREY, GRID, INK, MASS, THREE, bold, figure, page, say, says

BOTTLES = [("SRM 1475", "polyethylene", 40_000, 65_000, 5000, [("light", 52_000, 2000), ("column", 53_070, 620)]),
           ("SRM 706", "polystyrene", 240_000, 300_000, 20_000, [("light", 257_800, 930), ("centrifuge", 288_100, 9600)])]


@figure("m1-03-light-against-gel", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two small graphs. For SRM 1475 light gives 52,000 with a bar of 2000 on each side, and the column 53,070 with a bar of 620: the bars overlap. For SRM 706 light gives 257,800 with a bar of 930, and the centrifuge 288,100 with a bar of 9600: the bars are far apart.")
def light(c):
    page(c, FULL, 2.5)
    for k, (name, what, lo, hi, step, marks) in enumerate(BOTTLES):
        x0, x1 = 0.55 + 6.75 * k, 6.15 + 6.75 * k

        def x(v):
            return x0 + (x1 - x0) * (v - lo) / (hi - lo)
        say(c, x0, 5.85, bold(name) + f", {what}", pos="right")
        for v in range(lo, hi + 1, step):
            c.segment((x(v), 1.4), (x(v), 5.2), color=GRID, width=0.6)
            c.segment((x(v), 1.32), (x(v), 1.4), color=GREY, width=1.0)
            say(c, x(v), 1.07, f"{v:,}", color=GREY)
        c.segment((x0, 1.4), (x1, 1.4), color=GREY, width=1.1)
        for j, (how, v, s) in enumerate(marks):
            y, ink = 4.3 - 1.7 * j, (THREE, MASS)[j]
            for e in (-s, s):
                c.segment((x(v + e), y - 0.16), (x(v + e), y + 0.16), color=ink, width=1.6)
            c.segment((x(v - s), y), (x(v + s), y), color=ink, width=1.6)
            c.circle((x(v), y), 0.12, n=22, color=ink, fill=ink, width=0.8)
            say(c, x(v), y + 0.45, bold(how) + f": {v:,}", color=ink)
    say(c, 12.9, 0.5, "mass average in g/mol", pos="left", color=GREY)
    says(c, 2.0, 0.5, "measured")
    assert INK
