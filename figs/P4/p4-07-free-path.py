"""P4, Chapter 7, fig:hit-free-path. Forty simulated ways, sorted by length, on the curve of the exponential."""

from _p4_07 import INK, LAM, MODEL, ONE, WIDE, frame, label, math, np, page, tint

from chb.figlib import figure

H = 2.7
N = 40
WAYS = np.sort(-LAM * np.log(1 - np.random.default_rng(390).random(N)))[::-1]
assert (WAYS > 3 * LAM).sum() == 1 and (WAYS < LAM).sum() == 24


@figure("p4-07-free-path", size=(WIDE, H), kind="graph",
        alt="Forty bars under each other, sorted by length, give a shape that falls like the exponential curve that is drawn over them. More than half of "
            "the bars end before the mean of 67 nanometres, and one goes beyond three times the mean.")
def free_path(c):
    page(c, WIDE, H)
    f = frame(c, (0, 280), (0, 40), (1.35, 1.0, 10.0, 6.0))
    f.axes("x", r"\mathrm{ways\ longer\ than}\ x", r"\mathrm{nm}", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 10, 20, 30, 40), over=0.25, grid=False)
    for i, w in enumerate(WAYS):
        c.segment(f(0, i + 0.5), f(w, i + 0.5), color=tint(ONE, 0.45), width=1.9)
    f.curve(lambda x: N * math.exp(-x / LAM), 0, 280, color=INK, width=1.7)
    c.segment(f(LAM, 0), f(LAM, 38), color=MODEL, width=1.0, dash="dashed")
    label(c, *f(LAM, 36), "the mean, 67 nm", MODEL, gap=4)
    label(c, *f(128, 21), "forty simulated ways", ONE)
    label(c, *f(118, 11.5), r"$40\,\mathrm{e}^{-x/\lambda}$", INK, gap=2)
