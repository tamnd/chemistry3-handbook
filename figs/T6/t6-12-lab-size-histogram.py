"""T6, Chapter 12, Section 12.7. The left half counted in two ways."""

from _t6 import TANK, block, page, plot, says, words
from _t6_12 import REACT

from chb.figlib import FULL, figure

H = 2.75


@figure("t6-12-lab-size-histogram", size=(FULL, H), kind="graph",
        alt="Two bar charts over the diameter, for the left half. Counted by bubbles, the small sizes have the highest bars, seven at 1 and at 1.5 millimetres and one at 5 and at 6. Counted by air, the bars at 4, 5 and 6 millimetres are the highest, and the four largest bubbles hold 71 percent.")
def way(c):
    page(c, FULL, H)
    sizes = ((1, 7), (1.5, 7), (2, 6), (2.5, 4), (3, 2), (4, 2), (5, 1), (6, 1))
    air = sum(n * d ** 3 for d, n in sizes)
    for x0, top, ticks, name, f in ((1.0, 8, (0, 2, 4, 6, 8), "number of bubbles", lambda d, n: n), (8.0, 40, (0, 10, 20, 30, 40), r"share of the air, \%", lambda d, n: 100 * n * d ** 3 / air)):
        at = plot(c, (x0, 1.35, x0 + 5.0, 5.7), (0.5, 6.5), (0, top), (1, 2, 3, 4, 5, 6), ticks, xlabel="diameter, mm", ylabel=name, grid=True)
        for d, n in sizes:
            block(c, at, d - 0.19, d + 0.19, f(d, n), REACT if d >= 4 else TANK, share=0.5)
        if top == 8:
            words(c, *at(4.9, 5.0), ["the small ones", "win by number"], colour=TANK)
        else:
            words(c, *at(2.2, 27), ["The four largest", r"hold 71\%."], colour=REACT)
    says(c, 13.35, 0.2, "counted in the invented picture")
