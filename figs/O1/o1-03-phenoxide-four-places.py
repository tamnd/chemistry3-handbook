"""O1, Chapter 3, fig:whe-phenoxide. The four drawings of the phenoxide ion, from the record of the mechanism."""

from _o1_03 import heads, molecules, page, paint, words

from chb.figlib import FULL, figure

COLOURS = "real"
ION = molecules.mechanism("mechanisms/phenoxide-four-drawings.yaml")
PLACE = (7, 2, 4, 6)


@figure("o1-03-phenoxide-four-places", size=(FULL, 2.0), kind="mechanism",
        alt="Four drawings of the phenoxide ion with a sign with two heads between them and curved arrows. The minus stands on oxygen, then on the ring atom to "
            "the right of the first, then at the far corner, then on the ring atom to the left. A red spot marks it each time.")
def phenoxide(c):
    page(c, FULL, 1.95)
    x, y = 0.45, 2.55
    for k, n in enumerate(PLACE, 1):
        trial = molecules.state(c.__class__(), ION, k, (0, 0), bond=0.85)
        d = molecules.state(c, ION, k, (x - trial.box[0], y + 1.7), bond=0.85)
        index = ION.states[k - 1].index[n] + 1
        paint(c, d, {index: -1 if n == 7 else -0.35}, r=0.32, signs=False)
        words(c, d.at[0][0], 0.35, ("oxygen", "a neighbour", "the far corner", "the other neighbour")[k - 1], "mutedtext")
        if k < 4:
            x = heads(c, d.box[2] + 0.4, y, 0.65) + 0.4
