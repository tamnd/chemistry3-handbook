"""P4, Chapter 7, fig:hit-weak. How the uncertainty of the area and of the measured factor go into P."""

from _p4_07 import FULL, INK, MODEL, NO_O3, ONE, READY, area, frame, label, math, page

from chb.figlib import figure

H = 2.25
AREA = 1.5
BOTH = math.exp(math.hypot(math.log(AREA), NO_O3.u))
assert (f"{NO_O3.p / BOTH:.0e}", f"{NO_O3.p * BOTH:.0e}") == ("2e-03", "9e-03")


@figure("p4-07-which-number-is-weak", size=(FULL, H), kind="graph",
        alt="Three bars on a scale of powers of ten for the steric factor of nitrogen monoxide and ozone. The area can be wrong by a factor of 1.5, the "
            "measured factor A by a factor of 2.0. Both together give a range from 0.002 to 0.009 around 0.0041.")
def which_number_is_weak(c):
    page(c, FULL, H)
    f = frame(c, (-3.2, 0.1), (0, 1), (4.6, 1.2, 12.7, 5.2))
    c.arrow(f(-3.2, 0), (13.1, 1.2), width=0.8)
    for v in (0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1):
        x = f(math.log10(v), 0)
        c.tick(x, (0, -1))
        if v in (0.001, 0.01, 0.1, 1):
            label(c, *x, f"{v:g}", "ink", "below", 5)
    label(c, 8.65, 0.3, r"steric factor $P$ of NO and ozone", "muted", "center")
    m = math.log10(NO_O3.p)
    c.segment(f(m, 0), f(m, 1.0), color="muted", width=0.7, dash="dashed")
    c.segment(f(0, 0), f(0, 1.0), color=MODEL, width=1.2)
    label(c, *f(0, 0.93), "two balls", MODEL, "left", 5)
    for y, u, col, word in ((0.8, AREA, ONE, "the area, a factor of 1.5"), (0.5, math.exp(NO_O3.u), READY, "the measured $A$, a factor of 2.0"), (0.2, BOTH, INK, "both together")):
        a, b, d = f(m - math.log10(u), y), f(m + math.log10(u), y), f(m, y)
        c.segment(tuple(a), tuple(b), color=col, width=3.2)
        c.point(tuple(d), color=col, r=3)
        label(c, 0.3, d[1], word, col)
    label(c, *f(m + math.log10(BOTH), 0.2), "0.002 to 0.009", INK, gap=6)
