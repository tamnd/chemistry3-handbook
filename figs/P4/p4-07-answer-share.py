"""P4, Chapter 7, fig:hit-answer-share. The share with enough energy in all, and the share with enough along the line, at 25 °C."""

from _p4_07 import INK, ONE, READY, WIDE, frame, label, math, page, rt, share

from chb.figlib import figure

H = 2.55
def total(e):
    return (1 + e / rt()) * share(e)
assert round(total(50) / share(50)) == 21


@figure("p4-07-answer-share", size=(WIDE, H), kind="graph",
        alt="Two falling curves on powers of ten against the threshold. The upper one is the share with enough energy in all, the lower one with enough "
            "along the line. At 50 kJ/mol the upper one is 21 times higher.")
def answer_share(c):
    page(c, WIDE, H)
    f = frame(c, (0, 62), (-11, 0), (1.75, 1.0, 9.9, 5.6))
    f.axes("E_0", r"\mathrm{share}", r"\mathrm{kJ/mol}", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(-10, -8, -6, -4, -2, 0), over=0.25,
           yticklabels=("10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "0.01", "1"))
    f.curve(lambda e: math.log10(total(e)), 0, 61, color=ONE, width=1.8)
    f.curve(lambda e: math.log10(share(e)), 0, 61, color=READY, width=1.8)
    a, b = f(50, math.log10(share(50))), f(50, math.log10(total(50)))
    c.segment(tuple(a), tuple(b), color=INK, width=1.2)
    label(c, b[0], b[1] + 0.1, "21 times", INK, gap=4)
    label(c, *f(27, -2.4), "enough in all", ONE)
    label(c, *f(15.5, -7), "enough along the line", READY, "center")
