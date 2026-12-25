"""M1, Chapter 12, fig:rop-lactam-opens. The amine at the end of a chain opens caprolactam."""

from _m1_12 import FULL, GREY, TWO, W, figure, molecules, page, patch, tag, words

STEP = molecules.mechanism("mechanisms/amine-opens-caprolactam.yaml")


@figure("m1-12-lactam-opens", size=(FULL, 3.2), kind="mechanism",
        alt="Four states. First, the nitrogen atom of an amine attacks the carbon atom of the C=O group of the ring of seven. Second, this carbon atom has four single bonds, and a hydrogen atom goes over to the nitrogen atom of the ring. Third, the C=O group forms again and the bond to the nitrogen atom of the ring breaks. Fourth, the ring is open, and there is an NH2 group at the new end.")
def f(c):
    page(c, FULL, 3.2)
    b = 0.72
    places = ((0.75, 5.75), (6.4, 6.4), (0.75, 2.35), (5.35, 2.35))
    for k, (x, y) in enumerate(places):
        s = STEP.states[k]
        first = s.mol.xy[0]
        ring = s.mol.xy[s.index[5]]
        patch(c, (x + b * (ring[0] - first[0]), y + b * (ring[1] - first[1])), TWO, 0.27)
        d = molecules.state(c, STEP, k + 1, (x, y), bond=b, pairs=((2,), (5,), (4,), ())[k])
        tag(c, d.at[s.index[1]], "R")
    c.arrow((5.0, 6.4), (5.8, 6.4), color="ink", width=1.3)
    c.arrow((10.3, 6.4), (11.1, 6.4), color="ink", width=1.3)
    c.arrow((4.35, 2.5), (5.0, 2.5), color="ink", width=1.3)
    for x, y, t in ((3.5, 4.55, "the amine attacks"), (8.5, 4.55, "an H$^+$ goes over"), (2.7, 0.35, "the ring breaks"), (9.0, 0.35, "a new amine at the end")):
        words(c, x, y, t, GREY)
