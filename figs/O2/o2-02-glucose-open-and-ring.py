"""O2, Chapter 2, fig:add-glucose-turn. Glucose open and closed as models. The shapes are calculated ones, from the records. The moving figure is
interactive/glucose-closes-turn."""

from _o2_02 import CENTRE, FULL, both, figure, math, mol, np, number, page, place, ring, say

from chb.figlib import models

COLOURS = "real"
H = 2.75
OPEN, RING = mol("glucose-open"), mol("beta-d-glucose")


@figure("o2-02-glucose-open-and-ring", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two models with balls and sticks. Left the open chain of glucose, right the ring of six atoms. In both, carbon atom 1 has the number 1, and in the ring the bond "
            "from carbon atom 1 to the oxygen atom of the ring has a wide teal band.")
def turn(c):
    page(c, FULL, H)
    views = ((OPEN, 2, 3.35, (50, -50), 165), (RING, 6, 10.3, (20, -40), 195))
    for m, one, x, (a, b), side in views:
        at, s = (x, 3.9), 0.62
        p = lambda n: place(m, n, a, b, s, at)
        if m is RING:
            c.segment(p(6), p(7), color=CENTRE, width=7)
        models.molecule(c, m, turn=a, tilt=b, scale=s, at=at)
        q = np.asarray(p(one)) + 0.62 * np.array([math.cos(math.radians(side)), math.sin(math.radians(side))])
        c.circle(tuple(q), 0.2, color=CENTRE, width=1.0, fill="white")
        c.text(tuple(q), r"\textbf{1}", color=CENTRE)
    both(c, (6.35, 3.9), 1.0)
    say(c, 3.35, 0.35, "open: one C=O group at carbon atom 1")
    say(c, 10.3, 0.35, "closed: OH and OR at carbon atom 1")
