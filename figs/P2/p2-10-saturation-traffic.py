"""P2, Chapter 10, fig:sto-saturation-traffic. The edge of a crystal in thin, full and too full water."""

from _p2_10 import block, box, charge, spread

from chb.figlib import FULL, figure

GLASSES = (("thin", 1, 3, 1), ("full", 3, 2, 2), ("too full", 6, 1, 3))


@figure("p2-10-saturation-traffic", size=(FULL, 2.5), panels=3, kind="particles",
        alt="Three boxes with the same crystal on the floor. In thin water there is one pair of ions, three arrows go up "
            "and one goes down. In full water there are three pairs, two arrows go up and two down. In water that is too "
            "full there are six pairs, one arrow goes up and three go down.")
def traffic(*panels):
    for c, (words, pairs, up, down) in zip(panels, GLASSES, strict=True):
        box(c, 0, 0, 7.6, 8.4)
        block(c, 0.75, 0.75, 6, 2, step=1.22)
        counts = {"Ca^2+": pairs, "CO3^2-": pairs}
        assert charge(counts) == 0
        spread(c, counts, 0.1, 4.6, 7.5, 8.3, seed=5 + pairs)
        n = up + down
        for k in range(n):
            x = 3.8 + (k - (n - 1) / 2) * 1.35
            a, b = (x, 2.75), (x, 4.3)
            c.arrow(*((a, b) if k < up else (b, a)), color="ink" if k < up else "#0F6868", width=1.6)
        c.text((3.8, -0.75), words)
        c.view(-0.2, 7.8, -1.3, 8.6)
