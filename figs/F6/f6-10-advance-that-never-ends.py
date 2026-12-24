"""F6, Chapter 10, fig:dye-advance. Advance, crop, debt, new advance: a circle with a way in and no sure way out."""

from _f6_10 import FULL, GREY, INK, SLIP, SOURCE, bold, box, figure, math, page, say, tint

STEPS = (((6.7, 5.55), "advance", "money for one season"), ((10.2, 3.4), "contract", "a mark on a paper"), ((6.7, 1.25), "crop", "worth less than it cost"), ((3.2, 3.4), "debt", "a line in the factory's book"))


@figure("f6-10-advance-that-never-ends", size=(FULL, 2.65), aspect="auto", kind="story",
        alt="Four boxes in a circle with arrows: advance, contract, crop, debt, and back to advance. A thick arrow leads from the left into the box advance. A dashed arrow with a question mark leads from the box debt out of the circle.")
def advance(c):
    page(c, FULL, 2.65)
    for a, b in ((55, 25), (-25, -55), (235, 205), (155, 125)):
        pts = [(6.7 + 3.75 * math.cos(math.radians(a + (b - a) * k / 20)), 3.4 + 2.45 * math.sin(math.radians(a + (b - a) * k / 20))) for k in range(21)]
        c.path(pts, color=INK, width=2.0, arrow="->")
    for k, ((x, y), name, words) in enumerate(STEPS):
        colour = SLIP if name == "debt" else SOURCE
        box(c, x - 2.05, y - 0.62, x + 2.05, y + 0.62, colour, tint(colour, 0.88), 1.4)
        say(c, x, y + 0.22, bold(name), size="small", color=colour)
        say(c, x, y - 0.24, words)
    c.arrow((1.3, 5.55), (4.5, 5.55), color=INK, width=2.6)
    say(c, 1.2, 5.55, "in", pos="left", size="small")
    c.path([(3.2, 2.7), (3.2, 1.25), (1.3, 1.25)], color=GREY, width=1.6, dash="dashed", arrow="->")
    say(c, 1.2, 1.25, "out?", pos="left", size="small", color=GREY)
    say(c, 6.7, 3.6, ["one turn", "each year"], color=GREY)
