"""A1, Chapter 5, fig:abt-distance. An acid with two protons at three distances of its constants (still picture of distance-of-constants)."""

from _a1_05 import ANALYTE, STRUT, TITRANT, draw, graph, page, volume, way

from chb.figlib import FULL, figure

SHARES = [100 / (1 + 2 * 10 ** (-d / 2)) for d in (1, 3, 5)]
assert [f"{s:.1f}" for s in SHARES] == ["61.3", "94.1", "99.4"], SHARES


@figure("a1-05-distance-of-constants", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three curves of an acid with two protons, the first constant is 3. With the second at 4 there is one cliff, at 50 mL. With the second at 6 a small step shows at 25 mL. With the second at 8 there is a clear step at 25 mL "
            "and a lower one at 50 mL.")
def distance(c):
    page(c, FULL, 2.75)
    for j, (d, s) in enumerate(zip((1, 3, 5), SHARES, strict=True)):
        x0 = 0.85 + 4.4 * j
        f = graph(c, (0, 75), (0, 14), (x0, 1.15, x0 + 3.5, 5.05), range(0, 76, 25), range(0, 15, 2), y="")
        c.segment(f(25, 0), f(25, 14), color=TITRANT, width=0.9, dash="dashed")
        draw(c, f, way(lambda p, d=d: volume(p, [((3.0, 3.0 + d), 0.1)]), 0, 75), ANALYTE, 2.0)
        c.text((x0 + 1.75, 6.35), STRUT + f"3 and {3 + d}, distance {d}", color=ANALYTE)
        c.text((x0 + 1.75, 5.75), STRUT + f"middle form {s:.1f} \\%", color=TITRANT)
    c.text((0.05, 5.5), STRUT + "pH", pos="right", color="mutedtext", gap=0)
