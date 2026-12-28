"""Q2, Chapter 10, fig:irn-factors. Eight factors of CCCBDB."""

from _q2_10 import FULL, GRADIENT, GREY, HF, HYBRID, SMALL, WARN, graph, page, rect, words

from chb.figlib import figure

FACTORS = (("HF", HF, 0.899, 0.910), ("MP2", WARN, 0.943, 0.950), ("B3LYP", HYBRID, 0.960, 0.967), ("PBE", GRADIENT, 0.986, 0.993))


@figure("q2-10-factors-in-a-table", size=(FULL, 2.5), kind="graph",
        alt="A scale from 0.88 to 1.00 with a pair of marks for each of four methods. HF 0.899 and 0.910, MP2 0.943 and 0.950, B3LYP 0.960 and 0.967, PBE "
            "0.986 and 0.993. The first of each pair is for the set 6-31G*, the second for cc-pVTZ.")
def fig(c):
    page(c, FULL, 2.5)
    f = graph(c, (2.2, 1.35, 12.9, 5.5), (0.88, 1.006), (0, 4), (0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.0), (), "scale factor", "", grid=False)
    c.segment(f(1, 0), f(1, 4), color=GREY, width=0.8, dash="dashed")
    for i, (name, hue, small, large) in enumerate(FACTORS):
        y = f(1, 3.6 - i)[1]
        words(c, 2.0, y, name, pos="left", color=hue)
        (x0, _), (x1, _) = f(small, 0), f(large, 0)
        c.segment((x0, y), (x1, y), color=hue, width=1.2)
        c.circle((x0, y), 0.1, color=hue, width=1.2, fill="white")
        rect(c, x1 - 0.1, y - 0.1, x1 + 0.1, y + 0.1, color=hue, fill=hue, k=0)
        words(c, x0 - 0.05, y + 0.38, f"{small:.3f}", pos="left", size=SMALL)
        if name == "PBE":                                                              # beside the dashed line there is no room
            words(c, x1, y - 0.36, f"{large:.3f}", size=SMALL)
        else:
            words(c, x1 + 0.05, y + 0.38, f"{large:.3f}", pos="right", size=SMALL)
    c.circle((2.6, 5.95), 0.1, width=1.2, fill="white")
    words(c, 2.8, 5.95, "with the set 6-31G*", pos="right")
    rect(c, 6.9, 5.85, 7.1, 6.05, fill="#111827", k=0)
    words(c, 7.3, 5.95, "with cc-pVTZ", pos="right")
