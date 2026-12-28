"""M2, Chapter 8, fig:mse-phosphorus. A foreign atom in the bonds of silicon, flat: one electron more, or one empty seat."""

from _m2_08 import ATOM, BACK, ELECTRON, FILL, FULL, HOLE, MARK, dot, figure, page, say

STEP = 1.55


@figure("m2-08-phosphorus-and-boron", size=(FULL, 2.7), kind="structure",
        alt="Two flat pieces of silicon with nine atoms each and two electrons on every bond. In the left piece the atom in the middle is phosphorus, and one blue electron more sits "
            "beside it. In the right piece it is boron, and one of its four bonds has one electron and one empty ring.")
def both(c):
    page(c, FULL, 2.7)
    for x0, mid, words in ((1.8, "P", "one electron more"), (8.55, "B", "one empty seat")):
        for i in range(3):
            for j in range(3):
                x, y = x0 + STEP * i, 1.55 + STEP * j
                for dx, dy in ((1, 0), (0, 1)):
                    if (i if dx else j) < 2:
                        a, b = x + dx * STEP / 2, y + dy * STEP / 2
                        c.segment((x, y), (x + dx * STEP, y + dy * STEP), color="muted", width=0.6, layer=BACK)
                        for s in (-1, 1):
                            gone = mid == "B" and (i, j, dx) == (1, 1, 1) and s == -1
                            p = (a + s * 0.14 * dx, b + s * 0.14 * dy)
                            if gone:
                                c.circle(p, 0.14, color=HOLE, width=1.4, fill="white", layer=MARK)
                            else:
                                c.circle(p, 0.08, color=ATOM, width=0.5, fill=ATOM, layer=MARK)
                here = (i, j) == (1, 1)
                c.circle((x, y), 0.36, color=ATOM, width=1.4 if here else 0.7, fill="#FDE68A" if here else "#E5E7EB", layer=FILL)
                c.text((x, y), mid if here else "Si", layer=MARK)
        say(c, x0 + STEP, 0.5, words)
    dot(c, 1.8 + 1.5 * STEP, 1.55 + 1.5 * STEP, ELECTRON, r=0.15)
    say(c, 6.75, 5.9, "drawn flat, with two electrons on each bond", color="mutedtext")
