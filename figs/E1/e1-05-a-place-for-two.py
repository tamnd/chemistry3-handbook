"""E1, Chapter 5, fig:tea-place. Adenosine and caffeine at the same place on a nerve cell. The shapes are an idea and no real shapes."""

from _e1_05 import CAFFEINE, GREEN, lines, page, polar, say, tint

from chb.figlib import FILL, FULL, MARK, figure

CELL = "#E5E7EB"


def key(c, x, y, colour, words, notch):
    """A guest with a round foot that fits in the place. The one with the notch cannot press the button."""
    foot = [polar((x, y), a, 0.62) for a in range(180, 361, 12)]
    top = [(x + 0.62, y + 0.75), (x - 0.62, y + 0.75)] if not notch else [(x + 0.62, y + 0.45), (x + 0.2, y + 0.45), (x + 0.2, y + 0.95), (x - 0.62, y + 0.95)]
    if notch:
        foot = [q for q in foot if abs(q[0] - x) > 0.3]
        foot = [q for q in foot if q[0] < x] + [(x - 0.28, y - 0.2), (x + 0.28, y - 0.2)] + [q for q in foot if q[0] > x]
    c.path(foot + top, closed=True, color=colour, width=1.2, fill=tint(colour, 0.55), layer=MARK)
    say(c, x, y + 1.35, words, colour)


@figure("e1-05-a-place-for-two", size=(FULL, 2.45), kind="drawing",
        alt="Two drawings of the edge of a nerve cell with a round place in it. Left adenosine sits in the place, touches the button at its ground, and the message slow down goes into "
            "the cell. Right caffeine sits in the place, does not touch the button, and no message goes in. A second adenosine finds the place taken.")
def place(c):
    page(c, FULL, 2.45)
    for x, guest, notch, colour in ((3.1, "adenosine", False, GREEN), (10.1, "caffeine", True, CAFFEINE)):
        hollow = [polar((x, 3.35), a, 0.72) for a in range(180, 361, 10)]
        c.path([(x - 2.9, 0.75), (x - 2.9, 3.45), (x - 0.72, 3.45), *hollow, (x + 0.72, 3.45), (x + 2.9, 3.45), (x + 2.9, 0.75)], closed=True, color=None, fill=CELL, layer=FILL)
        c.path([(x - 2.9, 3.45), (x - 0.72, 3.45), *hollow, (x + 0.72, 3.45), (x + 2.9, 3.45)], width=1.6)
        c.path([(x - 0.22, 2.64), (x - 0.22, 2.88 if notch else 2.74), (x + 0.22, 2.88 if notch else 2.74), (x + 0.22, 2.64)], closed=True, color="ink", width=0.8, fill="#F59E0B")
        key(c, x, 3.38, colour, guest, notch)
        say(c, x - 2.75, 1.05, "nerve cell", "mutedtext", "right")
    c.arrow((3.1, 2.55), (3.1, 1.75), color=GREEN, width=2.0)
    say(c, 3.35, 2.05, "slow down", pos="right")
    say(c, 10.1, 2.05, "no message")
    c.path([polar((12.35, 4.6), a, 0.45) for a in range(180, 361, 12)] + [(12.8, 5.15), (11.9, 5.15)], closed=True, color=GREEN, width=1.0, fill=tint(GREEN, 0.55))
    lines(c, 12.35, 5.75, ("no room",), colour=GREEN)
