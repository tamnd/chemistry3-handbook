"""Q2, Chapter 10, fig:irn-over-measured. The waves of three methods over the bands of formaldehyde."""

from _q2_10 import FORMALDEHYDE, FULL, GREY, HUE, SMALL, best_factor, computed, graph, lines, page, triangle, words

from chb.figlib import figure


@figure("q2-10-computed-over-measured", size=(FULL, 3.4), kind="graph",
        alt="A graph with the measured band across and the computed wave upward, both from 1000 to 3400. Three rows of six marks lie on three straight lines "
            "through zero, near the dashed line of equal numbers: triangles for Hartree-Fock highest, rings for B3LYP between, triangles for PBE nearest.")
def fig(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.7, 1.35, 9.6, 7.7), (1000, 3000), (1000, 3400), (1000, 1500, 2000, 2500, 3000), (1000, 1500, 2000, 2500, 3000),
              "measured band / cm$^{-1}$", "computed wave / cm$^{-1}$", low=0.85)
    c.segment(f(1000, 1000), f(3000, 3000), color=GREY, width=0.8, dash="dashed")
    for i, m in enumerate(("HF", "B3LYP", "PBE")):
        w = [v for v, _ in lines("formaldehyde", (m, "6-31g*"))]
        one, _ = best_factor(FORMALDEHYDE, w)
        c.segment(f(1000, 1000 / one), f(3000, 3000 / one), color=HUE[m], width=0.8)
        if m == "B3LYP":
            computed(c, [f(a, b) for a, b in zip(FORMALDEHYDE, w)], color=HUE[m])
        else:
            for a, b in zip(FORMALDEHYDE, w):
                triangle(c, f(a, b), HUE[m])
        words(c, 9.95, f(3000, 3000 / one)[1] + (0.12, 0.02, -0.12)[i], m, pos="right", color=HUE[m])
    words(c, 9.95, f(3000, 3000)[1] - 0.38, "equal", pos="right", color=GREY, size=SMALL)
