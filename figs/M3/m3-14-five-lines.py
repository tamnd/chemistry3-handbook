"""M3, Chapter 14, fig:las-five-lines. The job of the tent pole in five lines and the sixth sentence below it. Our words; numbers of ex:idx-tent-pole."""

from _m3_14 import FULL, GREY, PULL, RIGHT, WRONG, card, figure, page, says, tint, words

ROWS = (("function", ["hold up the tent: carry 100 N in the middle of 50 cm"], GREY), ("limit", ["bend by 10 mm and no more, and come back straight"], GREY), ("aim", ["the smallest mass"], GREY),
        ("free", ["the thickness, the shape and the material"], GREY),
        ("life and end", ["twenty summers, until somebody steps on it;", "one material, no glue; then into the bin for metal"], RIGHT),
        ("not known", ["We guessed the twenty summers. We did not count", "the way to the shop."], WRONG))


@figure("m3-14-five-lines", size=(FULL, 3.15), kind="drawing", aspect="auto",
        alt="A sheet with six rows. Function: hold up the tent, carry 100 newtons in the middle of 50 centimetres. Limit: bend by 10 millimetres and no more, come back straight. Aim: the smallest mass. Free: thickness, shape, material. Life and end, new: twenty summers, one material, no glue, then the bin for metal. "
            "Not known: we guessed the twenty summers and did not count the way to the shop.")
def five(c):
    page(c, FULL, 3.15)
    y = 7.85
    for k, (head, lines, ink) in enumerate(ROWS):
        h = 0.95 if len(lines) == 1 else 1.3
        if k == 5:
            y -= 0.25
        card(c, 0.3, y - h, 13.1, y - 0.1, color=ink, fill=tint(ink, 0.93), r=0.08)
        m = y - 0.05 - h / 2
        words(c, 0.55, m, (f"{k + 1}" if k < 5 else ""), pos="right", gap=0, colour=ink)
        words(c, 1.0, m, rf"\textbf{{{head}}}", pos="right", gap=0, colour=PULL if ink == GREY else ink)
        words(c, 3.7, m, lines, pos="right", gap=0, line=0.44)
        y -= h
    says(c, 13.1, 0.4, "our words")
