"""B2, Chapter 10, fig:rsp-error. Where the oxygen of the air does not go, and where it goes."""

from _b2_10 import CARBON, WATER, card, cross, dioxide, hook, page, say, two, water
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-error-oxygen-makes-co2", size=(FULL, H), kind="drawing",
        alt="Two cards. Left, crossed out: two marked oxygen atoms of the air go to a carbon atom and make carbon dioxide. Right, with a hook: the "
            "two marked atoms end in two molecules of water, and carbon dioxide has two atoms without a mark.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.2, 0.35, 6.55, 5.85)
    card(c, 7.05, 0.35, 13.4, 5.85)
    say(c, 3.0, 5.35, "wrong")
    say(c, 9.9, 5.35, "right")
    cross(c, 1.9, 5.35)
    hook(c, 8.9, 5.35)
    two(c, 1.45, 3.9, 0.28)
    say(c, 1.45, 3.05, "from the air")
    c.circle((1.45, 1.75), 0.27, fill=CARBON, color=CARBON)
    say(c, 1.45, 1.1, "C of the food")
    c.arrow((2.3, 3.75), (3.6, 3.1), width=1.4)
    c.arrow((2.0, 1.85), (3.6, 2.6), width=1.4)
    dioxide(c, 4.85, 2.85, 0.28, True)
    say(c, 4.85, 2.05, r"$\mathrm{CO_2}$")
    two(c, 8.3, 3.9, 0.28)
    say(c, 8.3, 3.05, "from the air")
    c.arrow((9.2, 3.9), (10.3, 3.9), color=WATER, width=1.4)
    water(c, 11.0, 4.0, 0.27)
    water(c, 12.45, 4.0, 0.27)
    say(c, 11.7, 3.05, "two molecules of water")
    c.segment((7.3, 2.6), (13.15, 2.6), color="light", width=0.8, dash="dashed")
    say(c, 8.65, 1.7, "food and water")
    c.arrow((10.0, 1.7), (10.7, 1.7), width=1.4)
    dioxide(c, 11.75, 1.7, 0.26)
    say(c, 11.75, 0.95, r"$\mathrm{CO_2}$, no ring")
