"""Q1, Chapter 13, fig:scf-density-as-a-map. Three numbers times three clouds, and their sum."""
from _q1_13 import BACK, BOTH, END, FULL, HEH, ONE, TOTAL, TWO, R, card, density, nucleus, page, phi, rings, tint

from chb.figlib import figure

LEVELS = (0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 1.6)


@figure("q1-13-density-matrix-as-a-map", size=(FULL, 2.2), kind="phase-map",
        alt="Four maps of clouds in a row, with a plus sign between the first three and an equals sign before the last. First 1.286 times the cloud round the helium, dense and round. "
            "Then twice 0.540 times the shared cloud, which stands between the nuclei and nearer to the helium. Then 0.227 times the wide thin cloud round the proton. The last map is their sum, an egg with its dense end at the helium. "
            "The electrons in each: 1.286, 0.487 and 0.227, together 2.")
def maps(c):
    page(c, FULL, 2.2)
    p11, p12, p22 = END
    shared = 2 * p12 * HEH["S"]
    assert [round(v, 3) for v in (p11, p12, p22, shared)] == [1.286, 0.540, 0.227, 0.487] and abs(p11 + shared + p22 - 2) < 1e-6
    one, two = (lambda x, a: phi(1, x, a)), (lambda x, a: phi(2, x, a))
    k = 0.62
    for i, (f, colour, head, count) in enumerate(((lambda x, a: p11 * one(x, a) ** 2, ONE, r"P_{11}\,\phi_1\phi_1", "1.286"), (lambda x, a: 2 * p12 * one(x, a) * two(x, a), BOTH, r"2P_{12}\,\phi_1\phi_2", "0.487"),
                                                  (lambda x, a: p22 * two(x, a) ** 2, TWO, r"P_{22}\,\phi_2\phi_2", "0.227"), (lambda x, a: density(x, END, a), TOTAL, r"\rho", "2.000"))):
        x0 = 0.05 + 3.46 * i
        card(c, x0, 1.15, x0 + 2.93, 4.55, color="light")
        at = lambda q, x0=x0: (x0 + 1.0 + k * q[0], 2.85 + k * q[1])  # noqa: E731
        for j, level in enumerate(LEVELS):
            for ring in rings(f, level):
                c.path([at(q) for q in ring], closed=True, color=None, fill=tint(colour, 0.88 - 0.115 * j), layer=BACK)
        for place, name in ((0, "He"), (R, "H")):
            nucleus(c, at((place, 0)), name, r=0.17)
        c.label((x0 + 1.47, 5.05), head, pos="center", color=colour)
        c.text((x0 + 1.47, 0.7), count)
        if i:
            c.label((x0 - 0.26, 2.85), "+" if i < 3 else "=", pos="center", size="large")
            c.label((x0 - 0.26, 0.7), "+" if i < 3 else "=", pos="center")
    c.text((6.73, 0.2), "electrons", color="muted")
