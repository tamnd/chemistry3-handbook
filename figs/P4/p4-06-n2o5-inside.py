"""P4, Chapter 6, fig:nev-n2o5-inside. Three times of one gas on one axis of powers of ten."""

from _p4_06 import FORWARD, FULL, HIDDEN, OPEN, STAY, USED, WHOLE, frame, lg, page

from chb.figlib import figure

TIMES = (STAY, 1 / OPEN, 1 / WHOLE)
assert [round(lg(t), 1) for t in TIMES] == [-5.9, 1.4, 4.5]


@figure("p4-06-n2o5-inside", size=(FULL, 1.95), kind="graph",
        alt="An axis of time in powers of ten from a tenth of a millionth of a second to a day. Three marks: an NO3 stays for 1.3 millionths of a second, an N2O5 "
            "opens after 23 seconds, an N2O5 is gone for good after 8.2 hours. From the first to the second is a factor of 17 million, from the "
            "second to the third one of 1300.")
def inside(c):
    page(c, FULL, 1.95)
    f = frame(c, (-7, 5), (0, 1), (0.6, 1.35, 12.9, 3.0))
    c.arrow(f(-7.1, 0), f(5.35, 0))
    for u in range(-7, 6):
        c.segment((f(u, 0)[0], 1.35), (f(u, 0)[0], 1.24))
        if u % 2 == 0:
            c.label((f(u, 0)[0], 1.2), "1" if u == 0 else f"10^{{{u}}}", pos="below", gap=2, tick=True)
    c.text((12.9, 0.4), "time in seconds", pos="left", gap=0, color="muted")
    for t, col, a, b in ((STAY, HIDDEN, "an NO$_3$ stays", "0.0000013 s"), (1 / OPEN, FORWARD, "an N$_2$O$_5$ opens", "23 s"),
                         (1 / WHOLE, USED, "it is gone", "8.2 h")):
        x = f(lg(t), 0)[0]
        c.segment((x, 1.35), (x, 2.35), color=col)
        c.point((x, 1.35), color=col, r=3)
        c.text((x, 3.15), a, pos="center", color=col)
        c.text((x, 2.68), b, pos="center", color=col)
    xs = [f(lg(t), 0)[0] for t in TIMES]
    for a, b, words in ((xs[0], xs[1], "17 million times as long"), (xs[1], xs[2], "1300 times")):
        c.arrow((a + 0.05, 4.05), (b - 0.05, 4.05), color="muted", both=True)
        c.text(((a + b) / 2, 4.1), words, pos="above", gap=3)
