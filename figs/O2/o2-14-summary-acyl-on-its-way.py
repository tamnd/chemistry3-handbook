"""O2, Chapter 14, fig:ser-summary. The stations of an acyl group."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, R3, floor, general, goes, mark, move, page, panel, serine, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o2-14-summary-acyl-on-its-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three fields on the left, an amide, an ester and a bent ring, each with a teal carbon atom. Arrows with the moves A and L go from them to the middle, where the acyl group hangs on "
            "the oxygen atom of a serine on a violet floor. From there two arrows with A and L go to the right, to an acid with water and to a new amide with an amine. A third field on the right, "
            "it stays, has no arrow.")
def stations(c):
    page(c, FULL, H)
    b, h = 0.55, 2.36
    flat = {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0)}
    left = (("an amide", "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", flat, {1: "R", 5: "R'"}), ("an ester", "[CH3:1][C:2](=[O:3])[O:4][CH3:5]", flat, {1: "R", 5: "R'"}),
            ("a bent ring", "[C:2]1(=[O:3])[NH:4][CH2:5][CH2:6]1", {2: (0, 0), 3: (-0.707, 0.707), 4: (1, 0), 5: (1, -1), 6: (0, -1)}, {}))
    for k, (name, smiles, xy, names) in enumerate(left):
        y0 = 0.1 + (h + 0.1) * (2 - k)
        panel(c, 0.08, y0, 3.7, y0 + h, "muted", 0.985)
        _, at = general(c, smiles, xy, 1.45, y0 + (1.35 if k < 2 else 1.65), names=names, colours={4: OUT}, bond=b, anchor=2)
        mark(c, at(2), CENTRE, k=0.6, r=0.2)
        words(c, 3.5, y0 + 0.32, name, pos="left")
        goes(c, (3.85, y0 + h / 2), (5.0, 4.0 + 0.45 * (1 - k)), OUT, 1.2)
    move(c, "A", 4.3, 6.35, 0.2)
    move(c, "L", 4.78, 6.35, 0.2)
    panel(c, 5.15, 1.9, 8.25, 6.0, ENZYME, 0.975)
    floor(c, 5.25, 8.15, 2.75, 0.72, name="serine")
    _, at = serine(c, 6.75, 3.65, 0.75, acyl="")
    c.path([at(7), (at(7)[0], 2.75)], color="ink", width=1.1)
    mark(c, at(2), CENTRE, k=0.6)
    right = (("an acid, with water", "[CH3:1][C:2](=[O:3])[OH:4]", {1: ""}, IN), ("a new amide", "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", {1: "", 5: ""}, IN))
    for k, (name, smiles, names, ink) in enumerate(right):
        y0 = 0.1 + (h + 0.1) * (2 - k)
        panel(c, 9.7, y0, 13.38, y0 + h, "muted", 0.985)
        _, at = general(c, smiles, flat, 11.2, y0 + 1.35, names=names, colours={4: ink}, bond=b, anchor=2)
        mark(c, at(2), CENTRE, k=0.6, r=0.2)
        words(c, 13.2, y0 + 0.32, name, pos="left")
        goes(c, (8.4, 4.25 - 0.4 * k), (9.55, y0 + h / 2), IN, 1.2)
    move(c, "A", 8.62, 6.35, 0.2)
    move(c, "L", 9.1, 6.35, 0.2)
    panel(c, 9.7, 0.1, 13.38, 0.1 + h, OUT, 0.96)
    words(c, 11.54, 1.55, "it stays: a lock", OUT)
    words(c, 11.54, 1.0, "no arrow leads on", OUT)
