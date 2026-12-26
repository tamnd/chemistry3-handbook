"""O3, Chapter 11, fig:ipr-spread-likes-less-water. The constants of 2-bromopropane with hydroxide and with the solvent, against the share of water."""

from _o3_11 import ISO_55, ISO_OH, OUT, POOR, dots, graph, page, words
from chb.figlib import FULL, figure


@figure("o3-11-spread-charge-likes-less-water", size=(FULL, 2.3), kind="graph",
        alt="Two graphs with the same axis below, 0, 20 and 40 percent of water. On the left the constant of the substitution with hydroxide falls: 0.60, 0.49, 0.30. On the right the constant of the reaction with the solvent rises: 0.0173, 0.236, 0.667.")
def views(c):
    page(c, FULL, 2.3)
    for x0, rows, title, ink, marks in ((1.2, ISO_OH, r"with hydroxide, $10^{-4}$ L/(mol s)", OUT, (0, 0.2, 0.4, 0.6)), (8.0, ISO_55, r"with the solvent, $10^{-5}$ 1/s", POOR, (0, 0.2, 0.4, 0.6))):
        f = graph(c, (x0, 1.35, x0 + 4.9, 4.65), (0, 45), (0, 0.75), "water, percent by volume", "", (0, 20, 40), marks)
        words(c, x0 - 0.7, 5.35, title)
        xs, ys = [100 - p for p in rows], list(rows.values())
        f.curve((xs, ys), color=ink, width=1.3, dash="dashed")
        dots(c, f, xs, ys, ink)
        for x, y in zip(xs, ys, strict=True):
            q = f(x, y)
            dx, dy = (0.38 if x < 40 else 0, 0.32) if ink == OUT else {0: (0.55, 0.55), 20: (0.55, -0.22), 40: (-0.62, 0.1)}[x]
            c.text((q[0] + dx, q[1] + dy), f"{y:.3g}" if ink == POOR else f"{y:.2f}", color=ink)
