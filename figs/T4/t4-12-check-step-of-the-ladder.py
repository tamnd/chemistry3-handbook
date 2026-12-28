"""T4, Chapter 12, Section 1, for the questions. Three arrows on the ladder."""

from _t4_12 import FULL, MASS, arrow, figure, ladder, page, words

H = 2.9


@figure("t4-12-check-step-of-the-ladder", size=(FULL, H), kind="drawing",
        alt="The ladder of five molecules with one carbon atom, from methane at the bottom over methanol, formaldehyde and carbon monoxide to carbon dioxide at the top. Three arrows beside it: A goes from carbon dioxide down to methanol, B from carbon monoxide down to methanol, C from methane up to carbon monoxide.")
def way(c):
    page(c, FULL, H)
    ys = ladder(c, 3.0, 7.8, 0.75, 1.25)
    for name, x, a, b in (("A", 8.9, 4, 1), ("B", 10.3, 3, 1), ("C", 11.7, 0, 3)):
        c.segment((7.8, ys[a] - 0.3), (x, ys[a] - 0.3), color="light", width=0.8)
        c.segment((7.8, ys[b] - 0.3), (x, ys[b] - 0.3), color="light", width=0.8)
        arrow(c, [(x, ys[a] - 0.3), (x, ys[b] - 0.3)], colour=MASS, width=2.0)
        words(c, x + 0.35, (ys[a] + ys[b]) / 2 - 0.3, name, halo=True)
