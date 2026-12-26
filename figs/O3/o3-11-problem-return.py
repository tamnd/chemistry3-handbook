"""O3, Chapter 11, fig:ipr-problem-return. One run in a polarimeter and in a second instrument, invented."""

from _o3_11 import INKS, dots, graph, math, model, page, words
from chb.figlib import FULL, figure


@figure("o3-11-problem-return", size=(FULL, 2.55), kind="graph",
        alt="Two falling curves over 12 hours. The lower one, the turning of light, passes one half at 2.4 hours. The upper one, the starting compound, passes one half at 6.4 hours.")
def views(c):
    page(c, FULL, 2.55)
    f = graph(c, (1.6, 1.35, 9.6, 5.35), (0, 12), (0, 1), "time, hours", "share of the start", range(0, 13, 2), (0, 0.25, 0.5, 0.75, 1), None, ["0", "0.25", "0.50", "0.75", "1"])
    for k, ink, dash, hollow in ((3e-5, INKS[0], "solid", False), (8e-5, INKS[3], "dashed", True)):
        f.curve(lambda t, k=k: math.exp(-k * 3600 * t), 0, 12, color=ink, width=1.3, dash=dash)
        ts = [1.5 * n for n in range(9)]
        dots(c, f, ts, [math.exp(-k * 3600 * t) for t in ts], ink, hollow=hollow)
    words(c, 9.85, f(0, 0.27)[1], "starting compound", INKS[0])
    words(c, 9.85, f(0, 0.07)[1], "turning of light", INKS[3])
    model(c, 13.3, 0.25)
