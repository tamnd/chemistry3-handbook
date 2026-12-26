"""F6, Chapter 13, fig:nmt-error. Two questions that have nothing to do with each other: giant or small, from a works or not."""

from _f6_13 import FULL, GREY, INK, MARK, PIECE, bold, box, chain, figure, math, page, rect, ring, say, tint

FIELDS = (((0, 0), (("wood", 0.9, 0.95), ("cotton", 2.45, 0.95), ("wool", 4.0, 0.95), ("starch", 1.65, 0.3), ("rubber", 3.3, 0.3))), ((1, 0), (("nylon", 2.45, 0.62),)), ((0, 1), (("water", 1.5, 0.62), ("sugar", 3.4, 0.62))),
          ((1, 1), (("the violet dye of Chapter 10", 2.45, 0.62),)))


@figure("f6-13-error-plastic-is-artificial", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="A table with two rows and two columns. Giant molecules, not from a works: wood, cotton, wool, starch, rubber. Giant molecules from a works: nylon. Small molecules, not from a works: water, sugar. Small molecules from a works: the "
            "violet dye of Chapter 10. No field is empty.")
def sort(c):
    page(c, FULL, 2.55)
    for k, words in enumerate(("not from a works", "it came from a works")):
        say(c, 5.75 + 5.15 * k, 6.05, bold(words))
    for r, words in enumerate(("giant molecules", "small molecules")):
        y = 3.3 - 2.6 * r
        say(c, 0.1, y + 1.85, bold(words), pos="right")
        if r == 0:
            chain(c, [(0.25 + 0.115 * i, y + 0.9 + 0.33 * math.sin(0.62 * i)) for i in range(24)], bead=0.06)
        else:
            for x, h in ((0.5, 0.75), (1.35, 1.1), (2.2, 0.7)):
                ring(c, x, y + h, 0.2, turn=x, bead=0.07)
        for k in range(2):
            x = 3.25 + 5.15 * k
            rect(c, x, y, x + 5.0, y + 2.4, GREY, tint(PIECE if r == 0 else MARK, 0.94), 0.9)
    for (k, r), names in FIELDS:
        x, y = 3.25 + 5.15 * k, 3.3 - 2.6 * r
        for name, u, v in names:
            w = 0.4 + (0.165 if len(name) < 9 else 0.142) * len(name)
            box(c, x + u - w / 2, y + 0.24 + v, x + u + w / 2, y + 0.24 + v + 0.56, INK, "white", 0.9)
            say(c, x + u, y + 0.52 + v, name)
    say(c, 13.4, 0.28, "no field is empty, so one answer does not give you the other", pos="left", color=GREY)
