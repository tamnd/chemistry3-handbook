"""F6, Chapter 10, fig:dye-check-holds. Check question: four pieces of cloth, one washing and one day in the sun."""

from _f6_10 import FULL, GREY, MADDER, SLIP, VIOLET, bold, cloth, figure, page, say

FOUR = (("a", VIOLET, 0.35, ["Perkin's violet", "on silk"]), ("b", VIOLET, 0.8, ["Perkin's violet on", "cotton, no mordant"]), ("c", MADDER, 0.3, ["madder on cotton", "with aluminium"]), ("d", "#8E3B8A", 0.35, ["lichen violet", "on silk"]))


@figure("f6-10-check-which-hold", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="Four pieces of cloth. a: Perkin's violet on silk. b: Perkin's violet on cotton without a mordant, pale. c: madder red on cotton with aluminium. d: the lichen violet on silk. Under each stand two empty boxes: washing and sun.")
def which(c):
    page(c, FULL, 1.95)
    for k, (letter, colour, pale, words) in enumerate(FOUR):
        x = 0.1 + 3.37 * k
        cloth(c, x, 2.55, x + 3.1, 4.3, colour, pale)
        say(c, x + 1.55, 4.65, bold(f"({letter})"), size="small")
        say(c, x + 1.55, 2.2, words)
        for u, name in ((0.1, "washing"), (1.95, "sun")):
            c.polygon([(x + u, 0.75), (x + u + 0.3, 0.75), (x + u + 0.3, 1.05), (x + u, 1.05)], color=GREY, fill="white", width=1.1)
            say(c, x + u + 0.4, 0.9, name, pos="right", color=GREY)
    say(c, 6.7, 0.25, "Put a cross where the colour does not hold.", color=SLIP)
