"""Q2, Chapter 13, fig:aga-digits. One energy of alanine, and what moves each of its decimals."""
import math

from _q2_13 import BAD, FORCE, FULL, GOOD, HYBRID, INK, STRUT, figure, grid, lines, moves, page, tint

E = next(r["energy_Eh"] for r in moves(what="grid", functional="b3lyp", shape="a", level=4, turned=0))[:-2]
threads = [float(r["energy_Eh"]) for r in moves(what="threads")]
version = abs(float(moves(what="version", shape="a")[0]["energy_Eh"]) - grid()[4])
CAUSES = (("version", version, FORCE), ("grid, level 1 to 8", abs(grid()[1] - grid()[8]), HYBRID), ("grid, level 4 to 8", abs(grid()[4] - grid()[8]), HYBRID),
          ("stop at 0.0001", abs(float(moves(what="stop", stop="0.0001")[0]["energy_Eh"]) - float(moves(what="stop", stop="1e-11")[0]["energy_Eh"])), GOOD), ("threads", max(threads) - min(threads), BAD))
PLACE = [(w, max(1, -math.floor(math.log10(max(x, 1e-12)))), col) for w, x, col in CAUSES]
print(E, [(w, x) for w, x, _ in CAUSES], PLACE)


@figure("q2-13-digits-you-may-print", size=(FULL, 2.4), kind="drawing", alt="TODO")
def chart(c):
    page(c, FULL, 2.4)
    dot = E.index(".")
    first = {}
    for i, ch in enumerate(E.replace("-", "−")):
        x, d = 1.3 + 0.75 * i, i - dot
        good = d <= 5
        c.path([(x - 0.34, 4.6), (x + 0.34, 4.6), (x + 0.34, 5.6), (x - 0.34, 5.6)], closed=True, color=INK if good else "light", fill=tint(GOOD, 0.88) if good else "white", width=0.8)
        c.text((x, 5.1), STRUT + r"\large " + ch, color=INK if good else BAD)
        first[d] = x
    for k, (words, d, col) in enumerate(PLACE):
        y = 3.6 - 0.8 * k
        x = first[min(d, max(first))]
        c.arrow((x + 0.05 * k, y), (x + 0.05 * k, 4.5), color=col, width=1.1)
        left = d > 5
        lines(c, x + (-0.2 if left else 0.25), y + 0.05, words, pos="left" if left else "right", color=col, size="footnotesize")
