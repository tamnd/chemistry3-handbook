"""O2, Chapter 13, fig:sug-rim. β-Glucose in space, seen at the edge and from above. interactive/all-at-the-rim turns it."""

from _o2_13 import CENTRE, page, part, rings_round, say, solid

from chb.figlib import FULL, figure, models

H = 2.75


@figure("o2-13-all-at-the-rim", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="β-Glucose as balls and sticks in two views. At the edge the molecule is flat, and only small H atoms stand up and down from the ring. From above the ring is open, and four OH groups and the CH2OH group lie around it. Green rings mark the first atom of each of these five groups.")
def rim(c):
    page(c, FULL, H)
    full, places, _ = solid("beta-d-glucose")
    mol = part(full, places, range(len(full.atoms)))
    sym = [a.symbol for a in full.atoms]
    ring = solid("beta-d-glucose")[2]
    large = [j for k in ring[1:] for j in full._near(k) if j not in ring and sym[j] != "H"]
    for x, turn, tilt, words in ((3.3, 10, 0, "at the edge"), (9.9, 10, 75, "from above")):
        models.molecule(c, mol, turn, tilt, 0.8, (x, 3.95))
        if tilt:
            rings_round(c, mol, large, turn, tilt, 0.8, (x, 3.95), CENTRE)
        say(c, x, 0.75, words)
    say(c, 6.73, 0.28, "green: where the five large groups begin", CENTRE)
