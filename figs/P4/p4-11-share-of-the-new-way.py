"""P4, Chapter 11, fig:hel-share-curve. The share of the new way against the helper, with the numbers of ex:hel-share."""

from _p4_11 import FORWARD, WIDE, dots, frame, full, math, page

from chb.figlib import figure

MID = 1.0e-5 / 0.050                                   # mol/L, k0/kc
w = lambda c: full(c, MID)
assert abs(MID - 2.0e-4) < 1e-12
assert (round(w(2e-3), 2), round(w(2e-6), 2), round(w(MID / 9), 2), round(w(MID * 11), 2)) == (0.91, 0.01, 0.1, 0.92)


@figure("p4-11-share-of-the-new-way", size=(WIDE, 2.4), kind="graph",
        alt="The share of the reaction that takes the new way, from 0 to 1, against the amount of the helper in powers of ten. The curve is "
            "near zero at a millionth of a mole in a litre, one half at 0.0002 and near one at 0.01. Three points are marked: 1, 50 and 91 "
            "percent.")
def share(c):
    page(c, WIDE, 2.4)
    f = frame(c, (-6, -2), (0, 1), (1.0, 1.0, 8.6, 5.3))
    f.axes("[\\mathrm{C}]", "w", "mol/L", "", xticks=(-6, -5, -4, -3, -2), yticks=(0, 0.5, 1), over=0.3,
           xticklabels=[f"10^{{{n}}}" for n in range(-6, -1)])
    f.curve(lambda x: w(10 ** x), color=FORWARD)
    xs = (2e-6, MID, 2e-3)
    dots(c, f, [math.log10(x) for x in xs], [w(x) for x in xs], "ink", 2.2)
    for x, words, pos, gap in zip(xs, ("1 percent", "half", "91 percent"), ("above", "right", "right"), (6, 6, 9), strict=True):
        c.text(f(math.log10(x) + (0.16 if pos == "above" else 0), w(x)), words, pos=pos, gap=gap)
    c.label(f(-3.698, 0.1), "k_0/k_\\mathrm{c}", pos="right", gap=4, color="muted")
    c.helper(f(-3.699, 0), f(-3.699, 0.5))
