"""F6, Chapter 10, fig:dye-check-machine. Check question: five things and the door of a research laboratory."""

from _f6_10 import BLUE, FULL, GREY, INK, SOFT, WOOD, bold, box, figure, page, rect, sack, say, tint

THINGS = (("a", ["a ton of", "blue powder"]), ("b", ["``these forty", "do not hold''"]), ("c", ["a patent"]), ("d", ["a test of", "a delivery"]), ("e", ["the same blue,", "half the price"]))


def sheet(c, x, y, seal=False, tick=False):
    """A sheet of paper with lines."""
    rect(c, x - 0.55, y, x + 0.55, y + 1.45, GREY, "white", 1.0)
    for k in range(5):
        c.segment((x - 0.38, y + 1.2 - 0.2 * k), (x + (0.38 if k % 2 == 0 else 0.2), y + 1.2 - 0.2 * k), color=SOFT, width=1.2)
        if tick:
            c.segment((x - 0.42, y + 1.14 - 0.2 * k), (x - 0.3, y + 1.26 - 0.2 * k), color="#B45309", width=1.2)
    if seal:
        c.circle((x + 0.25, y + 0.25), 0.17, n=30, color="#B45309", fill=tint("#B45309", 0.4), width=1.0)


@figure("f6-10-check-machine", size=(FULL, 1.9), aspect="auto", kind="story",
        alt="On the left a door with the word research laboratory. On the right five things with letters: a, a sack, a ton of blue powder; b, a sheet, these forty do not hold; c, a sheet with a seal, a patent; d, a glass, a test of a delivery; e, two sacks "
            "with an arrow, the same blue for half the price.")
def door(c):
    page(c, FULL, 1.9)
    rect(c, 0.1, 0.75, 2.4, 4.6, GREY, "#F3F1EC", 1.2)
    rect(c, 0.55, 0.75, 1.95, 3.55, WOOD, tint(WOOD, 0.5), 1.4)
    c.circle((1.75, 2.1), 0.07, n=20, color=INK, fill=INK, width=0.5)
    say(c, 1.25, 4.3, ["research", "laboratory"], lead=0.38)
    for k, (letter, words) in enumerate(THINGS):
        x = 3.75 + 2.15 * k
        box(c, x - 0.98, 0.2, x + 0.98, 4.6, SOFT, "#FAFAF7", 0.9)
        say(c, x, 4.25, bold(f"({letter})"), size="small")
        say(c, x, 1.15, words)
        if letter == "a":
            sack(c, x, 1.85, [], BLUE, 1.5, 1.85)
        elif letter in "bc":
            sheet(c, x, 2.1, seal=letter == "c", tick=letter == "b")
        elif letter == "d":
            rect(c, x - 0.22, 2.0, x + 0.22, 3.6, GREY, "white", 1.2)
            rect(c, x - 0.2, 2.02, x + 0.2, 2.9, None, tint(BLUE, 0.4), 0)
        else:
            sack(c, x - 0.45, 1.95, [], BLUE, 0.85, 1.1)
            sack(c, x + 0.45, 1.95, [], BLUE, 0.85, 1.1)
            say(c, x - 0.45, 3.4, "1")
            say(c, x + 0.45, 3.4, r"$\frac{1}{2}$", size="small")
