"""O3, Chapter 14: three centres two electrons."""

from _o3_14_draw import FULL, page, bond_letters, drop, HELP, math, np, tint, words, figure


@figure("o3-14-three-centres-two-electrons", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="At the left three carbon atoms at the corners of a triangle, each with one drop-shaped orbital that points to "
            "the middle. At the right the same three atoms with one cloud between all three, and the words two electrons in "
            "it.")
def three_centres_two_electrons(c):
    page(c, FULL, 2.5)
    for x, whole in ((3.2, False), (10.2, True)):
        p = {"C1": (x - 1.35, 1.75), "C2": (x + 1.35, 1.75), "C6": (x, 4.75)}
        m = np.array([x, 2.75])
        if whole:
            a = np.linspace(0, 2 * math.pi, 121)
            r = 1.28 + 0.34 * np.cos(3 * (a - math.pi / 2))
            c.polygon([(x + s * math.cos(t), 2.72 + 1.02 * s * math.sin(t)) for s, t in zip(r, a, strict=True)], fill=tint(HELP, 0.7), color=HELP, width=1.1)
            words(c, x, 2.7, "2 electrons", HELP)
        for n, q in p.items():
            d = m - np.array(q)
            if not whole:
                drop(c, q, math.degrees(math.atan2(d[0], d[1])), 1.75, 0.42, HELP, 0.75, sign="+")
            bond_letters(c, q, n, 0.3)
    words(c, 6.7, 3.0, r"$\rightarrow$")
    words(c, 3.2, 5.7, "three orbitals")
    words(c, 10.2, 5.7, "one cloud")
    words(c, 3.2, 0.6, "one from each carbon atom", "mutedtext")
    words(c, 10.2, 0.6, "one pair for three atoms", "mutedtext")
