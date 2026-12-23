"""P4, Chapter 8, fig:pas-factors-of-the-count. The six factors of ex:pas-hydrogen as steps on a ruler of powers of ten."""

from _p4_08 import BACK, FULL, INK, PASS, WAY, frame, math, page, text

from chb.figlib import figure

H = 3.0
STEPS = (("start", r"$k_\mathrm{B}T/h$", 6.25e12), ("two ways", r"$\times\,2$", 2), ("flying", r"$\times\,1.9 \times 10^{-24}$", 1.86e-24), ("turning", r"$\times\,5.7$", 5.7),
         ("swinging", r"$\times\,1.03$", 1.03), ("height", r"$\times\,3.9 \times 10^{-7}$", 3.9e-7))
END = math.log10(math.prod(v for _, _, v in STEPS))
assert abs(END - math.log10(5.3e-17)) < 0.01


@figure("p4-08-factors-of-the-count", size=(FULL, H), kind="graph",
        alt="A ruler of powers of ten from minus 20 to 15 with six rows. The product starts at 12.8, goes to 13.1 with the factor 2, falls to minus 10.6 with flying, rises to minus 9.9 with turning, stays with swinging, "
            "and falls to minus 16.3 with the height.")
def factors(c):
    page(c, FULL, H)
    f = frame(c, (-20, 15), (-0.7, 6.2), (2.0, 0.95, 11.6, 6.9))
    f.axes("", "", "", "", xticks=range(-20, 16, 5), yticks=(), xticklabels=[rf"10^{{{n}}}" for n in range(-20, 16, 5)], over=0.1)
    at = 0.0
    for i, (name, factor, v) in enumerate(STEPS):
        y, new = 5.6 - i, at + math.log10(v)
        text(c, 1.75, f(0, y)[1], name, INK, "left", gap=0)
        k = BACK if v < 1e-3 else WAY
        if i:
            c.segment(f(at, y + 1), f(at, y), color="muted", width=0.7, dash="dashed")
            if abs(new - at) > 0.5:
                c.arrow(f(at, y), f(new, y), color=k, width=2.6 if v < 1e-3 else 1.8)
            c.text(f((at + new) / 2, y) if v < 1e-3 else f(max(at, new), y), factor, pos="above" if v < 1e-3 else "right" if new < 0 else "left", gap=5 if v < 1e-3 else 9, color=k)
        else:
            c.text(f(new, y), factor, pos="left", gap=7, color=INK)
        c.circle(f(new, y), 0.09, n=30, color=INK if i < 5 else PASS, fill=INK if i < 5 else PASS)
        at = new
    c.text(f(at, 0.6), r"$5.3 \times 10^{-17}$ cm$^3$/s", pos="below right", gap=6, color=PASS)
