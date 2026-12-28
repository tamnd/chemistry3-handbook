"""Q2, Chapter 4, fig:min-when-to-stop. The largest slope and the change of the energy in the walk of water, with their marks."""
from _q2_04 import FULL, HYBRID, SLOPE, STRUT, computed, figure, frame, lines, math, page, walk


@figure("q2-04-when-to-stop", size=(FULL, 2.9), kind="graph",
        alt="A graph with powers of ten against the number of the calculation, 1 to 9. The largest slope falls from 0.2 and passes its dashed mark at calculation 8. The change of the energy falls from 0.06 and passes its mark at calculation 9.")
def chart(c):
    page(c, FULL, 2.9)
    w = walk("water-bent")
    f = frame(c, (0.5, 9.5), (-7.6, 0), (1.6, 1.2, 12.9, 6.6))
    f.axes("", "", xticks=range(1, 10), yticks=(-7, -6, -5, -4, -3, -2, -1), yticklabels=["$10^{%d}$" % k for k in range(-7, 0)], grid=True, over=0)
    lines(c, 7.25, 0.42, "number of the calculation")
    c.text((1.6, 6.95), STRUT + "$E_\\mathrm{h}$ or $E_\\mathrm{h}$/bohr", pos="right", gap=0)
    slope = [q["max"] for q in w]
    change = [abs(a["E"] - b["E"]) for a, b in zip(w[1:], w, strict=False)]
    assert slope[6] > 4.5e-4 > slope[7] and change[6] > 1e-6 > change[7]
    for v, first, color, mark, words, at in ((slope, 1, HYBRID, 4.5e-4, "largest slope", (4.35, -0.95)), (change, 2, SLOPE, 1e-6, "change of the energy", (2.0, -2.35))):
        p = [f(k + first, max(-7.45, math.log10(max(q, 1e-12)))) for k, q in enumerate(v)]
        c.path(p, color=color, width=1.6)
        for q in p:
            computed(c, q, color)
        c.segment(f(0.5, math.log10(mark)), f(9.5, math.log10(mark)), color=color, width=1.3, dash="dashed")
        c.text(f(*at), STRUT + words, pos="right", gap=0, color=color, halo=True)
    c.text(f(0.65, math.log10(4.5e-4)) + (0, -0.24), STRUT + "mark 0.00045", pos="right", gap=0, color=HYBRID, size="footnotesize", halo=True)
    c.text(f(0.65, -6) + (0, -0.24), STRUT + "mark 0.000001", pos="right", gap=0, color=SLOPE, size="footnotesize", halo=True)
