"""P4, Chapter 1, fig:rat-lab-example-curve. The loss of three invented tablets and of the cup with only water."""

from _p4_01 import FORWARD, FULL, GREY, HIDDEN, PLAIN, RUN1, RUN2, RUN3, USED, frame, page

from chb.figlib import figure

TS = [*range(0, 91, 10), 120, 150, 180, 240, 300]
LOSS = [[round(dict(r)[0] - dict(r)[t], 2) for t in TS] for r in (RUN1, RUN2, RUN3, PLAIN)]
assert LOSS[0][3] == 0.15 and LOSS[0][-1] == 0.36 and LOSS[3][-1] == 0.01


def sign(c, p, k, colour, r=0.085):
    x, y = p
    if k == 0:
        c.circle((x, y), r, n=28, color=colour, width=0.9, fill="white")
    elif k == 1:
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=colour, width=0.9, fill="white")
    elif k == 2:
        c.path([(x - r * 1.2, y - r), (x + r * 1.2, y - r), (x, y + r * 1.2)], closed=True, color=colour, width=0.9, fill="white")
    else:
        c.segment((x - r, y - r), (x + r, y + r), color=colour, width=0.9)
        c.segment((x - r, y + r), (x + r, y - r), color=colour, width=0.9)


@figure("p4-01-lab-example-curve", size=(FULL, 2.6), kind="graph",
        alt="Loss in grams against the time up to 300 seconds. Three rows of open signs climb steeply for about a minute, to a quarter of a "
            "gram, and then creep on to 0.35 or 0.36 g. At 30 seconds they are at 0.10, 0.14 and 0.15 g. The crosses for water alone "
            "stay at zero and end at 0.01 g.")
def loss(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 300), (0, 0.4), (1.15, 0.85, 10.4, 5.75))
    f.axes("t", "\\text{loss}", "s", "g", xticks=range(0, 301, 60), yticks=(0, 0.1, 0.2, 0.3, 0.4), yticklabels=["0", "0.1", "0.2", "0.3", "0.4"],
           over=0.25)
    for k, colour in enumerate((USED, HIDDEN, FORWARD)):
        c.path([f(t, y) for t, y in zip(TS, LOSS[k], strict=True)], color=colour, width=0.5)
        for t, y in zip(TS, LOSS[k], strict=True):
            sign(c, f(t, y), k, colour)
    for t in (0, 300):
        sign(c, f(t, LOSS[3][0 if t == 0 else -1]), 3, GREY)
    for i, (words, colour) in enumerate((("tablet 1", USED), ("tablet 2", HIDDEN), ("tablet 3", FORWARD), ("only water", GREY))):
        sign(c, (11.2, 4.6 - 0.55 * i), i, colour)
        c.text((11.45, 4.6 - 0.55 * i), words, pos="right", gap=0, color=colour)
    c.text((11.1, 5.2), "invented", pos="right", gap=0, color="muted")
