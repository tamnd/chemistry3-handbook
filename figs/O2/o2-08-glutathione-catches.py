"""O2, Chapter 8, fig:mic-glutathione. Glutathione as three beads, and its sulfur atom at the far end of propenal."""

from _o2_08 import FAR, FULL, door, fields, figure, move, page, piece, say, scene, step, tint

H = 3.1
M = step("thiolate-and-propenal")
WORDS = ["the far end is open", "the enolate takes a proton", "held by sulfur, C=O is back"]


@figure("o2-08-glutathione-catches", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. First, glutathione as three beads in a row, Glu, Cys and Gly, with an SH group on the bead in the middle and the letter G for the whole. 1: a curved arrow from the sulfur of GS minus to the far carbon of propenal, and two more that move the pair to oxygen. "
            "2: sulfur is bound with a thick line, and the enolate takes a proton from water. 3: GS-CH2-CH2-CHO.")
def catches(c):
    page(c, FULL, H)
    b = fields(c, 2.54 * H, 2, 2)
    scene(c, b[0], "", "glutathione, for short: G−SH")
    y = 5.55
    for k, name in enumerate(("Glu", "Cys", "Gly")):
        x = 1.35 + 1.95 * k
        if k:
            c.segment((x - 1.5, y), (x - 0.45, y), color="ink", width=2.4)
        c.circle((x, y), 0.5, fill=tint("#E3C440", 0.55) if k == 1 else "#E5E7EB", color="ink", width=0.9)
        say(c, x, y, name)
    c.segment((3.3, y + 0.5), (3.3, y + 1.0), color="ink", width=1.4)
    say(c, 3.3, y + 1.25, r"$\mathrm{SH}$", "#7A6A10")
    for k in (0, 1, 2):
        x0, y0, x1, y1 = b[k + 1]
        scene(c, b[k + 1], k + 1, WORDS[k])
        _, at = piece(c, M, k + 1, (x0 + x1) / 2 + 0.1, (y0 + y1) / 2 + 0.22, names={20: "G"}, new=[(1, 2)] if k else (), bond=0.86, only=None if k < 2 else [0])
        if not k:
            door(c, at(2), "far", words="")
            move(c, "A", x1 - 0.4, y1 - 0.4)
