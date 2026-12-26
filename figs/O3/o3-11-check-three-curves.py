"""O3, Chapter 11, fig:ipr-check-three-curves. Three salts without their names."""

from _o3_11 import INKS, common, graph, model, page, plain, trap, words
from chb.figlib import FULL, figure


@figure("o3-11-check-three-curves", size=(FULL, 2.45), kind="graph",
        alt="Three curves that start at 1 without salt. K rises gently in a straight line. L falls. M rises steeply at first and then gently, up to 2.2.")
def views(c):
    page(c, FULL, 2.45)
    f = graph(c, (1.6, 1.35, 10.6, 5.1), (0, 0.05), (0, 2.5), "salt, mol/L", "rate, divided by the rate without salt", (0, 0.01, 0.02, 0.03, 0.04, 0.05), (0, 0.5, 1, 1.5, 2, 2.5), ["0", "0.01", "0.02", "0.03", "0.04", "0.05"])
    laws = {"K": lambda s: plain(s, 5), "L": lambda s: common(s, 0.015, 5), "M": lambda s: trap(s, 0.6, 0.001, 5)}
    for (name, law), ink, dash in zip(laws.items(), (INKS[1], INKS[3], INKS[0]), ("dashed", "dash dot", "solid"), strict=True):
        f.curve(law, 0, 0.05, color=ink, width=1.6, dash=dash, n=600)
        words(c, 10.85, f(0, law(0.05))[1], name, ink)
    model(c, 13.3, 0.25)
