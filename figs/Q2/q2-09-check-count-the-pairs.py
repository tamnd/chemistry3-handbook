"""Q2, Chapter 9, fig:spr-check-pairs. The fourteen atoms of butane for a count of its pairs."""

from _q2_09 import FIELD, FULL, MARK, dist, page, tint, words

from chb.figlib import figure


@figure("q2-09-check-count-the-pairs", size=(FULL, 2.0), kind="structure",
        alt="Butane drawn flat with all its atoms: four carbon atoms in a row with the numbers 1 to 4, each end with three hydrogen atoms and each "
            "middle one with two, fourteen atoms and thirteen bonds.")
def fig(c):
    page(c, FULL, 2.0)
    xs, y = [3.0 + 2.4 * i for i in range(4)], 2.55
    lines = [((a, y), (b, y)) for a, b in zip(xs, xs[1:])]
    hydrogens = [(x, y + s) for x in xs for s in (1.45, -1.45)] + [(xs[0] - 1.75, y), (xs[3] + 1.75, y)]
    lines += [((x, y), h) for x in xs for h in hydrogens if dist((x, y), h) < 1.9]
    assert len(lines) == 13 and len(hydrogens) == 10
    for p, q in lines:
        c.segment(p, q, width=1.4)
    for x, yy in hydrogens:
        c.circle((x, yy), 0.27, color="ink", width=0.8, fill="white", layer=MARK)
        words(c, x, yy, "H")
    for i, x in enumerate(xs):
        c.circle((x, y), 0.36, color="ink", width=0.8, fill=tint(FIELD, 0.75), layer=MARK)
        words(c, x, y, f"C{i + 1}")
