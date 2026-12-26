"""F6, Chapter 3, fig:scp-two-fires. One wood in an open and in a closed fire, with the two lists of Boyle, page 49."""

from _f6_03 import CLAY, FULL, GREY, W, arrow, canvas, card, figure, flames, puff, say, stick, tint

OPEN = ("ashes", "soot")
CLOSED = ("oil", "spirit", "vinegar", "water", "charcoal")
assert not set(OPEN) & set(CLOSED)


@figure("f6-03-open-and-closed-fire", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two halves. Left: the wood burns in an open fire, and ashes and soot come out. Right: the same wood in a closed vessel over a fire, with a neck that leads into a second glass, and oil, spirit, vinegar, water and charcoal come out. No name stands on both lists.")
def fires(c):
    canvas(c, FULL, 2.45)
    half = W / 2
    for x0, title, names in ((0.1, "open fire", OPEN), (half + 0.1, "closed vessel", CLOSED)):
        card(c, x0, 0.75, x0 + half - 0.2, 6.1, GREY, 0.985)
        say(c, x0 + half / 2 - 0.1, 5.7, r"\textbf{" + title + "}", size="")
        arrow(c, (x0 + 3.45, 2.6), (x0 + 4.25, 2.6))
        for k, name in enumerate(names):
            say(c, x0 + 4.4, 2.6 + 0.34 * (len(names) - 1) - 0.68 * k, name, pos="right")
    flames(c, 0.7, 3.2, 1.2, 1.0, 5)
    stick(c, 0.6, 1.7, 3.0, 2.1, 0.2)
    flames(c, 1.0, 2.6, 2.1, 1.3, 3)
    for x in (1.3, 2.2):
        puff(c, x, 3.6, 1.4, 0.22)
    x = half + 0.1
    flames(c, x + 0.35, x + 1.95, 1.0, 0.95, 4)
    fill = tint(CLAY, 0.75)
    c.polygon([(x + 1.5, 3.5), (x + 1.75, 3.05), (x + 2.75, 2.1), (x + 2.95, 2.3), (x + 1.85, 3.5)], color=CLAY, width=1.5, fill=fill)
    c.rounded_rect(x + 0.2, 2.05, x + 2.1, 3.5, 0.6, color=CLAY, width=1.5, fill=fill)
    c.polygon([(x + 1.6, 3.42), (x + 1.95, 2.95), (x + 2.3, 2.62), (x + 2.35, 2.95), (x + 1.85, 3.46)], color=fill, width=0.1, fill=fill)
    stick(c, x + 0.5, 2.5, x + 1.75, 2.7, 0.2)
    c.rounded_rect(x + 2.6, 1.05, x + 3.4, 2.15, 0.25, color=CLAY, width=1.2, fill="#ffffff")
    say(c, x + 0.2, 4.6, "closed to the air,", color=CLAY, pos="right")
    say(c, x + 0.2, 4.1, "with a neck and a glass", color=CLAY, pos="right")
    say(c, W / 2, 0.35, "The same wood. Not one name stands on both lists.")
