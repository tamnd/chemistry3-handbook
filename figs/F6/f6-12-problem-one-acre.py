"""F6, Chapter 12, fig:brd-one-acre. An acre twice, cut into the land for one bread-eater each."""

from _f6_12 import EACH, FIELD, FULL, GREY, WHEAT, figure, page, person, rect, say, tint

LOW, HIGH = 11.9 / EACH, 36.4 / EACH
assert (round(LOW, 2), round(HIGH, 2)) == (2.64, 8.09)


@figure("f6-12-problem-one-acre", size=(0.9 * FULL, 2.2), aspect="auto", kind="graph",
        alt="Two squares of the same size, each one acre. The left one, 11.9 bushels, is cut into two whole strips and a part of a third, with one person in each whole strip. The right one, 36.4 bushels, is cut into eight whole strips and a very thin rest, with one person in each whole strip.")
def acre(c):
    page(c, 0.9 * FULL, 2.2)
    for x0, n, bushels, colour in ((0.15, LOW, "11.9", WHEAT), (6.55, HIGH, "36.4", FIELD)):
        w, y0, y1 = 5.4, 0.75, 4.75
        step = w / n
        for k in range(int(n) + 1):
            a, b = x0 + k * step, min(x0 + (k + 1) * step, x0 + w)
            whole = k < int(n)
            rect(c, a, y0, b, y1, colour, tint(colour, 0.75 if whole else 0.95), 0.9)
            if whole:
                person(c, (a + b) / 2, 2.35, colour, min(0.9, 0.85 * step))
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y1), (x0, y1)], color=GREY, fill=None, width=1.4)
        say(c, x0 + w / 2, 5.15, f"one acre, {bushels} bushels", color=colour, size="small")
    say(c, 2.85, 0.35, "without saltpetre", color=GREY)
    say(c, 9.25, 0.35, "with saltpetre", color=GREY)
