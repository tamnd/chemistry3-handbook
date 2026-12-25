"""P5, Chapter 6, fig:nmd-check-isotope. The dances of carbon dioxide with carbon-12, and an empty column for carbon-13."""

from _p5 import page, tint
from _p5_06 import bend_of_co2, row, straight

from chb.figlib import figure


@figure("p5-06-check-isotope-shift", size=(5.3, 2.2), kind="drawing",
        alt="A table with three rows. The dance in step with a drawing, both oxygen atoms go outward, 1337 with carbon-12 and a question mark for carbon-13. The bend, the carbon goes up and the ends go down, 667 and a question mark. Against each other, the carbon goes right and the ends left, 2349 and a question mark.")
def shift(c):
    page(c, 5.3, 2.2)
    for x, words in ((5.6, "motion"), (9.6, "with $^{12}$C"), (12.0, "with $^{13}$C")):
        c.text((x, 5.2), r"\strut " + words, size="small", color="mutedtext")
    c.segment((0.5, 4.87), (12.95, 4.87), width=0.8)
    one, two = (d[1][:, 0] for d in straight())
    for k, (name, place) in enumerate((("in step", 1337), ("bend", 667), ("against each other", 2349))):
        y = 4.0 - 1.45 * k
        if k % 2 == 0:
            c.polygon([(0.5, y - 0.72), (12.95, y - 0.72), (12.95, y + 0.73), (0.5, y + 0.73)], fill=tint("accent", 0.93), color=None)
        c.text((0.7, y), r"\strut " + name, pos="right", gap=0)
        if k == 1:
            row(c, 5.6, y - 0.12, across=bend_of_co2(), size=1.05, times=14.0)
        else:
            ways = one if k == 0 else two
            row(c, 5.6, y - 0.12, ways=-ways if ways[0] > 0 else ways, size=1.05, times=30.0)
        c.text((9.6, y), rf"\strut {place}")
        c.text((12.0, y), "?")
