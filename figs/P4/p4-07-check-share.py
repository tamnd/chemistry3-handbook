"""P4, Chapter 7, fig:hit-check-share. The ladder of the shares without its rungs, with two marked points."""

from _p4_07 import INK, READY, WIDE, frame, label, math, page, share

from chb.figlib import figure

H = 2.4
assert round(math.log10(share(68.5)), 2) == -12


@figure("p4-07-check-share", size=(WIDE, H), kind="graph",
        alt="A straight falling line on powers of ten against the threshold. The share is 1 at a threshold of zero, and it is ten to the minus 12 at 68.5 "
            "kJ/mol. No other point is marked.")
def check_share(c):
    page(c, WIDE, H)
    f = frame(c, (0, 80), (-14, 0), (1.75, 1.0, 9.9, 5.2))
    f.axes("E_0", r"\mathrm{share}", r"\mathrm{kJ/mol}", "", xticks=(0, 68.5), yticks=(-12, -9, -6, -3, 0), over=0.25, xticklabels=("0", "68.5"),
           yticklabels=("10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"))
    f.curve(lambda e: math.log10(share(e)), 0, 79, color=READY, width=1.8)
    c.point(f(0, 0), color=INK, r=2.6)
    c.point(f(68.5, -12), color=INK, r=2.6)
    label(c, *f(45, -3.2), "25 °C", "muted")
