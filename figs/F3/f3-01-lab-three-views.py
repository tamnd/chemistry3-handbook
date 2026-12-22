"""F3, Chapter 1, fig:val-lab-three-views. One drop: the display that stands still, the molecules, and the rule of the scale."""

from _f3_01 import MEAN, READ, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

DROP = 0.048 / 18.015 * 6.022e23                       # molecules in one drop
assert f"{DROP:.1e}" == "1.6e+21" and f"{1 / 0.048:.0f}" == "21"


@figure("f3-01-lab-three-views", size=(FULL, 2.2), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: three displays, 143 grams after drops 23 and 24, and 144 grams after drop 25. What the particles do: "
            "a drop with 1.6 times ten to the 21 molecules hangs at the tip. What the symbols say: the display is the step times the whole "
            "number nearest to the mass divided by the step.")
def lab_three_views(cs):
    see, drop, says = ch.three_views(*cs)
    for k, (n, m) in enumerate(((23, "143 g"), (24, "143 g"), (25, "144 g"))):
        y = 6.5 - 2.4 * k
        see.rounded_rect(5.0, y, 9.2, y + 1.5, 0.15, width=0.8, color=MEAN if n == 25 else "ink", fill="white")
        see.text((7.1, y + 0.75), m, pos="center", color=MEAN if n == 25 else "ink")
        see.text((4.6, y + 0.75), f"drop {n}", pos="left", gap=0, color="muted")
    drop.path([(4.0, 8.9), (4.0, 7.2), (4.55, 6.7), (4.55, 5.2), (5.45, 5.2), (5.45, 6.7), (6.0, 7.2), (6.0, 8.9)], width=1.0)
    drop.circle((5.0, 4.35), 0.95, fill=tint(READ, 0.6), color=READ, width=0.8)
    drop.polygon([(4.57, 5.2), (5.43, 5.2), (5.43, 6.7), (5.9, 7.2), (4.1, 7.2), (4.57, 6.7)], fill=tint(READ, 0.6), color=None)
    drop.text((5.0, 2.5), "0.048 g of water", pos="center")
    drop.label((5.0, 1.3), r"1.6\times10^{21}\ \text{molecules}", pos="center", color=READ)
    says.label((5.0, 7.0), r"R = d \times n", pos="center")
    says.text((5.0, 5.2), "n: the whole number", pos="center")
    says.label((5.0, 4.0), r"\text{nearest to } m/d", pos="center")
    says.label((5.0, 1.9), r"\text{a jump: } m/d = n + \tfrac{1}{2}", pos="center", color=MEAN)
