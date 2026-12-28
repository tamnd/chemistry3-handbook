"""B3, Chapter 6, fig:trx-data-errors. The share of whole messages against the length, (1 - e)^N, with e = 46.3 and 26.9 in a million (Traverse and Ochman 2016), and the bands of one standard error."""

from _b3 import EDGE, page, tint
from _b3_01 import plot, words
from _b3_06 import MACHINE, SIGMA
from chb.figlib import FULL, figure


@figure("b3-06-data-errors-of-messages", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two falling curves with pale bands: the percent of whole messages against the length up to 30,000 letters. The curve of E. coli crosses fifty percent at about 15,000 letters, that of Buchnera at about 26,000. The bands do not touch at 10,000 letters.")
def data_errors(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.6, 1.15, 11.2, 4.9, (0, 30000), (0, 100), (0, 5000, 10000, 15000, 20000, 25000, 30000), (0, 25, 50, 75, 100), "letters in the message", "percent of the messages without an error",
              xwords=["0", "5000", "10,000", "15,000", "20,000", "25,000", "30,000"])

    def share(e, n):
        return 100 * (1 - e * 1e-6) ** n
    if [round(share(46.3, 10000), 1), round(share(26.9, 10000), 1)] != [62.9, 76.4]:
        raise ValueError("the text has other numbers")
    ns = range(0, 30001, 500)
    for e, d, ink, name, place in ((46.3, 3.4, MACHINE, "E. coli", (17500, 36)), (26.9, 7.3, SIGMA, "Buchnera", (20000, 72))):
        c.polygon([at(n, share(e - d, n)) for n in ns] + [at(n, share(e + d, n)) for n in reversed(ns)], fill=tint(ink, 0.8), color=None)
        c.path([at(n, share(e, n)) for n in ns], color=ink, width=2.2)
        words(c, *at(*place), r"\textit{" + name + "}", "left" if name == "E. coli" else "right", ink)
    c.segment(at(0, 50), at(30000, 50), color=EDGE, width=1.0, dash="dashed")
