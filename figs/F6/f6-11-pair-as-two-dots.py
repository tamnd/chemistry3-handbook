"""F6, Chapter 11, fig:irb-two-dots. From the joined cubes to two dots, and the place of the pair between two atoms."""

from _f6_11 import FULL, GREEN, GREY, INK, RED, SOURCE, arrow, bold, cube, figure, page, say


def pairs(c, x, y, sides, col):
    """The letter Cl or another atom with pairs of dots on the named sides."""
    for s in sides:
        dx, dy = {"u": (0, 0.42), "d": (0, -0.42), "l": (-0.42, 0), "r": (0.42, 0)}[s]
        for e in (-0.11, 0.11):
            c.circle((x + dx + (e if s in "ud" else 0), y + dy + (e if s in "lr" else 0)), 0.065, n=24, color=col, fill=col)


def shared(c, x, y):
    for e in (-0.13, 0.13):
        c.circle((x, y + e), 0.085, n=24, color=RED, fill=RED)


@figure("f6-11-pair-as-two-dots", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Upper row, three ways to write the same thing: two cubes that share an edge, the letters Cl and Cl with two red dots between them and six more dots around each, and the letters with one dash. "
            "Lower row: the pair lies in the middle between Cl and Cl, nearer to Cl between H and Cl, and wholly at Cl between Na with a plus and Cl with a minus.")
def dots(c):
    page(c, FULL, 2.7)
    names = {a + b + d for a in "lr" for b in "du" for d in "fb"}
    cube(c, 0.7 + 1.42 * 0.95, 4.35 + 0.34 * 0.95, 0.95, names, GREEN)
    at = cube(c, 0.7, 4.35, 0.95, names, SOURCE)
    for n in ("rdb", "rub"):
        c.circle(at[n], 0.12, n=30, color=RED, fill=RED)
    say(c, 2.1, 6.5, bold("two cubes"))
    arrow(c, (4.0, 5.1), (4.9, 5.1), GREY, 1.4)
    say(c, 6.75, 6.5, bold("two dots"))
    say(c, 6.3, 5.1, "Cl", size="large", color=SOURCE)
    say(c, 7.3, 5.1, "Cl", size="large", color=GREEN)
    pairs(c, 6.3, 5.1, "udl", SOURCE)
    pairs(c, 7.3, 5.1, "udr", GREEN)
    shared(c, 6.8, 5.1)
    arrow(c, (8.7, 5.1), (9.6, 5.1), GREY, 1.4)
    say(c, 11.4, 6.5, bold("the dash of today"))
    say(c, 10.85, 5.1, "Cl", size="large", color=SOURCE)
    say(c, 11.95, 5.1, "Cl", size="large", color=GREEN)
    c.segment((11.15, 5.1), (11.65, 5.1), color=RED, width=2.0)
    c.segment((0.2, 3.7), (13.26, 3.7), color="#D1D5DB", width=0.7)
    for x, a, b, at, words in ((2.1, "Cl", "Cl", 0.0, "in the middle"), (6.75, "H", "Cl", 0.22, "to one side"), (11.4, "Na", "Cl", 0.75, "gone over")):
        gap = 0.75 if at < 0.5 else 1.0
        if at > 0.5:
            say(c, x - gap, 2.15, r"Na\textsuperscript{+}", size="large", color=SOURCE)
            say(c, x + gap + 0.15, 2.15, r"Cl\textsuperscript{$-$}", size="large", color=GREEN)
            shared(c, x + gap - 0.35, 2.15)
        else:
            say(c, x - gap, 2.15, a, size="large", color=SOURCE)
            say(c, x + gap, 2.15, b, size="large", color=GREEN)
            shared(c, x + at, 2.15)
        say(c, x, 2.95, bold("the pair: ") + words)
    c.path([(1.0, 1.05), (12.5, 1.05)], color=GREY, width=1.3, arrow="<->")
    say(c, 1.0, 0.55, "the gas chlorine", pos="right", color=GREY)
    say(c, 12.5, 0.55, "the salt of Arrhenius", pos="left", color=GREY)
