"""F6, Chapter 3, fig:scp-missing-pan. The balance of the willow: two pans that van Helmont had, and the third one that was missing."""

from _f6_03 import EARTH, FULL, GREY, LEAF, SLIP, W, WATER, canvas, figure, say, tint, tree


def pan(c, x, y, words, colour, there=True):
    dash = "solid" if there else "dashed"
    for d in (-0.95, 0.95):
        c.path([(x, 4.55), (x + d, y)], color=GREY if there else SLIP, width=0.8, dash=dash)
    c.polygon([(x - 1.15, y), (x + 1.15, y), (x + 0.8, y - 0.4), (x - 0.8, y - 0.4)], color=colour, fill=tint(colour, 0.7) if there else "white", width=1.3, dash=dash)
    say(c, x, y - 0.8, words, color=colour)


@figure("f6-03-missing-pan", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A balance with a long beam. On the left hangs a tree with its gain of 164 pounds. On the right hang three pans: earth, with 2 ounces; water, not weighed; and a dashed one, air, that was missing. A question mark stands over it.")
def pans(c):
    canvas(c, FULL, 2.45)
    c.polygon([(5.2, 0.35), (6.4, 0.35), (5.88, 0.75), (5.88, 4.65), (5.72, 4.65), (5.72, 0.75)], color=GREY, fill=tint(GREY, 0.6), width=1.0)
    c.segment((1.6, 4.55), (W - 0.3, 4.55), color=GREY, width=3.0)
    c.circle((5.8, 4.55), 0.16, color=GREY, fill="white", width=1.2)
    pan(c, 1.95, 2.0, ["the tree:", "164 pounds more"], LEAF)
    tree(c, 1.95, 2.0, 0.8)
    pan(c, 7.6, 2.0, ["the earth:", "2 ounces less"], EARTH)
    c.polygon([(7.35, 2.0), (7.85, 2.0), (7.6, 2.2)], color=EARTH, fill=tint(EARTH, 0.3), width=0.8)
    pan(c, 9.95, 2.0, ["the water:", "not weighed"], WATER)
    for dx in (-0.4, 0, 0.4):
        c.circle((9.95 + dx, 2.14), 0.13, color=WATER, fill=tint(WATER, 0.4), width=0.8)
    pan(c, 12.25, 2.0, ["the air:", "missing"], SLIP, False)
    say(c, 12.25, 2.65, r"\textbf{?}", color=SLIP, size="Large")
    say(c, 1.95, 5.3, "What did it gain?")
    say(c, 9.95, 5.3, "Where did this come from?")
