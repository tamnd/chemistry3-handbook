"""P1, Chapter 11, fig:sha-one-number-two-angles. The angle between bonds when a lone pair pushes harder than a bond."""

import numpy as np
from _p1_11b import H2O, NH3, W, one_pair, two_pairs

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("p1-11-one-number-two-angles", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the angle between two bonds against the push of a lone pair, from 1 to 1.6 times that of a bond. "
            "Two curves start at 109.5 degrees and fall: slowly with one lone pair, faster with two. At 1.25 the first is "
            "at the measured angle of ammonia, 106.7 degrees, and the second at 104.4 degrees, beside the measured angle of water.")
def one_number_two_angles(c):
    f = ph.Frame(c, (1.0, 1.62), (98, 111))
    f.axes("w", r"\theta", "", r"^\circ", xticks=[1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6], yticks=[98, 100, 102, 104, 106, 108, 110],
           grid=False, over=(0.02, 0.4))
    x = np.linspace(1, 1.6, 31)
    one, two = [one_pair(w) for w in x], [two_pairs(w) for w in x]
    c.path(list(zip(x, one, strict=True)), color="accent", width=1.6)
    c.path(list(zip(x, two, strict=True)), color="accent", width=1.6, dash="dashed")
    c.text((1.45, one_pair(1.45)), "one lone pair", pos="above right", color="accent", gap=2)
    c.text((1.5, two_pairs(1.5)), "two lone pairs", pos="below left", color="accent", gap=2)
    c.path([(1.0, NH3), (W, NH3), (W, 98)], color="ink", width=0.8, dash="dotted")
    c.path([(W, two_pairs(W)), (1.0, two_pairs(W))], color="ink", width=0.8, dash="dotted")
    c.point((W, NH3), r=2.6)
    c.point((W, two_pairs(W)), r=2.6, hollow=True)
    c.text((W, NH3), f"ammonia, measured {NH3:.1f}°", pos="above right", gap=3)
    for k, words in enumerate(("water", f"forecast {two_pairs(W):.1f}°", f"measured {H2O:.1f}°")):
        c.text((W - 0.005, 103.7 - 0.85 * k), words, pos="left", gap=2)
