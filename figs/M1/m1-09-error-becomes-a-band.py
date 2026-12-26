"""M1, Chapter 9, fig:cop-error-becomes-a-band. The printed pair 3.50 ± 0.70 and 0.20 ± 0.21 of the fluorostyrene with methyl methacrylate, with the band of all pairs inside the two errors."""

from _m1_09 import FLUORO, ONE, TWO, chain_share, curve, page, square, tint, words
from chb.figlib import FULL, figure


@figure("m1-09-error-becomes-a-band", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The curve of the pair 3.50 and 0.20 in the square diagram inside a band. The band is wide at the left, where the mixture has little of monomer 1, from 0.22 to 0.60 at the mixture 0.1, and thin at the right.")
def error_becomes_a_band(c):
    page(c, FULL, 3.2)
    f = square(c, (1.5, 1.25, 7.0, 6.75), "share of the fluorostyrene in the mixture", "share in the chain")
    xs = [k / 120 for k in range(121)]
    low, high = [chain_share(x, 2.8, 0.41) for x in xs], [chain_share(max(x, 1e-6), 4.2, 0) if x else 0 for x in xs]
    high[0] = 0.5
    c.polygon([f(x, y) for x, y in zip(xs, low, strict=True)] + [f(x, y) for x, y in reversed(list(zip(xs, high, strict=True)))], fill=tint(ONE, 0.75), color=ONE, width=0.6)
    curve(c, f, *FLUORO)
    c.segment(f(0.1, chain_share(0.1, 2.8, 0.41)), f(0.1, chain_share(0.1, 4.2, 0)), color=TWO, width=1.8)
    words(c, 7.6, 6.1, r"$r_1 = 3.50 \pm 0.70$", pos="right")
    words(c, 7.6, 5.5, r"$r_2 = 0.20 \pm 0.21$", pos="right")
    words(c, 7.6, 4.4, "at the mixture 0.1 the chain", pos="right", colour=TWO)
    words(c, 7.6, 3.95, "may be 0.22 or 0.60", pos="right", colour=TWO)
    words(c, 7.6, 2.8, "at 0.75 it is 0.89 to 0.93", pos="right", colour=ONE)
