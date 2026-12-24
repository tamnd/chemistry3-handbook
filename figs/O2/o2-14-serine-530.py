"""O2, Chapter 14, fig:ser-530. Serine 530 with its acetyl group at the places of the file 5F19, and the idea of a cork."""

from _o2_14 import BALL, CENTRE, ENZYME, IN, NOTE, OUT, balls, np, page, smooth, table, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.95
VIEW = (84, 24)
BACK = {"N", "CA", "C", "O"}                 # the chain is left out at the four neighbours
NEAR = (("TYR", "385"), ("TYR", "348"), ("VAL", "349"), ("LEU", "534"))
RADIUS = {"C": 0.77, "N": 0.75, "O": 0.73}


def places():
    rows = [r for r in table("serines-at-work", "channel") if r["chain"] == "A" and (r["residue"], r["number"]) in (("OAS", "530"), *NEAR)
            and (r["number"] == "530" or r["atom"] not in BACK)]
    return {(r["number"], r["atom"]): (r["element"], np.array([float(r[k]) for k in "xyz"])) for r in rows}


@figure("o2-14-serine-530", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Left: balls and sticks from a crystal. In the middle serine 530 with an acetyl group, whose carbon atom of the C=O is teal, and round it in pale grey the side chains of tyrosine "
            "385 and 348, valine 349 and leucine 534. Right: a violet body with a narrow channel, and in the channel a teal cork on a short stalk. A fatty acid waits in front of it.")
def channel(c):
    page(c, FULL, H)
    p = places()
    atoms = list(p)
    bonds = [(a, b) for i, a in enumerate(atoms) for b in atoms[i + 1:]
             if a[0] == b[0] and np.linalg.norm(p[a][1] - p[b][1]) < 1.15 * (RADIUS[p[a][0]] + RADIUS[p[b][0]])]
    ink = {k: "#9CA3AF" for k in atoms if k[0] != "530"} | {("530", "C1A"): CENTRE, ("530", "C2A"): CENTRE, ("530", "OG"): IN}
    own = [("530", k) for k in ("N", "O", "OG", "OAC")]
    at, _ = balls(c, p, bonds, 4.0, 4.05, 0.54, *VIEW, near=[("530", k) for k in ("CB", "OG", "C1A", "C2A")], colours=ink, size=0.17, stick=1.1, letters=own)
    for k in own:
        words(c, *at[k], p[k][0], ink.get(k, BALL[p[k][0]]))
    words(c, *(at["530", "CA"] + (0.4, 0.25)), "serine 530", IN, "right")
    words(c, *(at["530", "C2A"] + (0, -0.42)), "acetyl", CENTRE)
    for n, dx, dy, side in (("385", 0.75, 0, "right"), ("348", 0.75, 0, "right"), ("349", 0.35, -0.6, "center"), ("534", 0.3, 0.5, "center")):
        name = {"385": "Tyr", "348": "Tyr", "349": "Val", "534": "Leu"}[n]
        words(c, *(np.mean([at[k] for k in atoms if k[0] == n], axis=0) + (dx, dy)), f"{name} {n}", "muted", side)
    # the idea
    x0, x1 = 9.3, 13.2
    wall = smooth([(10.35, 0.2), (10.6, 1.2), (10.75, 2.4), (10.6, 3.6), (10.75, 4.6), (10.2, 5.6), (9.9, 6.3)])
    other = smooth([(12.15, 0.2), (11.9, 1.2), (11.75, 2.4), (11.95, 3.6), (11.75, 4.6), (12.3, 5.6), (12.6, 6.3)])
    for w, x in ((wall, x0), (other, x1)):
        c.polygon([*w, (x, 6.3), (x, 0.2)], fill=tint(ENZYME, 0.87), color=None, layer=FILL)
        c.path(w, color=ENZYME, width=1.2)
    c.rounded_rect(10.85, 2.75, 11.72, 3.55, 0.15, fill=tint(CENTRE, 0.4), color=CENTRE, width=1.1)
    c.path([(11.72, 3.15), (12.0, 3.15)], color=IN, width=2.2)
    words(c, 12.6, 3.15, "530", IN)
    t = np.linspace(0, 1, 60)
    c.path(np.stack([11.25 + 0.16 * np.sin(5 * np.pi * t), 4.3 + 2.0 * t], axis=1), color=NOTE, width=1.6)
    words(c, 11.25, 6.85, "fatty acid", NOTE)
    words(c, 10.0, 3.15, "cork", CENTRE)
    words(c, 11.3, 1.35, "work", OUT)
    words(c, 0.2, 0.4, "true places of the atoms", pos="right")
