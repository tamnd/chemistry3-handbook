"""O3, Chapter 10, fig:may-turn. The diphenylmethyl cation in space. Still picture of interactive/cation-with-two-rings-turn."""

from _o3_10 import charge, cluster, page, places, record, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o3-10-cation-with-two-rings-turn", size=(FULL, H), kind="molecule-3d",
        alt="A carbon atom with one hydrogen atom and two benzene rings, as balls and sticks. The two rings are turned out of one plane, in opposite ways. A plus stands at the "
            "carbon atom in the middle.")
def ion(c):
    page(c, FULL, H)
    mol = record("diphenylmethyl-cation")
    place = cluster(c, [(mol, places(mol))], (6.73, 3.55), 1.02, 20, -25)
    p = place(places(mol)[0])
    charge(c, p[0] + 0.05, p[1] + 0.63, plus=True, r=0.18)
    words(c, 6.73, 0.3, "places computed with a force field", "mutedtext")
