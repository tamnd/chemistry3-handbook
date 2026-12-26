"""O2, Chapter 14, fig:ser-four. An open amide, a plain beta-lactam and the core of penicillin, with the nitrogen atom seen from the side."""

from _o2_14 import CENTRE, OUT, general, mark, np, page, penicillin, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.95
R3 = 0.866


def side(c, x, y, high, name):
    """The plane of the three neighbours from the side, with the nitrogen atom in it or over it, and the pair as a pale cloud."""
    w, d = 1.25, 0.36
    c.polygon([(x - w - 0.25, y - d), (x + w - 0.25, y - d), (x + w + 0.25, y + d), (x - w + 0.25, y + d)], fill=tint("muted", 0.8), color="muted", width=0.7, layer=FILL)
    n = np.array([x, y + high])
    for s in ((1,) if high else (1, -1)):
        t = np.linspace(0, 2 * np.pi, 50)
        c.polygon(np.stack([n[0] + 0.2 * np.cos(t), n[1] + s * (0.5 + 0.32 * np.sin(t))], axis=1), fill=tint(OUT, 0.72), color=OUT, width=0.8)
    for p in ((-0.95, -0.16), (0.9, -0.2), (0.25, 0.26)):
        q = np.array([x, y]) + p
        c.path([n, q], color="ink", width=1.3)
        c.circle(q, 0.09, n=24, fill="ink", color=None)
    c.circle(n, 0.19, n=40, fill="white", color=OUT, width=1.1)
    words(c, *n, "N", OUT)
    words(c, x, y - 1.13, name)


@figure("o2-14-ring-of-four-with-n", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three amides, each with a teal carbon atom of the C=O and a brown nitrogen atom. Left, an open amide with angles of about 120 degrees, and below it a nitrogen atom that lies in "
            "the plane of its three neighbours, with its pair above and below the plane. In the middle a beta-lactam, a ring of four atoms with angles of about 90 degrees. Right, the core of "
            "penicillin, a ring of four beside a ring of five, and below it a nitrogen atom that stands above the plane of its three neighbours, with its pair pointing up.")
def three_amides(c):
    page(c, FULL, H)
    y = 4.9
    _, at = general(c, "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0)}, 1.7, y, names={1: "R", 5: "R'"},
                    colours={4: OUT}, bond=0.85, anchor=2)
    mark(c, at(2), CENTRE, k=0.6)
    words(c, 2.1, 7.0, "open amide")
    words(c, 1.35, 3.85, "120°", "accent")
    side(c, 2.1, 1.8, 0, "nitrogen flat")
    _, at = general(c, "[C:2]1(=[O:3])[NH:4][CH2:5][CH2:6]1", {2: (0, 0), 3: (-0.707, 0.707), 4: (1, 0), 5: (1, -1), 6: (0, -1)}, 5.75, y + 0.15, colours={4: OUT}, bond=0.95, anchor=2)
    mark(c, at(2), CENTRE, k=0.6)
    words(c, 6.1, 7.0, "beta-lactam")
    q = at(2)
    c.path([q + (0.36, 0), q + (0.36, -0.36), q + (0, -0.36)], color="accent", width=0.9)
    words(c, 6.22, 3.4, "90° in place of 120°", "accent")
    words(c, 6.22, 2.0, "a part of the strain")
    words(c, 6.22, 1.56, "goes in A, the rest in L")
    _, at = penicillin(c, 9.75, 4.45, 0.78)
    mark(c, at(4), CENTRE, k=0.6)
    words(c, 11.0, 7.0, "core of penicillin")
    side(c, 11.0, 1.8, 0.45, "nitrogen above the plane")
