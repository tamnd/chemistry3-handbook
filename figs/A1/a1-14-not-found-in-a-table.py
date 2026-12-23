"""A1, Chapter 14, fig:qua-not-found. What eight laboratories wrote about a serum without added vitamin."""

from _a1_14 import ANALYTE, LIMIT, page, serum, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WROTE = {k: r["s1"] for k, r in serum().items() if r["s1"] != "nd"}
assert len(WROTE) == 8 and sum(v.startswith("<") for v in WROTE.values()) == 6


@figure("a1-14-not-found-in-a-table", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Eight columns on a scale from 0 to 10 micromol in a litre. Six laboratories wrote less than a number, and a bar goes from zero up to it: 5.2, 0.9, 1.4, 10, 1.7 and 5.7. Two wrote 0.0. They have no bar and a question mark.")
def nothing(c):
    page(c, FULL, 2.15)
    f = ph.Frame(c, (0.4, 8.6), (0, 11), box=(1.0, 1.25, 13.1, 4.85))
    f.axes("", "", "", "", xticks=(), yticks=(0, 5, 10), grid=True, over=0.05)
    for k, (lab, text) in enumerate(WROTE.items()):
        x = k + 1
        words(c, (f(x, 0)[0], 0.85), lab)
        if text.startswith("<"):
            v = float(text[1:])
            p, q = f(x - 0.28, 0), f(x + 0.28, v)
            c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(ANALYTE, 0.8), color=None)
            c.segment((p[0], q[1]), tuple(q), color=ANALYTE, width=2.0)
            words(c, (f(x, 0)[0], 0.38), "$<" + text[1:] + "$", colour=ANALYTE)
        else:
            words(c, tuple(f(x, 1.6)), "?", size="Large", colour=LIMIT)
            words(c, (f(x, 0)[0], 0.38), text, colour=LIMIT)
    words(c, (1.0, 5.15), "where the true value can be, µmol/L", pos="right", colour="mutedtext")
