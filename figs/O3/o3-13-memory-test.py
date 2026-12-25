"""O3, Chapter 13: memory test."""

from _o3_13 import GREY, Graph, computed, lines, model, page, words
from chb.figlib import FULL, figure


@figure("o3-13-memory-test", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A rising straight line. Across is the number of hits in a picosecond from 0 to 3, upwards the ratio of left to right "
            "from 1 to 4. Open points stand at 0, 0.5, 1, 2 and 3 with the ratios 1.1, 1.6, 2.1, 3.1 and 4.1 and the words 100, "
            "17, 9, 5 and 3 percent react. A dashed level line at 1 is a molecule without memory.")
def memory_test(c):
    page(c, FULL, 2.45)
    g = Graph(c, (0, 3.2), (0, 4.5), (1.8, 1.25, 8.2, 4.2), (0, 1, 2, 3), [(v, str(v)) for v in range(5)],
              "hits in a picosecond", "ratio of left to right")
    s, k = 1.0, 0.1
    ratio = lambda w: 1 + (k + w) / s
    c.path([g(0, ratio(0)), g(3.2, ratio(3.2))], color="#6B4E8A", width=1.6)
    c.path([g(0, 1), g(3.2, 1)], color=GREY, width=1.2, dash="dashed")
    for w in (0, 0.5, 1, 2, 3):
        p = g(w, ratio(w))
        computed(c, *p, colour="#6B4E8A", r=0.09)
        words(c, p[0] + 0.12, p[1] - 0.35 if w else p[1] + 0.42, f"{100 * k / (k + w):.0f}\\%", "mutedtext", pos="right")
    words(c, 10.15, g(0, 1)[1], "no memory", "mutedtext", pos="right")
    lines(c, 11.9, 3.9, ["percent:", "molecules that", "react at all"], "mutedtext")
    model(c, 13.2, 5.75)
