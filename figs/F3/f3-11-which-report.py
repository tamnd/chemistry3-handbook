"""F3, Chapter 11, fig:man-which-report. The three results of two laboratories, first as you see them and then with the certified value."""

from _f3_11 import IN, IODINE, KNOWN, NIST, OUT, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PAIR = [("L118", IODINE["L118"], IN), ("L123", IODINE["L123"], OUT)]
assert [sorted(v) for _, v, _ in PAIR] == [[140, 141, 142], [122, 129, 143]] and round(mean(PAIR[0][1]) - NIST) == 10 and abs(mean(PAIR[1][1]) - NIST) < 0.5


@figure("f3-11-which-report", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="Two panels with the same six dots. L118 has three dots close together, at 140, 141 and 142, and L123 has three that are far apart, at 122, 129 and 143. In the right "
            "panel a line for the certified value goes through 130.9. The mean of L123 lies on it, and the mean of L118 lies 10 above it.")
def which_report(c):
    f = ph.Frame(c, (0, 78), (-1.5, 4))
    for shift, title in ((8, "what you are given"), (47, "what is known from elsewhere")):
        def x(v, shift=shift):
            return shift + 1.12 * (v - 118)
        c.path([f(x(119), 0), f(x(145), 0)], width=0.8)
        for v in (120, 130, 140):
            c.tick(f(x(v), 0))
            c.text(f(x(v), 0), str(v), pos="below", gap=3)
        c.text(f(x(132), 3.75), title, pos="center")
        if shift > 20:
            c.path([f(x(NIST), 0), f(x(NIST), 3.2)], color=KNOWN, width=1.3)
        for (name, values, colour), y in zip(PAIR, (2.4, 1.0), strict=True):
            for v in values:
                c.point(f(x(v), y), color=colour, r=2.4)
            if shift > 20:
                c.path([f(x(mean(values)), y - 0.42), f(x(mean(values)), y + 0.42)], color=colour, width=1.5)
            else:
                c.text(f(1, y), name, pos="right", gap=0, color=colour)
        c.text(f(x(132), -1.4), "iodine, mg in 1 kg", pos="center")
