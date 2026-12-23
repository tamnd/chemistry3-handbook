"""P4, Chapter 7, fig:hit-ladder. The share of good meetings against the threshold at 25 °C on powers of ten."""

from _p4_07 import INK, MODEL, READY, WIDE, frame, label, math, np, page, rt, share

from chb.figlib import figure

H = 2.8
STEP = rt() * math.log(10)
assert round(STEP, 1) == 5.7


@figure("p4-07-share-ladder", size=(WIDE, H), kind="graph",
        alt="A straight line that falls from 1 at a threshold of zero to about ten to the minus 21 at 120 kJ/mol. The points at 20, 50, 80 and 100 kJ/mol "
            "are marked, and one step shows that 5.7 kJ/mol cost a factor of ten.")
def share_ladder(c):
    page(c, WIDE, H)
    f = frame(c, (0, 125), (-22, 0), (1.75, 1.0, 9.9, 6.2))
    f.axes("E_0", r"\mathrm{share}", r"\mathrm{kJ/mol}", "", xticks=(0, 20, 40, 60, 80, 100, 120), yticks=(-20, -15, -10, -5, 0), over=0.25,
           yticklabels=("10^{-20}", "10^{-15}", "10^{-10}", "10^{-5}", "1"))
    f.curve(lambda e: math.log10(share(e)), 0, 124, color=READY, width=1.8)
    for e, word in ((20, "0.45 µs"), (50, "0.08 s"), (80, "4 hours"), (100, "1.5 years")):
        q = f(e, math.log10(share(e)))
        c.point(q, color=READY, r=2.4)
        label(c, q[0], q[1] + 0.12, "life " + word if e == 20 else word, INK, gap=5)
    a, b, d = f(5 * STEP, -5), f(6 * STEP, -5), f(6 * STEP, -6)
    c.segment(tuple(a), tuple(b), color=MODEL, width=1.0)
    c.segment(tuple(b), tuple(d), color=MODEL, width=1.0)
    label(c, 1.95, 2.4, "each 5.7 kJ/mol:", MODEL)
    label(c, 1.95, 1.95, "ten times fewer", MODEL)
    c.segment((3.3, 2.65), tuple((a + d) / 2 - np.array([0.12, 0.12])), color=MODEL, width=0.5)
