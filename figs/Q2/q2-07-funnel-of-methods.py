"""Q2, Chapter 7, fig:cnf-funnel. The steps of our own search for alanine. Counts from data/Q2/alanine-shapes, starts.csv and cheap.csv."""
from _q2_07 import FIELD, FULL, GREY, HYBRID, INK, XTB, data, figure, lines, page, tint, words


@figure("q2-07-funnel-of-methods", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A funnel that gets narrower from the top to the foot, in four layers: 136 starts, 11 valleys of MMFF94, 9 valleys of GFN2-xTB, and the energies of B3LYP-D4 at the narrow end. On the left stands what each step does, on the right how long one shape takes: a small part of a second, some seconds, many minutes.")
def funnel(c):
    page(c, FULL, 3.2)
    starts = data("alanine-shapes", "starts")
    assert (len(starts), len({r["end"] for r in starts})) == (136, 11)
    mid = 6.75
    layers = ((7.7, 6.25, 3.3, 2.65, GREY, "136 starts", "by rule and by chance"), (6.05, 4.6, 2.55, 1.95, FIELD, "11 valleys", "of MMFF94"),
              (4.4, 2.95, 1.85, 1.5, XTB, "9 valleys", "of GFN2-xTB"), (2.75, 1.0, 1.4, 1.2, HYBRID, "energies", "of B3LYP-D4"))
    says = (("choose", "the starts"), ("go downhill,", "compare"), ("go downhill again,", "vibrations"), ("the good energies,", "then the shares"))
    price = ((), ("a small part", "of a second"), ("some seconds",), ("many minutes",))
    for (y1, y0, a, b, col, *ws), left, right in zip(layers, says, price):
        c.path([(mid - a, y1), (mid + a, y1), (mid + b, y0), (mid - b, y0)], closed=True, color=col, fill=tint(col, 0.86), width=1.1)
        m = (y0 + y1) / 2 + 0.21
        lines(c, mid, m, *ws)
        lines(c, 0.1, m, *left, pos="right", gap=0, color=INK)
        lines(c, 13.36, m if len(right) > 1 else m - 0.21, *right, pos="left", gap=0, color=GREY)
    words(c, 13.36, 7.0, "time for one shape", pos="left", gap=0, color=GREY)
    c.arrow((mid, 0.9), (mid, 0.3), color=INK, width=1.4)
