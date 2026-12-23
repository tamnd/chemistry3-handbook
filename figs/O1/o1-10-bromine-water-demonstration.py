"""O1, Chapter 10, fig:alk-orange-tubes. Orange water with an alkane and with an alkene, before and after. Drawn; the colours are for the eye only."""

from _o1_10 import GREY, ORANGE, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.75
PALE = tint("#60A5FA", 0.88)
CLEAR = tint("#94A3B8", 0.86)


def tube(c, x, y, lower, upper):
    """A tube with its lowest point at y: water below, the lighter liquid above it."""
    w, r, mid, top, rim = 0.42, 0.42, y + 1.5, y + 2.6, y + 3.5
    c.path([(x - w, mid), (x - w, y + r), (x - 0.86 * w, y + 0.21), (x - 0.5 * w, y + 0.056), (x, y), (x + 0.5 * w, y + 0.056), (x + 0.86 * w, y + 0.21),
            (x + w, y + r), (x + w, mid)], fill=lower, color=None, closed=True)
    c.path([(x - w, mid), (x - w, top), (x + w, top), (x + w, mid)], fill=upper, color=None, closed=True)
    for h in (mid, top):
        c.segment((x - w, h), (x + w, h), color="muted", width=0.6)
    c.path([(x - w - 0.08, rim), (x - w, rim - 0.06), (x - w, y + r), (x - 0.86 * w, y + 0.21), (x - 0.5 * w, y + 0.056), (x, y), (x + 0.5 * w, y + 0.056),
            (x + 0.86 * w, y + 0.21), (x + w, y + r), (x + w, rim - 0.06), (x + w + 0.08, rim)], width=0.9)
    return mid, top


@figure("o1-10-bromine-water-demonstration", size=(FULL, H), kind="drawing",
        alt="Two pairs of tubes. Each tube has water below and a lighter clear liquid above. With cyclohexane the water is orange before, and after it the water is pale and the upper "
            "layer is orange. With cyclohexene the water is orange before, and after it both layers have no colour.")
def tubes(c):
    page(c, FULL, H)
    strong, pale = tint(ORANGE, 0.25), tint(ORANGE, 0.85)
    for x, name, low, up, said in ((3.36, "cyclohexane", pale, strong, "the colour moves up"), (10.1, "cyclohexene", PALE, CLEAR, "the colour goes")):
        words(c, x, 6.6, name)
        tube(c, x - 1.35, 1.75, strong, CLEAR)
        tube(c, x + 1.35, 1.75, low, up)
        c.path([(x - 0.5, 3.6), (x + 0.5, 3.6)], width=0.9, arrow="->")
        words(c, x - 1.35, 1.3, "before", GREY)
        words(c, x + 1.35, 1.3, "after", GREY)
        words(c, x, 0.5, said)
    words(c, 6.73, 4.0, "the liquid", GREY)
    words(c, 6.73, 2.6, "water", GREY)
    for side in (-1, 1):
        c.segment((6.73 + side * 0.95, 4.0), (6.73 + side * 1.38, 4.0), color=GREY, width=0.5)
        c.segment((6.73 + side * 0.6, 2.6), (6.73 + side * 1.38, 2.6), color=GREY, width=0.5)
