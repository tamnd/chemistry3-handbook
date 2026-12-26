"""M1, Chapter 2, fig:gnt-splits. A clump and a chain, each in two solvents."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, SOFT, bold, clump, figure, frame, hexa, page, places, rect, say, snake

BLUE, OCHRE = "#E3EFF8", "#F6EFD9"


@figure("m1-02-what-splits-a-clump", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Four boxes in two rows. Upper row, small molecules: in the first solvent nineteen rings hold together, in the second they are scattered one by one. Lower row, a chain of nineteen units: it is one chain in both solvents.")
def splits(c):
    page(c, FULL, 2.75)
    for x, words in ((5.15, "in solvent 1"), (10.55, "in solvent 2")):
        say(c, x, 6.75, bold(words))
    for x, ink in ((2.6, BLUE), (8.0, OCHRE)):
        for y in (3.45, 0.2):
            rect(c, x, y, x + 5.1, y + 3.0, None, ink, 0)
            c.path([(x, y + 3.0), (x, y), (x + 5.1, y), (x + 5.1, y + 3.0)], color=GREY, width=1.1)
    say(c, 0.1, 5.3, [bold("small"), bold("molecules")], pos="right", color=SMALL)
    say(c, 0.1, 2.05, [bold("a chain")], pos="right", color=CHAIN)
    clump(c, 5.15, 4.95, 19, 0.19, 0.42)
    for x, y in places(12, (8.4, 3.85, 12.7, 6.1), 19, 0.66):
        hexa(c, x, y, 0.19)
    snake(c, 4.25, 2.45, 19, 7, 0.3, 0.5, 0.11)
    snake(c, 9.3, 1.95, 19, 10, 0.3, 0.55, 0.11)
    assert SOFT and frame
