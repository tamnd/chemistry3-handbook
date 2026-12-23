"""A2, Chapter 12, fig:hnd-check-twins. Five molecules with one marked pair each, for the check question."""

from _a2_12 import FULL, PROTON, draw, figure, letter, np, page, record, wedge, words

FIVE = (("propane", 2, "propane"), ("ethanol", 2, "ethanol"), ("butan-2-ol-r", 2, r"(\emph{R})-butan-2-ol"), ("pentan-3-ol", 2, "pentan-3-ol"),
        ("3-methylbutan-2-ol", None, "3-methylbutan-2-ol"))
PLACES = ((2.25, 5.6), (6.73, 5.6), (11.2, 5.6), (4.0, 1.75), (9.4, 1.75))


@figure("a2-12-check-twins-or-not", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Five skeletal formulas. Propane, ethanol, R butan-2-ol and pentan-3-ol each have the two hydrogens of one CH2 group marked. In 3-methylbutan-2-ol the two CH3 groups on "
            "one carbon atom are marked.")
def five(c):
    page(c, FULL, 3.0)
    for (name, n, label), (x, y) in zip(FIVE, PLACES, strict=True):
        mol = record(name)
        d = draw(c, mol, x, y, 0.95)
        if n:
            p = np.asarray(d.atom(n), float)
            up = 1 if mol.xy[n - 1][1] > min(q[1] for q in mol.xy) + 0.1 else -1
            for dx, near in ((-0.26, True), (0.26, False)):
                q = p + (dx, 0.62 * up)
                wedge(c, p, q, near, PROTON)
                words(c, q[0] + 0.35 * dx, q[1] + 0.24 * up, "H", PROTON)
        else:
            for k in (1, 3):
                p = np.asarray(d.atom(k), float)
                u = p - np.asarray(d.atom(2), float)
                c.circle(tuple(p), 0.2, color=PROTON, width=1.8)
                words(c, *(p + 0.55 * u / np.linalg.norm(u)), "CH$_3$", PROTON)
        words(c, x, y - (1.3 if y > 3 else 1.5), label)
    assert letter(record("butan-2-ol-r"), 3) == "R"
