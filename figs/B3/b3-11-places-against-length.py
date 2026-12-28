"""B3, Chapter 11, fig:gtl-places-against-length. N = n/4^k for k = 4, 6 and 8. The dots are four texts on the line for six letters."""

import math

from _b3 import page
from _b3_01 import plot, words
from _b3_11 import GUEST, HOST, KNIFE
from chb.figlib import FULL, figure

TEXTS = ((1431, "insulin gene", (-0.1, 0.42)), (5386, "ΦX174", (0.15, -0.3)), (48502, "lambda", (0.15, -0.3)), (4641652, "E. coli", (0.05, -0.36)))


@figure("b3-11-places-against-length", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three straight parallel lines that rise to the right, for words of four, six and eight letters. Four dots stand on the middle line: the insulin gene at 0.35 places, phi X 174 at 1.3, lambda at 12 and E. coli at 1133.")
def places(c):
    page(c, FULL, 3.0)
    xs, ys = (3, 7), (-2, 5)
    put = plot(c, 1.7, 1.25, 9.4, 5.6, xs, ys, list(range(3, 8)), list(range(-2, 6)), "letters in the text", "expected places", True,
               [f"$10^{k}$" for k in range(3, 8)], [{-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000", 5: "100,000"}[k] for k in range(-2, 6)])
    for k, ink in ((4, GUEST), (6, KNIFE), (8, HOST)):
        def rule(e, k=k):
            return e - k * math.log10(4)
        a = max(3, -2 + k * math.log10(4))
        c.segment(put(a, rule(a)), put(7, rule(7)), color=ink, width=2.0)
        p = put(7, rule(7))
        words(c, p[0] + 0.12, p[1], f"{k} letters", "right", ink)
    for n, name, d in TEXTS:
        p = put(math.log10(n), math.log10(n / 4096))
        c.circle(p, 0.1, fill=KNIFE, color="white", width=0.7)
        words(c, p[0] + d[0], p[1] + d[1], rf"\emph{{{name}}}" if "coli" in name else name, "right")
