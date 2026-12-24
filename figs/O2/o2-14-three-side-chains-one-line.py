"""O2, Chapter 14, fig:ser-triad. The three side chains at work in chymotrypsin, with their hydrogen bonds."""

from _o2_14 import ENZYME, IN, RICH, TRAFFIC, bent, floor, general, page, words

from chb.figlib import FULL, figure

H = 2.4
SMILES = "[CH3:7][O:6][H:8].[N:9]1=[CH:13][N:12]([H:15])[C:11]([CH3:16])=[CH:10]1.[O-:17][C:18](=[O:19])[CH3:20]"
XY = {13: (0, 0.851), 9: (-0.809, 0.263), 10: (-0.5, -0.688), 11: (0.5, -0.688), 12: (0.809, 0.263), 16: (1.088, -1.497),
      6: (-3.187, 1.036), 8: (-2.284, 0.742), 7: (-3.93, 0.367), 15: (1.713, 0.557), 17: (3.187, 1.036), 18: (3.93, 0.367), 19: (4.881, 0.676), 20: (3.722, -0.611)}


@figure("o2-14-three-side-chains-one-line", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three side chains stand in a row on a violet floor. Left serine 195, an OH group on a carbon atom. In the middle histidine 57, a flat ring of five with two nitrogen atoms. "
            "Right aspartate 102 with O minus. A dashed line leads from the proton of the OH group to the free pair of the ring, and a second one from the N-H of the ring to the O minus. A "
            "grey arrow shows that the proton of the OH group can go to the ring.")
def triad(c):
    page(c, FULL, H)
    b = 1.12
    x, y = 6.25, 4.2
    floor(c, 0.4, 13.05, 1.35, 1.0, name="")
    _, at = general(c, SMILES, XY, x, y, names={7: "", 16: "", 20: ""}, colours={6: IN, 8: TRAFFIC, 15: TRAFFIC, 17: RICH}, pairs=(9,), bond=b, anchor=13, h={6: "left"})
    for p, q, u, v in ((8, 9, 0.2, 0.42), (15, 17, 0.2, 0.28)):
        w = at(q) - at(p)
        c.path([at(p) + u * w, at(q) - v * w], color="accent", width=1.3, dash="dashed")
    for k in (7, 16, 20):
        c.path([at(k), (at(k)[0], 1.35)], color="ink", width=1.1)
    bent(c, at(8) + (0.12, 0.3), at(9) + (-0.12, 0.42), rise=0.38, colour=TRAFFIC)
    words(c, (at(8)[0] + at(9)[0]) / 2 + 0.1, 5.7, "the proton can go here", TRAFFIC)
    for k, name in ((7, "serine 195"), (16, "histidine 57"), (20, "aspartate 102")):
        words(c, at(k)[0], 0.75, name, ENZYME)
    words(c, at(6)[0] - 0.2, 5.7, "the special OH", IN, "left")
    words(c, at(17)[0] + 0.1, 5.7, "holds the ring", ENZYME, "right")
