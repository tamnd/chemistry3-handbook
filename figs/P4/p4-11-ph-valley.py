"""P4, Chapter 11, fig:hel-ph-valley. The best curve, and what each of the three constants does when it is three times as large."""

from _p4_11 import BACK, FORWARD, FULL, HIDDEN, K0, K_SEEN, KH, KOH, PH, dots, frame, math, np, page, ph_law

from chb.figlib import figure

LG = math.log10
_all = [ph_law(4.6, *k) / ph_law(4.6) for k in ((3 * K0, KH, KOH), (K0, 3 * KH, KOH), (K0, KH, 3 * KOH))]
assert _all[0] > 2.8 and max(_all[1:]) < 1.01        # each constant has its own piece


@figure("p4-11-ph-valley", size=(FULL, 3.0), kind="graph",
        alt="The rate constant in powers of ten against the pH with thirteen points and the best curve. Three thin curves show what happens with "
            "one constant three times as large: the first lifts only the left arm, the second only the floor, the third only the right arm.")
def valley(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 10), (-2, 0.5), (1.5, 1.05, 12.9, 6.9))
    f.axes("\\mathrm{pH}", "k'", "", "1/min", xticks=range(0, 11, 2), yticks=(-2, -1, 0), over=0.3, yticklabels=["0.01", "0.1", "1"])
    f.curve(lambda x: LG(ph_law(x)), 0, 9.6, color="ink", width=2.0, n=300)
    for k, colour, span in (((K0, 3 * KH, KOH), FORWARD, (0, 3.9)), ((3 * K0, KH, KOH), HIDDEN, (0, 9.6)), ((K0, KH, 3 * KOH), BACK, (5.7, 9.15))):
        f.curve(lambda x, k=k: LG(ph_law(x, *k)), *span, color=colour, width=1.2, dash="dashed", n=300)
    dots(c, f, PH, np.log10(K_SEEN), "ink", 2.0)
    c.label(f(0.75, 0.22), "k_\\mathrm{H} \\times 3", pos="right", gap=0, color=FORWARD)
    c.label(f(4.6, LG(3 * K0)), "k_0 \\times 3", pos="above", gap=4, color=HIDDEN)
    c.label(f(8.15, 0.05), "k_\\mathrm{OH} \\times 3", pos="left", gap=0, color=BACK)
    c.text(f(4.6, LG(K0)), "best", pos="below", gap=5)
