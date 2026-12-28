"""T3, Chapter 12, fig:gwr-summary-book-on-one-page. A thing with its line and its heap, and the twelve chapters round it, each with one question."""

from _t3 import MARK, MASS, ROUND, WATER, arrow, box, page, process
from _t3_12 import SULFUR

from chb.figlib import FULL, figure

Q = (["What went", "wrong?"], ["How much", "reaches whom?"], ["Where do the", "atoms go?"], ["Which solvent,", "and why?"], ["Can it do the", "job again?"], ["Where does the", "energy go?"],
     ["How old is", "the carbon?"], ["What is left", "after a time?"], ["Do we see it", "in time?"], ["Where is", "the line?"], ["Compared", "with what?"], ["What does the", "word say?"])


@figure("t3-12-summary-book-on-one-page", size=(FULL, 3.6), kind="drawing",
        alt="In the middle a box named a thing, with a dotted line round it, mass that goes in, a product that comes out and a heap "
            "below. Round it stand twelve fields with numbers and questions, from What went wrong? in Chapter 1 to What does the "
            "word say? in Chapter 12.")
def views(c):
    page(c, FULL, 3.6)
    W = 3.1
    spots = [(1.75 + 3.32 * k, 8.15) for k in range(4)] + [(11.71, 5.65), (11.71, 3.5)] + [(11.71 - 3.32 * k, 1.0) for k in range(4)] + [(1.75, 3.5), (1.75, 5.65)]
    for k, ((x, y), lines) in enumerate(zip(spots, Q)):
        ink = (MASS, SULFUR, ROUND, WATER)[k % 4]
        box(c, x, y, W, 1.55, lines, ink)
        c.circle((x - W / 2 + 0.08, y + 0.72), 0.25, fill="white", color=ink, width=1.1, layer=MARK)
        c.text((x - W / 2 + 0.08, y + 0.72), str(k + 1), pos="center", size="small", gap=0)
    process(c, 6.5, 5.6, "a thing", w=1.9, h=1.0, product_mass=1.0, one=0.5, waste=6.0, a=0.32, reach=1.0, drop=0.7)
    arrow(c, [(3.75, 5.6), (5.5, 5.6)])
