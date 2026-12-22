"""F2, Chapter 11, fig:air-gas-bottle. A gas bottle in use on its chain, and one on a cart with its cap. An idea, no real model."""

from _f2_11 import STEEL, tint
from _f2_11_line import gas_bottle

from chb.figlib import figure


@figure("f2-11-gas-bottle", size=(3.18, 2.3), kind="drawing",
        alt="(a) A steel gas bottle stands at a wall. A chain in the upper half holds it, and a regulator with two gauges sits on its valve. "
            "(b) A gas bottle without a regulator leans on a cart with two wheels. A cap covers its valve, and a strap holds it.")
def bottle(c):
    c.view(0, 8.04, 0, 5.81)
    c.text((0.05, 5.5), "(a)", pos="right", gap=0, color="mutedtext")
    c.text((4.35, 5.5), "(b)", pos="right", gap=0, color="mutedtext")
    c.polygon([(0.55, 0.3), (0.8, 0.3), (0.8, 5.2), (0.55, 5.2)], fill=tint(STEEL, 0.75), color=None)
    c.segment((0.55, 0.3), (3.6, 0.3), color="ink", width=1.4)
    c.segment((0.8, 2.7), (1.3, 2.7), color="ink", width=1.4)
    gas_bottle(c, 1.75, 0.32, chain=2.38)
    c.text((2.45, 2.7), "chain", pos="right", gap=0)
    c.text((2.35, 3.55), "regulator", pos="right", gap=0)
    c.segment((2.6, 3.72), (2.3, 4.0), color="mutedtext", width=0.8)
    # the cart
    c.segment((4.6, 0.3), (8.0, 0.3), color="ink", width=1.4)
    c.path([(5.0, 4.9), (5.35, 4.7), (5.35, 0.62), (6.7, 0.62)], color="#4A4A4A", width=2.6)
    gas_bottle(c, 5.98, 0.68, cap=True)
    c.segment((5.35, 2.9), (6.46, 2.9), color="#C2571A", width=2.6)
    c.circle((5.35, 0.62), 0.3, fill="#4A4A4A", color="ink", width=0.8)
    c.circle((5.35, 0.62), 0.1, fill="white", color=None)
    c.text((6.7, 4.6), "cap", pos="right", gap=0)
    c.text((6.7, 2.9), "strap", pos="right", gap=0)
