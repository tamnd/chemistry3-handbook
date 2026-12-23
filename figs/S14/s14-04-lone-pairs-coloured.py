"""S14, Chapter 4, fig:shr-lone-pairs-coloured. Shared and lone pairs of five molecules, counted."""

from _s14_04 import AMMONIA, CH3CL, HF, LONE, METHANE, SHARED, WATER, draw, page, words
from chb.figlib import FULL, figure

FIVE = [("CH_4", METHANE, 0), ("NH_3", AMMONIA, 0), ("H_2O", WATER, 0), ("HF", HF, -0.5), ("CH_3Cl", CH3CL, -0.1)]
assert [(d.shared, d.pairs) for _, d, _ in FIVE] == [(4, 0), (3, 1), (2, 2), (1, 3), (4, 3)]


@figure("s14-04-lone-pairs-coloured", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Five Lewis structures with shared and lone pairs in two colours. Methane has 4 shared and 0 lone pairs, ammonia 3 and 1, "
            "water 2 and 2, hydrogen fluoride 1 and 3, chloromethane 4 and 3.")
def lone_pairs(c):
    page(c, FULL, 1.6)
    w = 2.54 * FULL / 5.35
    for k, (name, d, dx) in enumerate(FIVE):
        x = 0.95 + w * (k + 0.12) + (0.18 if k == 4 else 0)
        draw(c, d, (x + 0.9 * dx, 2.6 if k != 2 else 2.85), bond=0.9)
        c.label((x, 0.9), rf"\mathrm{{{name}}}", pos="center")
        words(c, (x - 0.32, 0.35), f"{d.shared}", SHARED)
        words(c, (x + 0.32, 0.35), f"{d.pairs}", LONE)
