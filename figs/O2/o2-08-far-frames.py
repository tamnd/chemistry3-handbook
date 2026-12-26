"""O2, Chapter 8, fig:mic-far. A thiolate at the far door of but-3-en-2-one."""

from _o2_08 import FULL, door, fields, figure, move, page, piece, scene, step

H = 1.95
M = step("thiolate-far-door-of-butenone")
WORDS = ["attack at the far carbon", "the enolate takes a proton", "a ketone: C=O is back"]


@figure("o2-08-far-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three fields. 1: a curved arrow goes from the pair of RS minus to the far carbon of an enone, a second one from the C=C to the bond beside it, and a third one from the C=O bond to oxygen. 2: an enolate with C=C and O minus; its pair takes a proton from water at the alpha carbon. 3: a ketone with SR on the beta carbon and a new H on the alpha carbon.")
def far(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 1, 3)):
        scene(c, b, k + 1, WORDS[k])
        _, at = piece(c, M, k + 1, (b[0] + b[2]) / 2 + (0 if k else 0.1), (b[1] + b[3]) / 2 + 0.2, names={20: "R"}, new=[(1, 2)] if k else (), bond=0.82, only=None if k < 2 else [0])
        if not k:
            door(c, at(2), "far", words="")
            move(c, "A", b[2] - 0.4, b[3] - 0.4)
