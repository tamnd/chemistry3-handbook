"""P2, Chapter 10, fig:sto-misconception-saturated. Three drawings of saturated salt water; the reader chooses the right one."""

from _p2_10 import KIND, block, box, disc, places, spread

from chb.figlib import FULL, figure

PAIRS = 3


@figure("p2-10-misconception-saturated", size=(FULL, 2.6), panels=3, kind="particles",
        alt="Three boxes with the same crystal of sodium and chloride ions on the floor. In (a) three pairs of ions swim over "
            "it, with one arrow up and one down. In (b) three sodium and three chloride ions are apart, with two arrows up "
            "and two down. In (c) the six ions are apart and there is no arrow.")
def saturated(*panels):
    for c, tag in zip(panels, "abc", strict=True):
        box(c, 0, 0, 7.6, 8.4)
        block(c, 0.85, 0.75, 6, 2, pair=("Na+", "Cl-"), step=1.18)
        if tag == "a":
            ra, rb = KIND["Na+"][0], KIND["Cl-"][0]
            for x, y in places(0.1, 4.6, 7.5, 8.3, [ra + rb] * PAIRS, seed=4, gap=0.15):
                disc(c, (x - rb, y), "Na+")
                disc(c, (x + ra, y), "Cl-")
        else:
            spread(c, {"Na+": PAIRS, "Cl-": PAIRS}, 0.1, 4.6, 7.5, 8.3, seed=9 if tag == "b" else 12, gap=0.25)
        n = {"a": 2, "b": 4, "c": 0}[tag]
        for k in range(n):
            x = 3.8 + (k - (n - 1) / 2) * 1.35
            a, b = (x, 2.65), (x, 4.2)
            c.arrow(*((a, b) if k % 2 else (b, a)), color="#0F6868" if k % 2 else "ink", width=1.6)
        c.view(-0.2, 7.8, -0.2, 8.6)
