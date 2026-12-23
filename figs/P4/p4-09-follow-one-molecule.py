"""P4, Chapter 9, fig:alo-follow-one-molecule. The still picture of interactive/follow-one-molecule: one invented molecule at two pressures."""

from _p4_09 import COOL, FORMED, FULL, GIFT, GREY, HOT, INK, OPEN, PER, SMALL, frame, life, page, text

from chb.figlib import figure

H = 3.0
MEAN = {p: 1 / (GIFT * PER * p) + 1 / (GIFT * OPEN) for p in (1e3, 1e5)}
assert [round(m, 1) for m in MEAN.values()] == [122.3, 9.1]


def panel(c, box, p, n, end, ticks, words):
    f = frame(c, (0, end), (0, 2.1), box)
    f.axes("t", "E", r"\mathrm{ns}", "", xticks=ticks, yticks=(0, 1, 2), yticklabels=("0", "E_0", "2E_0"), over=0.25)
    hits, last = life(p, n)
    c.segment(f(0, 1), f(end, 1), color=HOT, width=0.9, dash="dashed")
    t, e = 0.0, 0.0
    for a, b in [*hits, (last, None)]:
        c.segment(f(t, e), f(a, e), color=HOT if e >= 1 else COOL, width=2.2 if e >= 1 else 1.3)
        if b is not None:
            c.segment(f(a, e), f(a, b), color=GREY, width=0.5)
            c.segment((f(a, 0)[0], box[1] - 0.02), (f(a, 0)[0], box[1] + 0.12), color=INK, width=0.6)
            e = b
        t = a
    c.circle(f(last, e), 0.11, n=40, color=FORMED, fill=FORMED)
    text(c, *f(last, e), "it opens", FORMED, "above", gap=5, size=SMALL)
    text(c, box[2] + 0.35, box[3] - 0.15, words[0], INK, "right", gap=0, size=SMALL)
    text(c, box[2] + 0.35, box[3] - 0.57, words[1], INK, "right", gap=0, size=SMALL)
    text(c, box[2] + 0.35, box[3] - 0.99, words[2], INK, "right", gap=0, size=SMALL)
    return len(hits), last


@figure("p4-09-follow-one-molecule", size=(FULL, H), kind="graph",
        alt="The energy of one invented molecule in time, in two panels, with a dashed line at the threshold. Above, in a thin gas, 10 hits in 125 nanoseconds, and it opens in the first short stay above the line. "
            "Below, in a dense gas, 66 hits in 9.7 nanoseconds, and it is above the line several times before it opens.")
def follow(c):
    page(c, FULL, H)
    a = panel(c, (1.2, 4.75, 9.7, 6.75), 1e3, 16, 140, (0, 50, 100), ("1000 Pa, invented", "10 hits", "opens after 125 ns"))
    b = panel(c, (1.2, 0.95, 9.7, 2.95), 1e5, 16, 11, (0, 5, 10), ("100,000 Pa, invented", "66 hits", "opens after 9.7 ns"))
    assert (a[0], round(a[1]), b[0], round(b[1], 1)) == (10, 125, 66, 9.7)
