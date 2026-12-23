"""P4, Chapter 7, fig:hit-life. The life of a molecule against the amount of its partner: the limit and the measured line of NO with ozone."""

from _p4_07 import CROWD, INK, MODEL, NO_O3, READY, WIDE, both, frame, label, math, page, share

from chb.figlib import figure

H = 2.7
def life(q, k):
    return 1 / (k * q * CROWD * 1e-6)
LIMIT = NO_O3.all
assert round(LIMIT / NO_O3.k, -3) == 11000 and (round(life(1e-7, LIMIT), 3), round(life(1e-7, NO_O3.k))) == (0.002, 23)


@figure("p4-07-if-every-meeting-counted", size=(WIDE, H), kind="graph",
        alt="Two parallel falling lines on two scales of powers of ten. The lower one is the life if each meeting is a reaction. The upper one is measured "
            "for nitrogen monoxide in air with ozone, 11,000 times longer. At one part of the partner in ten million, the limit is 2 milliseconds and the "
            "measured life is 23 seconds.")
def if_every_meeting_counted(c):
    page(c, WIDE, H)
    f = frame(c, (-9, 0), (-10, 4), (1.75, 1.0, 10.1, 5.95))
    f.axes("", r"\mathrm{life}", "", r"\mathrm{s}", xticks=(-9, -6, -3, 0), yticks=(-9, -6, -3, 0, 3), over=0.25,
           xticklabels=("10^{-9}", "10^{-6}", "10^{-3}", "1"), yticklabels=("10^{-9}", "10^{-6}", "10^{-3}", "1", "10^{3}"))
    f.curve(lambda q: math.log10(life(10 ** q, LIMIT)), -9, 0, color=MODEL, width=1.8)
    f.curve(lambda q: math.log10(life(10 ** q, NO_O3.k)), -9, 0, color=READY, width=1.8)
    p, q = f(-5, math.log10(life(1e-5, LIMIT))), f(-5, math.log10(life(1e-5, NO_O3.k)))
    both(c, tuple(p), tuple(q), color=INK)
    label(c, p[0], p[1] + 0.55 * (q[1] - p[1]), "11,000 times", INK, gap=5)
    label(c, 5.9, 0.15, "share of the partner in the air", INK, "center", size="")
    label(c, *f(-4.3, 1.4), "NO in air with ozone, measured", READY)
    label(c, *f(-3.0, -8.4), "if each meeting counts", MODEL, "left")
