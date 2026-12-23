"""E1, Chapter 5, fig:tea-planner. The strength of a pot against the grams of water for one gram of coffee, for the yield 20.7 percent."""

from _e1_05 import HARD, TEAL, lines, page, say, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

YIELD = 20.7


def strength(r):
    """Dissolved mass in all the water, in percent."""
    d = YIELD / 100
    return 100 * d / (r + d)


assert round(strength(500 / 30), 2) == 1.23


@figure("e1-05-brew-planner", size=(FULL, 2.35), kind="graph",
        alt="A falling curve: strength in percent against grams of water for one gram of coffee, from 4 percent at 5 to 0.8 percent at 25. A point marks 30 g of coffee with 500 g of "
            "water, at 1.23 percent.")
def planner(c):
    page(c, FULL, 2.35)
    f = ph.Frame(c, (0, 27), (0, 5), box=(0.9, 0.85, 8.2, 5.0))
    f.axes("", "", xticks=(5, 10, 15, 20, 25), yticks=range(6))
    say(c, 1.1, 5.55, "strength in percent", pos="right")
    say(c, 8.5, 0.85, "grams of water", pos="right")
    say(c, 8.5, 0.43, "for 1 g of coffee", pos="right")
    c.path([f(r / 4, strength(r / 4)) for r in range(20, 101)], color=HARD, width=1.8)
    p = f(500 / 30, strength(500 / 30))
    c.circle(p, 0.13, color=TEAL, width=0.8, fill=TEAL)
    c.rounded_rect(8.9, 2.2, 12.6, 4.95, 0.15, color=TEAL, width=0.9, fill=tint(TEAL, 0.92), layer=FILL)
    lines(c, 9.15, 4.5, ("30 g of coffee", "500 mL of water", r"\\textbf{strength 1.23\\,\\%}".replace("\\\\", "\\"), "dissolved 6.2 g"), step=0.62, pos="right")
