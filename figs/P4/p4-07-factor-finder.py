"""P4, Chapter 7, fig:hit-finder. The still picture of the moving figure: NO with ozone and a cross section of 0.35 nm2."""

from _p4_07 import FULL, INK, MODEL, NO_O3, ONE, READY, SHAPE, SMALL, both, frame, label, math, page, share, tint

from chb.figlib import figure

H = 2.5
MARKS = ((NO_O3.all, MODEL, "all meetings"), (NO_O3.all * share(NO_O3.e0), READY, "enough energy"), (NO_O3.p * NO_O3.all * share(NO_O3.e0), INK, "measured"))


@figure("p4-07-factor-finder", size=(FULL, H), kind="graph",
        alt="A scale of powers of ten with three marks for nitrogen monoxide and ozone at a cross section of 0.35 square nanometres. All meetings give 2.0 "
            "times ten to the minus 10 cubic centimetres per second, and those with enough energy 4.2 times ten to the minus 12. The measured constant lies "
            "more than two powers of ten lower. The steric factor is 0.0041.")
def factor_finder(c):
    page(c, FULL, H)
    f = frame(c, (-19, -9), (0, 1), (0.75, 1.35, 12.75, 4.6))
    c.arrow(f(-19, 0), (13.1, 1.35), width=0.8)
    for i in range(-19, -8, 2):
        c.tick(f(i, 0), (0, -1))
        label(c, *f(i, 0), f"$10^{{{i}}}$", "ink", "below", 5)
    label(c, 6.7, 0.35, r"rate constant for one pair, cm$^3$/s", "muted", "center")
    xs = []
    for (k, col, word), y in zip(MARKS, (3.7, 2.75, 1.8), strict=True):
        x = f(math.log10(k), 0)[0]
        xs.append(x)
        c.segment((x, 1.35), (x, 1.35 + y), color=col, width=1.6)
        m, e = f"{k:.1e}".split("e")
        label(c, x, 1.25 + y, word if col == INK else rf"{word} ${m}\times10^{{{int(e)}}}$", col, "left" if col == INK else "right" if "energy" in word else "above", 5 if "all" not in word else 9)
    both(c, (xs[2], 1.75), (xs[1], 1.75), r"$P=0.0041$", SHAPE, 3, size=SMALL)
    label(c, 0.7, 5.75, "NO and ozone", INK, size="")
    c.circle((4.6, 5.75), 0.3, n=40, color=ONE, width=0.9, fill=tint(ONE, 0.7))
    label(c, 5.05, 5.75, r"$\sigma=0.35$ nm$^2$", ONE, size="")
