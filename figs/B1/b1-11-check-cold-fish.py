"""B1, Chapter 11, fig:lip-cold-fish. Of 100 tails of two fish, how many have no bend, one, or two and more. Invented numbers."""

from _b1 import page
from _b1_11 import COLD, GREY, TAIL, say, tint
from chb.figlib import FULL, figure

H = 1.75
INKS = (tint(TAIL, 0.1), "#F1D58A", COLD)
FISH = (("fish A", (45, 35, 20)), ("fish B", (30, 30, 40)))


@figure("b1-11-check-cold-fish", size=(FULL, H), kind="graph",
        alt="Two bars of 100 tails each. Fish A: 45 with no bend, 35 with one, 20 with two and more. Fish B: 30 with no bend, 30 with one, 40 with two and more.")
def f(c):
    page(c, FULL, H)
    x0, x1 = 1.7, 12.9
    for x, ink, name in ((x0, INKS[0], "no bend"), (x0 + 2.6, INKS[1], "one bend"), (x0 + 5.4, INKS[2], "two bends and more")):
        c.polygon([(x, 3.83), (x + 0.28, 3.83), (x + 0.28, 4.11), (x, 4.11)], color=GREY, width=0.5, fill=ink)
        say(c, x + 0.4, 3.97, name, "ink", "right")
    for (name, parts), y in zip(FISH, (2.85, 1.75), strict=True):
        say(c, x0 - 0.2, y, name, "ink", "left")
        x = x0
        for v, ink in zip(parts, INKS, strict=True):
            w = (x1 - x0) * v / 100
            c.polygon([(x, y - 0.36), (x + w, y - 0.36), (x + w, y + 0.36), (x, y + 0.36)], color="white", width=0.8, fill=ink)
            say(c, x + w / 2, y, str(v), "ink" if ink == INKS[1] else "white")
            x += w
    say(c, x1, 0.7, "of 100 tails", "ink", "left")
