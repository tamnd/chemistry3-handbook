"""O3, Chapter 3: sigma and sigma star."""

from _o3_03_draw import FULL, page, bond_letters, empty_bond, EMPTY_INK, full_bond, FULL_INK, GREY, math, model, np, words, figure


@figure("o3-03-sigma-and-sigma-star", size=(FULL, 2.4), aspect="auto", kind="orbital",
        alt="Two pieces of ethane, a model. Left, a C-H bond with its full cloud in blue between the carbon and the hydrogen "
            "atom, with a plus. Right, the empty partner of a C-H bond in orange: one part round the hydrogen atom, a small "
            "one with a minus between the atoms, and a large part with a plus behind the carbon atom.")
def sigma_and_sigma_star(c):
    page(c, FULL, 2.4)
    u = np.array([math.sin(math.radians(20.9)), math.cos(math.radians(20.9))])
    p = np.array([3.4, 2.1])
    q = p + 1.75 * np.array([-u[0], u[1]])
    full_bond(c, p, q, width=0.4)
    c.segment(p, p + np.array([1.5, 0]), color=GREY, width=1.2)
    bond_letters(c, p, "C", 0.18)
    bond_letters(c, q, "H", 0.18)
    words(c, 3.4, 0.5, "$\\sigma$: full, two electrons", FULL_INK)
    words(c, 5.05, 2.1, "to the other C", "mutedtext", pos="right")
    p = np.array([10.4, 3.2])
    q = p + 1.75 * np.array([u[0], -u[1]])
    empty_bond(c, p, q, back=1.9)
    c.segment(p, p - np.array([1.5, 0]), color=GREY, width=1.2)
    bond_letters(c, p, "C", 0.18)
    bond_letters(c, q, "H", 0.18)
    words(c, 9.4, 0.5, "$\\sigma^*$: empty", EMPTY_INK)
    words(c, 10.75, 4.6, "the large part,", EMPTY_INK, pos="right")
    words(c, 10.75, 4.15, "behind carbon", EMPTY_INK, pos="right")
    c.segment((11.95, 2.55), (10.95, 2.28), color=GREY, width=0.7)
    words(c, 12.0, 2.6, "node", "mutedtext", pos="right")
    model(c, 13.35, 5.75)
