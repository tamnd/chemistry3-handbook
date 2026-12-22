"""F2, Chapter 7, fig:cry-two-drops. What stays and what comes out when 100 g of water, full at 50 degrees, cool to 20 degrees."""

from _f2_07 import tint
from _f2_07_curves import SALT, SALT_COLOUR, SUGAR, SUGAR_COLOUR, at

from chb.figlib import FULL, figure

HOT, COLD = 50, 20
OUT = [(at(r, HOT) - at(r, COLD), 100 * (1 - at(r, COLD) / at(r, HOT))) for r in (SUGAR, SALT)]
assert [round(a, 2) for a, _ in OUT] == [56.5, 0.85] and [round(p) for _, p in OUT] == [22, 2]


@figure("f2-07-two-drops-of-the-curve", size=(FULL, 1.9), kind="graph",
        alt="Two horizontal bars. Sugar: 260.4 grams were dissolved at 50 degrees, 203.9 grams stay at 20 degrees and 56.5 grams come out, 22 percent. "
            "Salt: 36.67 grams were dissolved, 35.82 grams stay and 0.85 grams come out, 2 percent.")
def drops(c):
    c.view(-2.6, 21.5, -0.4, 5.6)
    k = 15 / 260.4
    for y, name, rows, colour, (out, share) in ((3.0, "sugar", SUGAR, SUGAR_COLOUR, OUT[0]), (0.5, "salt", SALT, SALT_COLOUR, OUT[1])):
        stay, full = k * at(rows, COLD), k * at(rows, HOT)
        c.path([(0, y), (stay, y), (stay, y + 1.3), (0, y + 1.3)], closed=True, fill=tint(colour, 0.35), color=colour, width=0.8)
        c.path([(stay, y), (full, y), (full, y + 1.3), (stay, y + 1.3)], closed=True, fill=tint(colour, 0.85), color=colour, width=0.8)
        c.text((-0.3, y + 0.65), name, pos="left", gap=0, color=colour)
        c.text((stay / 2, y + 0.65), f"{at(rows, COLD):.1f} g", gap=0, size="small")
        c.text((stay + (full - stay) / 2 if name == "sugar" else full + 0.4, y + 0.65), f"{out:.1f} g" if name == "sugar" else f"{out:.2f} g come out", pos="center" if name == "sugar" else "right",
               gap=0, size="small")
        c.text((full + 0.4 if name == "sugar" else 8.4, y + 0.65), f"{share:.0f} percent", pos="right", gap=0)
    c.text((0, 4.75), "stays in the water at 20 °C", pos="right", gap=0, size="small")
    c.text((k * 260.4, 4.75), "comes out", pos="left", gap=0, size="small")
