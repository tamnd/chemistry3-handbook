"""O2, Chapter 14, fig:ser-cell. One link in the ribosome: the chain changes its holder."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, general, goes, mark, page, panel, tint, words

from chb.figlib import FULL, figure

H = 3.1
LEFT = {5: (0, -1), 4: (0, 0), 2: (0, 1), 3: (0.866, 1.5), 1: (-0.866, 1.5)}


def carrier(c, x, y, colour, name):
    """A carrier of RNA: a slim body that stands with its foot on the tape."""
    c.rounded_rect(x - 0.52, y - 1.5, x + 0.52, y, 0.3, fill=tint(colour, 0.75), color=colour, width=1.0)
    words(c, x, y - 0.75, name, colour)


def tape(c, x0, x1, y):
    c.polygon([(x0, y), (x1, y), (x1, y + 0.28), (x0, y + 0.28)], fill=tint("#A16207", 0.7), color="#A16207", width=0.9)
    for k in range(1, round((x1 - x0) / 0.33)):
        c.path([(x0 + 0.33 * k, y), (x0 + 0.33 * k, y + 0.16)], color="#A16207", width=0.7)


@figure("o2-14-cell-does-not-need-coats", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two pictures with an arrow between them. In each, two carriers stand side by side on a tape inside a large pale body, the ribosome. Left: the left carrier holds a chain by "
            "an oxygen atom, an ester, and the right carrier holds one unit with a free NH2 group that points at the teal carbon atom. Right: the left carrier is empty and has an OH group, "
            "and the chain hangs on the nitrogen atom of the unit on the right carrier.")
def ribosome(c):
    page(c, FULL, H)
    b = 0.72
    for x0 in (0.1, 7.35):
        panel(c, x0, 0.1, x0 + 6.0, 7.7, ENZYME, 0.93, r=0.5)
        tape(c, x0 + 0.3, x0 + 5.7, 1.0)
        words(c, x0 + 3.0, 0.6, "a tape with the message", "#A16207")
        carrier(c, x0 + 1.75, 2.95, OUT, "tRNA")
        carrier(c, x0 + 4.25, 2.95, IN, "tRNA")
    goes(c, (6.2, 4.4), (7.25, 4.4), width=1.3)
    # before: the chain is an ester on the left carrier
    _, at = general(c, "[CH3:5][O:4][C:2](=[O:3])[CH3:1]", LEFT, 1.85, 2.95 + b, names={5: "", 1: ""}, bond=b, anchor=4, colours={4: OUT})
    mark(c, at(2), CENTRE, k=0.6)
    beads(c, at(1), 4)
    general(c, "[CH3:5][O:4][C:2](=[O:3])[CH:6]([CH3:7])[NH2:8]", {5: (0, -1), 4: (0, 0), 2: (0, 1), 3: (0.866, 1.5), 6: (-0.866, 1.5), 7: (-0.866, 2.5), 8: (-1.732, 1.0)},
                    4.35, 2.95 + b, names={5: "", 7: "R"}, bond=b, anchor=4, colours={8: IN}, h={8: "left"})
    # after: the chain hangs on the nitrogen atom of the next unit
    general(c, "[CH3:5][OH:4]", {5: (0, -1), 4: (0, 0)}, 9.1, 2.95 + b, names={5: ""}, bond=b, anchor=4, colours={4: OUT})
    _, dt = general(c, "[CH3:5][O:4][C:2](=[O:3])[CH:6]([CH3:7])[NH:8][C:9](=[O:10])[CH3:11]",
                    {5: (0, -1), 4: (0, 0), 2: (0, 1), 3: (0.866, 1.5), 6: (-0.866, 1.5), 7: (-0.866, 2.5), 8: (-1.732, 1.0), 9: (-2.598, 1.5), 10: (-2.598, 2.5), 11: (-3.464, 1.0)},
                    11.6, 2.95 + b, names={5: "", 7: "R", 11: ""}, bond=b, anchor=4, colours={8: IN}, h={8: "right"})
    mark(c, dt(9), CENTRE, k=0.6)
    beads(c, dt(11), 3)
    words(c, 3.1, 7.3, "an ester, ready")
    words(c, 10.35, 7.3, "an amide, one unit longer")


def beads(c, p, n):
    """The rest of the chain as circles, from the open end p upwards."""
    q = [p + ((-0.4 if k % 2 else -0.17), 0.13 + 0.42 * k) for k in range(n)]
    for a, b in zip(q, q[1:], strict=False):
        c.path([a, b], color=CENTRE, width=1.2)
    for a in q:
        c.circle(a, 0.21, n=40, color=CENTRE, fill=tint(CENTRE, 0.65), width=0.9)
