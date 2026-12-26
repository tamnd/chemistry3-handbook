"""O3, Chapter 6: loose and tight."""

from _o3_06 import CENTRE, PASS, frame, lines, math, np, page, sn2_pass, solid, words

from chb.figlib import FULL, figure


@figure("o3-06-loose-and-tight", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Two passes. Left, tight: HO and Br both hang on one carbon atom by half bonds, with three hydrogen atoms between them. Right, loose: a long dotted bond between two CH3 groups, and a round arrow shows that the right group "
            "turns.")
def loose_and_tight(c):
    page(c, FULL, 2.35)
    frame(c, 0.15, 0.2, 6.65, 5.8)
    frame(c, 6.95, 0.2, 13.45, 5.8)
    words(c, 3.4, 5.4, "tight")
    words(c, 10.2, 5.4, "loose")
    solid(c, *sn2_pass(), 3.15, 3.15, 1.0, -18, 12)
    lines(c, 3.4, 0.95, ["two became one,", "and all must fit: $\\Delta S^\\ddagger$ negative"], "mutedtext")
    atoms, bonds = [], []
    for m, s in ((-1.35, 1), (1.35, -1)):
        k = len(atoms)
        atoms.append(((m, 0, 0), "C", 0.36, CENTRE if s > 0 else PASS))
        for t in np.radians([90, 210, 330] if s > 0 else [60, 180, 300]):
            bonds.append((k, len(atoms)))
            atoms.append(((m - 0.2 * s, 1.07 * math.cos(t), 1.07 * math.sin(t)), "H", 0.25, "white"))
    solid(c, atoms, [*bonds, (0, 4, "half")], 10.1, 3.15, 1.0, -18, 12)
    t = np.linspace(-0.75 * math.pi, 0.75 * math.pi, 40)
    ring = [(12.25 + 0.28 * math.cos(a), 3.2 + 0.8 * math.sin(a)) for a in t]
    c.path(ring[:-2], color=PASS, width=1.3)
    c.arrow(ring[-3], ring[-1], color=PASS, width=1.3)
    lines(c, 10.2, 0.95, ["one is on the way to two,", "and it turns freely: $\\Delta S^\\ddagger$ positive"], "mutedtext")
