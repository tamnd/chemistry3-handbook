"""O2, Chapter 7, fig:ald-malonyl. One joining step of fat making: carbon dioxide leaves, the enolate attacks, the sulfur group leaves."""

from _o2_07 import FULL, GIVE, TAKE, fields, figure, move, page, piece, say, scene, step

H = 3.4
M = step("malonyl-thioester-joins")
WORDS = ["carbon dioxide leaves the giver", "its pair attacks the chain", "the sulfur group leaves", "longer by two carbon atoms"]
NAMES = {8: "R", 9: "chain", 13: "Enz"}


@figure("o2-07-malonyl-round", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. 1: a malonyl thioester with COO minus at its left end; the pair of O minus goes to a new C=O, the bond to the orange CH2 opens, and its pair goes to the C=C of an enolate. 2: the orange enolate attacks the blue C=O carbon of a chain on sulfur, S-Enz. "
            "3: the pair of O minus comes back and S-Enz leaves. 4: the chain has a new C=O and two more carbon atoms, both orange, and hangs on S-R.")
def way(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 2, 2)):
        scene(c, b, k + 1, WORDS[k])
        shade = [(GIVE, 4, 5)] + ([(TAKE, 9, 10)] if k else [])
        _, at = piece(c, M, k + 1, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.2, names=NAMES, shade=shade, new=[(10, 4)] if k > 1 else (), bond=0.86, r=0.25)
        if k == 0:
            say(c, at(2)[0] - 0.1, at(2)[1] - 0.95, r"$\mathrm{CO_2}$", "ink")
        if k in (1, 2):
            move(c, ("E*", "L")[k - 1], b[2] - 0.5, b[3] - 0.45)
