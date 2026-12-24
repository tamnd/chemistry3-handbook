"""F6, Chapter 4, fig:phg-left-to-explain. Four facts that spoke against the new theory in 1796, and the year of an answer."""

from _f6_04 import FULL, SOURCE, W, box, figure, grid, page, say

ROWS = ((["Iron calx and dry charcoal", "give a gas that burns."], ["carbon monoxide,", "a second gas, 1800"], 1800),
        (["Nobody has taken oxygen", "out of muriatic acid."], ["There is none in it:", "chlorine, 1810"], 1810),
        (["You have never weighed", "your heat."], ["Right. It is no", "substance, 1850"], 1850),
        (["All metals look alike,", "and their calxes do not."], ["electrons that move", "freely in a metal, 1900"], 1900))
assert [year - 1796 for _, _, year in ROWS] == [4, 14, 54, 104]


@figure("f6-04-what-was-left-to-explain", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A table with four rows. Iron calx and dry charcoal give a gas that burns: carbon monoxide, 1800. Nobody has taken "
            "oxygen out of muriatic acid: there is none in it, 1810. Nobody has weighed heat: it is no substance, 1850. All metals "
            "look like brothers: electrons that move freely, 1900. A bar at the right shows the years of waiting: 4, 14, 54 and "
            "104.")
def what_was_left_to_explain(c):
    page(c, FULL, 2.8)
    ys = [6.95, 6.2, 4.75, 3.3, 1.85, 0.4]
    grid(c, (0.1, 4.75, 9.0, W - 0.1), ys, [(a, b, "") for a, b, _ in ROWS], head=("A follower could say", "The answer", "Waiting, in years"), lead=0.44)
    for k, (_, _, year) in enumerate(ROWS):
        y = (ys[k + 1] + ys[k + 2]) / 2
        w = 0.032 * (year - 1796)
        box(c, 9.2, y - 0.2, 9.2 + w, y + 0.2, SOURCE, None)
        say(c, 9.3 + w, y, f"{year - 1796}" , pos="right", color=SOURCE)
