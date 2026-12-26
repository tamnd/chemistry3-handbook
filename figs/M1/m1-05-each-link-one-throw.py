"""M1, Chapter 5, fig:flr-each-link-one-throw. A chain of five units: four links and one end."""

from _m1_05 import ONE, TWO, WRONG, cross, page, words

from chb.figlib import FULL, figure


@figure("m1-05-each-link-one-throw", size=(FULL, 1.55), kind="drawing",
        alt="Five squares in a row with the numbers 1 to 5. Between neighbours is a line, and over each of the four lines stands yes, with p below it. To the right of the fifth square is a cross, with no above it and one minus p below it.")
def throw(c):
    page(c, FULL, 1.55)
    y, q, step = 1.95, 0.42, 2.25
    for k in range(5):
        x = 1.3 + step * k
        c.polygon([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], fill=ONE, color=ONE, width=1.0)
        c.label((x, y), str(k + 1), pos="center", color="white")
        a, b = x + q, x + step - q
        if k < 4:
            c.segment((a, y), (b, y), color=ONE, width=2.4)
            words(c, (a + b) / 2, y + 0.45, "yes")
            words(c, (a + b) / 2, y - 0.45, "$p$")
        else:
            c.segment((a, y), (a + 0.4, y), color="muted", width=1.6, dash="dashed")
            cross(c, a + 0.68, y, 0.17, WRONG)
            words(c, a + 0.68, y + 0.55, "no")
            words(c, a + 0.68, y - 0.55, "$1-p$")
    words(c, 6.6, 0.55, "$N_5 = p\\cdot p\\cdot p\\cdot p\\cdot(1-p)$", colour=TWO)
