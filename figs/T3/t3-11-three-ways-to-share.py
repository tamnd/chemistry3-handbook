"""T3, Chapter 11, fig:fpr-three-ways. One burden of 2.5 kWh in three cuts."""

from _t3 import MASS, page, says, words
from _t3_11 import BY, CURRENT, PAPER, bar

from chb.figlib import figure

VIOLET = "#6D28D9"
INK = {"chlorine": MASS, "sodium hydroxide": PAPER, "hydrogen": VIOLET}


@figure("t3-11-three-ways-to-share", size=(5.3, 2.9), kind="graph", aspect="auto",
        alt="Three bars of the same length, 2.5 kilowatt hours, each cut into chlorine, sodium hydroxide and hydrogen. By mass: 46, 52 and 1 percent. By money: 36, 54 and 10 percent. By moles: 25, 50 and 25 percent.")
def fig(c):
    page(c, 5.3, 2.9)
    x0, long = 2.6, 10.0
    for i, (rule, share) in enumerate(BY.items()):
        y, x = 4.7 - 1.3 * i, x0
        words(c, x0 - 0.2, y + 0.4, f"by {rule}", pos="left")
        for name, s in share.items():
            bar(c, x, y, s * long, 0.8, INK[name], hatch=name == "sodium hydroxide", k=0.65)
            t = f"{100 * s:.0f}\\%"
            if s > 0.08:
                if name == "sodium hydroxide":
                    c.polygon([(x + s * long / 2 - 0.45, y + 0.15), (x + s * long / 2 + 0.45, y + 0.15), (x + s * long / 2 + 0.45, y + 0.65), (x + s * long / 2 - 0.45, y + 0.65)], fill="white", color="white", width=0.1)
                words(c, x + s * long / 2, y + 0.4, t)
            else:
                words(c, x + s * long + 0.05, y + 0.4, t, pos="right")
            x += s * long
    for x, name in ((2.6, "chlorine"), (5.6, "sodium hydroxide"), (10.2, "hydrogen")):
        bar(c, x, 6.2, 0.55, 0.4, INK[name], hatch=name == "sodium hydroxide", k=0.65)
        words(c, x + 0.7, 6.4, name, pos="right")
    says(c, 13.2, 0.55, "computed from mean prices of 2010 to 2020")
    assert CURRENT == 2.5
