"""O3, Chapter 3: lending in both forms."""

from _o3_03_draw import FULL, page, bond_letters, empty_bond, full_bond, math, model, np, words, figure


@figure("o3-03-lending-in-both-forms", size=(FULL, 2.6), aspect="auto", kind="orbital",
        alt="Ethane from the side, a model. Left, the gap form: the blue full cloud of a C-H bond points up at the left "
            "carbon atom, and the orange plus part behind the right carbon atom lies along it. Right, on top: both hydrogen "
            "atoms point up, the minus part and the plus part round the hydrogen atom meet the blue cloud, and the large part "
            "points away.")
def lending_in_both_forms(c):
    page(c, FULL, 2.6)
    u = np.array([math.sin(math.radians(20.9)), math.cos(math.radians(20.9))])
    for x, down, name in ((1.9, 1, "gap form: plus lies along plus"), (8.9, -1, "on top: plus and minus meet")):
        p, q = np.array([x, 3.15]), np.array([x + 1.95, 3.15])
        h, g = p + 1.45 * np.array([-u[0], u[1]]), q + 1.45 * np.array([u[0], -down * u[1]])
        full_bond(c, p, h, width=0.36)
        empty_bond(c, q, g, back=1.75, layer=2)
        c.segment(p, q, color="ink", width=1.4)
        for o, k in ((p, "C"), (q, "C"), (h, "H"), (g, "H")):
            bond_letters(c, o, k, 0.17)
        words(c, x + 1.0, 0.55, name)
    model(c, 13.35, 6.25)
