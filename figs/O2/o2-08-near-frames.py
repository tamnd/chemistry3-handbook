"""O2, Chapter 8, fig:mic-near. A thiolate at the near door of but-3-en-2-one."""

from _o2_08 import FULL, NEAR, door, fields, figure, move, page, piece, scene, step

H = 1.95
M = step("thiolate-near-door-of-butenone")
WORDS = ["attack at the near carbon", "oxygen takes a proton", "an alcohol with its C=C"]


@figure("o2-08-near-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three fields. 1: a curved arrow goes from the pair of RS minus to the C=O carbon of an enone, and a second one from the C=O bond to oxygen. 2: the carbon atom has four single bonds and an O minus, which takes a proton from water. 3: an alcohol with SR and OH on one carbon atom, and the C=C bond where it was.")
def near(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 1, 3)):
        scene(c, b, k + 1, WORDS[k])
        _, at = piece(c, M, k + 1, (b[0] + b[2]) / 2 + 0.05, (b[1] + b[3]) / 2 + 0.2, names={20: "R"}, new=[(1, 4)] if k else (), bond=0.82, only=None if k < 2 else [0])
        if not k:
            door(c, at(4), "near", words="")
            move(c, "A", b[2] - 0.4, b[3] - 0.4)
