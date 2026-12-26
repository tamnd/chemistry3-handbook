"""O2, Chapter 8, fig:mic-check-ring. Four drawings from the way to a ring of six on a ring of five, in the wrong order."""

from _o2_08 import FULL, S, chain, fields, figure, general, page, say, scene

H = 1.9
FIVE = {7: (-0.951, 0.809), 8: (-1.539, 0), 9: (-0.951, -0.809), 1: (0, -0.5), 2: (0, 0.5)}
SIX = FIVE | {3: (S, 1), 4: (2 * S, 0.5), 5: (2 * S, -0.5), 6: (S, -1), 15: (3 * S, -1), 11: (0, -1.55)}
OPEN = FIVE | {11: (0.75, -1.15), 3: (S, 1), 4: (2 * S, 0.5), 5: (3 * S, 1), 15: (3 * S, 2), 6: (4 * S, 0.5)}
BASE = "[CH2:7][CH2:8][CH2:9]1"


@figure("o2-08-check-word-of-a-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four fields. W: a ring of five and a ring of six that share a side, with an OH at the shared side and a C=O in the ring of six. X: cyclopentanone and but-3-en-2-one. Y: the same two rings without OH, with a C=C beside the C=O. Z: cyclopentanone with the chain CH2-CH2-CO-CH3 on the carbon atom beside its C=O.")
def four(c):
    page(c, FULL, H)
    for name, b in zip("WXYZ", fields(c, 2.54 * H, 1, 4), strict=True):
        scene(c, b, name, "")
        x, y = (b[0] + b[2]) / 2 + 0.05, (b[1] + b[3]) / 2 - 0.15
        if name == "W":
            general(c, "[C:1]12([OH:11])[CH:2](" + BASE[:-1] + "1)[CH2:3][CH2:4][C:5](=[O:15])[CH2:6]2", x, y, xy=SIX, bond=0.62, middle=True)
        elif name == "Y":
            general(c, "[C:1]12=[CH:6][C:5](=[O:15])[CH2:4][CH2:3][CH:2]1[CH2:7][CH2:8][CH2:9]2", x, y, xy=SIX, bond=0.62, middle=True)
        elif name == "Z":
            general(c, "[C:1]1(=[O:11])[CH:2]([CH2:7][CH2:8][CH2:9]1)[CH2:3][CH2:4][C:5](=[O:15])[CH3:6]", x, y, xy=OPEN, bond=0.53, middle=True)
        else:
            top = {1: (0, 0.851), 2: (0.809, 0.263), 3: (0.5, -0.688), 4: (-0.5, -0.688), 5: (-0.809, 0.263), 6: (0, 1.851)}
            general(c, "[C:1]1(=[O:6])[CH2:2][CH2:3][CH2:4][CH2:5]1", x, 3.35, xy=top, bond=0.62, middle=True)
            say(c, x, 2.2, "+")
            chain(c, "C = C C(=O) C", x, 1.15, 0.66, shade=False)
