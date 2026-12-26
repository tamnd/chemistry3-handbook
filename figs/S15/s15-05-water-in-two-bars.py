"""S15, Chapter 5, fig:pct-water-in-two-bars. Water: the shares by number of atoms and the shares by mass."""

from _s15 import page
from _s15_05 import ball, hue, shares, shares_bar, words

from chb.figlib import FULL, figure

W = shares({"H": 2, "O": 1})
assert (f"{W['H']:.1f}", f"{W['O']:.1f}") == ("11.2", "88.8")


@figure("s15-05-water-in-two-bars", size=(FULL, 1.55), kind="drawing",
        alt="Two bars of the same length for water. By number of atoms: hydrogen has 2 of 3, and oxygen has 1 of 3. By mass: hydrogen has 11.2 percent, and oxygen has 88.8 percent.")
def f(c):
    page(c, FULL, 1.55)
    words(c, 1.0, 2.95, ["by number", "of atoms"])
    cuts = shares_bar(c, 2.3, 2.35, 10.8, [(2 / 3, "", hue("H", 0.2)), (1 / 3, "", hue("O"))], h=0.85)
    for x, s in ((cuts[0] + 1.8, "H"), (cuts[1] - 1.8, "H"), (cuts[1] + 1.0, "O")):
        ball(c, x, 2.775, s, r=0.32)
    words(c, (cuts[0] + cuts[1]) / 2, 2.775, "2 of 3")
    words(c, cuts[1] + 2.2, 2.775, "1 of 3")
    words(c, 1.0, 0.75, "by mass")
    shares_bar(c, 2.3, 0.3, 10.8, [(W["H"] / 100, r"11.2\,\%", hue("H", 0.2)), (W["O"] / 100, r"88.8\,\%", hue("O"))], h=0.85)
    words(c, 2.9, 1.42, "H")
    words(c, 8.3, 1.42, "O")
