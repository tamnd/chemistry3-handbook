"""P4, Chapter 6, fig:nev-one-percent-faster. The still picture of interactive/one-percent-faster: 1, 30 and 10, step 2 faster by 1 percent."""

from _p4_06 import BACK, FORWARD, FULL, HIDDEN, page, sign, steady, tint

from chb.figlib import figure

OLD, NEW = steady(1, 30, 10), steady(1, 30, 10.1)
GAIN = 100 * (NEW / OLD - 1)
assert OLD == 0.25 and round(GAIN, 2) == 0.75


@figure("p4-06-one-percent-faster", size=(FULL, 2.0), kind="graph",
        alt="Above, A, B and C with the constants 1 forward, 30 back and 10 on, and the note: step 2 is one percent faster. Below, a bar from 0 to 1 percent "
            "is filled to 0.75 percent: this is what the whole gains.")
def one(c):
    page(c, FULL, 2.0)
    y = 3.95
    for x, k in ((1.0, "A"), (5.2, "B"), (9.4, "C")):
        sign(c, (x, y), k, 0.27)
        c.label((x, y - 0.6), "\\mathrm{" + k + "}", pos="center")
    c.arrow((1.6, y + 0.13), (4.6, y + 0.13), color=FORWARD, width=0.9)
    c.arrow((4.6, y - 0.13), (1.6, y - 0.13), color=BACK, width=2.2)
    c.arrow((5.8, y), (8.8, y), color=FORWARD, width=1.6)
    c.label((3.1, y + 0.18), "1", pos="above", gap=3, color=FORWARD, tick=True)
    c.label((3.1, y - 0.2), "30", pos="below", gap=3, color=BACK, tick=True)
    c.label((7.3, y + 0.07), "10 \\to 10.1", pos="above", gap=3, color=FORWARD, tick=True)
    c.text((10.2, y), "1 \\% faster here", pos="right", gap=0, color=FORWARD)
    x0, x1 = 1.0, 11.0
    c.path([(x0, 1.2), (x1, 1.2), (x1, 1.75), (x0, 1.75)], closed=True, width=0.9, color="muted")
    c.path([(x0, 1.2), (x0 + GAIN * (x1 - x0), 1.2), (x0 + GAIN * (x1 - x0), 1.75), (x0, 1.75)], closed=True, width=0.9, color=HIDDEN, fill=tint(HIDDEN, 0.6))
    for v, words in ((0, "0"), (0.5, "0.5"), (1, "1 \\%")):
        c.text((x0 + v * (x1 - x0), 1.12), words, pos="below", gap=2, tick=True)
    c.text((x0, 2.2), "the whole gains 0.75 \\%", pos="right", gap=0, color=HIDDEN)
