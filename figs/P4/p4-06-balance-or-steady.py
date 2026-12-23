"""P4, Chapter 6, fig:nev-balance-or-steady. The still picture of interactive/balance-or-steady: way back 10, so half go back."""

from _p4_06 import BACK, FORMED, FORWARD, FULL, HIDDEN, USED, frame, lg, page, sign, steady

from chb.figlib import figure

KM = 10.0                                              # 1/s, with k1 = 1 and k2 = 10
share = KM / (KM + 10)
assert share == 0.5 and steady(1, KM, 10) == 0.5


@figure("p4-06-balance-or-steady", size=(FULL, 2.2), kind="graph",
        alt="Left, A, B and C in a row. A broad arrow leads from A to B, an arrow of half its width back to A, and one of half its width on to C. Right, "
            "the constant of the whole against the way back on logarithmic axes, level first and then falling, with a point at 10 and 0.5.")
def balance(c):
    page(c, FULL, 2.2)
    for x, k in ((0.6, "A"), (3.1, "B"), (5.6, "C")):
        sign(c, (x, 2.6), k, 0.28)
        c.label((x, 2.0), "\\mathrm{" + k + "}", pos="center")

    def flow(x0, x1, y, part, col):
        h, s = 0.3 * part, 1 if x1 > x0 else -1
        neck = x1 - s * 0.35
        c.path([(x0, y - h), (neck, y - h), (neck, y - h - 0.14), (x1, y), (neck, y + h + 0.14), (neck, y + h), (x0, y + h)], closed=True, color=col, width=0.5,
               fill=col)

    flow(1.05, 2.65, 3.0, 1, FORWARD)
    flow(2.65, 1.05, 2.15, share, BACK)
    flow(3.55, 5.15, 2.6, 1 - share, FORMED)
    c.text((1.85, 3.75), "100 open", pos="center", color=FORWARD)
    c.text((1.85, 1.6), "50 go back", pos="center", color=BACK)
    c.text((4.35, 3.35), "50 go on", pos="center", color=FORMED)
    f = frame(c, (-1, 3), (-2.2, 0.3), (7.9, 0.95, 12.5, 4.75))
    f.axes("k_{-1}", "k", "1/s", "1/s", xticks=range(-1, 4), xticklabels=["0.1", "1", "10", "100", "1000"], yticks=(-2, -1, 0),
           yticklabels=["0.01", "0.1", "1"], over=0.25)
    f.curve(lambda u: lg(steady(1, 10 ** u, 10)), -1, 3, color=USED, width=1.4)
    c.point(f(lg(KM), lg(0.5)), color=HIDDEN, r=3.2)
