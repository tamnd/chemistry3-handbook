"""F2, Chapter 13, fig:was-not-gone. The same 40 dots in 1, 3 and 10 litres, and the two numbers that belong to each."""

from _f2_13 import BLUE, GOOD, WATER, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
N = 40


@figure("f2-13-dilute-is-not-gone", size=(FULL, 2.75), kind="particles",
        alt="Three tanks side by side on one scale, with 1, 3 and 10 litres in them. The liquid gets paler from tank to tank, and in each there are the same 40 dots. Under them "
            "stand the concentration, 0.10, 0.033 and 0.010 moles per litre, and the amount, each time 0.10 mole.")
def dilute(c):
    c.view(0, 13.4, 0, 6.1)
    w, unit = 3.2, 0.41
    for i, (v, conc) in enumerate(((1, "0.10"), (3, "0.033"), (10, "0.010"))):
        x, y = 0.9 + 4.2 * i, 1.4
        c.polygon([(x, y), (x + w, y), (x + w, y + unit * v), (x, y + unit * v)], fill=tint(BLUE, (0.45, 0.72, 0.88)[i]), color=None)
        c.segment((x, y + unit * v), (x + w, y + unit * v), color=WATER, width=0.9)
        for k in range(N):
            a, b = (k + 0.5) / N, (0.5 + 0.618034 * k) % 1
            c.circle((x + 0.1 + a * (w - 0.2), y + 0.07 + b * (unit * v - 0.14)), 0.055, fill=BLUE, color=None)
        c.path([(x, y + 4.4), (x, y), (x + w, y), (x + w, y + 4.4)], width=1.1)
        words(c, x + w / 2, 1.0, rf"{v} L with {conc} mol/L", color=WATER)
        words(c, x + w / 2, 0.45, "0.10 mol of acid", color=GOOD)
