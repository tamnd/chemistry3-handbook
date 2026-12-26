"""F6, Chapter 3, fig:scp-willow. The four weighings of van Helmont in pounds. The columns of the earth have a break."""

from _f6_03 import EARTH, FULL, GAIN, GREY, LEAF, W, canvas, figure, pot, say, tint, tree

S = 3.4 / 169.1875                                   # centimetres for one pound, for the tree
assert abs(GAIN - (169.1875 - 5)) < 1e-9


def column(c, x, h, colour, words, broken=False):
    c.polygon([(x - 0.5, 0.9), (x + 0.5, 0.9), (x + 0.5, 0.9 + h), (x - 0.5, 0.9 + h)], color=colour, fill=tint(colour, 0.5), width=1.0)
    if broken:
        for d in (0.0, 0.16):
            c.path([(x - 0.65, 1.9 + d), (x - 0.22, 2.08 + d), (x + 0.22, 1.82 + d), (x + 0.65, 2.0 + d)], color=EARTH, width=1.0)
        c.polygon([(x - 0.65, 1.92), (x - 0.22, 2.1), (x + 0.22, 1.84), (x + 0.65, 2.02), (x + 0.65, 2.14), (x + 0.22, 1.96), (x - 0.22, 2.22), (x - 0.65, 2.04)], color=None, fill="white")
    say(c, x, 0.9 + h + 0.3 + 0.42 * (len(words) - 1), words)


@figure("f6-03-willow-balance", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Left a small willow in a pot and beside it a large one after five years. Right four columns in pounds. The tree: 5 at the start, 169 pounds and 3 ounces at the end. "
            "The earth: 200 at the start, 200 less 2 ounces at the end. The columns of the earth have a break and look the same.")
def balance(c):
    canvas(c, FULL, 2.55)
    top = pot(c, 1.1, 0.95, 1.3, 0.95)
    tree(c, 1.1, top, 0.8, big=False)
    top = pot(c, 3.9, 0.95, 1.3, 0.95)
    tree(c, 3.9, top, 1.25)
    say(c, 1.1, 0.42, "at the start")
    say(c, 3.9, 0.42, "after five years")
    c.segment((6.0, 0.9), (W - 0.1, 0.9), color=GREY, width=1.0)
    column(c, 6.8, 5 * S, LEAF, ["5"])
    column(c, 8.4, 169.1875 * S, LEAF, ["169 and", "3 ounces"])
    column(c, 10.6, 2.6, EARTH, ["200"], True)
    column(c, 12.3, 2.6, EARTH, ["200 less", "2 ounces"], True)
    for x, words in ((6.8, "start"), (8.4, "end"), (10.6, "start"), (12.3, "end")):
        say(c, x, 0.6, words, color=GREY)
    say(c, 7.6, 0.17, r"\textbf{the tree}, in pounds")
    say(c, 11.45, 0.17, r"\textbf{the earth}, in pounds")
