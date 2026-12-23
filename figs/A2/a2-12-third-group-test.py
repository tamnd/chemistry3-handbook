"""A2, Chapter 12, fig:hnd-third. The test with a third group X on propane, on ethanol and on (S)-2-bromobutane."""

from _a2_12 import FULL, OTHER, draw, figure, letter, np, page, record, wedge, words

ROWS = (("propane", 2, "propane", "the same", "molecule twice", "="), ("ethanol", 2, "ethanol", "a mirror", "pair", "≠"),
        ("2-bromobutane-s", 4, r"(\emph{S})-2-bromobutane", "two", "diastereomers", "≠"))


def groups(c, d, n, up, front, back):
    """The two groups on the atom n of a flat chain, one in front of the page and one behind it."""
    p = np.asarray(d.atom(n), float)
    for dx, word, near in ((-0.26, front, True), (0.26, back, False)):
        q = p + (dx, 0.62 * up)
        ink = "ink" if word == "H" else OTHER
        wedge(c, p, q, near, ink)
        words(c, q[0] + 0.35 * dx, q[1] + 0.24 * up, word, ink)


@figure("a2-12-third-group-test", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Three rows. In each row a molecule with two marked hydrogens stands at the left, and the two molecules in which the one or the other hydrogen is replaced by X follow. "
            "Propane: the same molecule twice. Ethanol: a mirror pair. S 2-bromobutane: two diastereomers.")
def test(c):
    page(c, FULL, 3.6)
    at = (1.65, 5.2, 8.4)
    words(c, at[0], 8.03, "the molecule", "mutedtext")
    words(c, at[1], 8.03, "X for the one", "mutedtext")
    words(c, at[2], 8.03, "X for the other", "mutedtext")
    for k, (name, n, label, one, two, _) in enumerate(ROWS):
        y, mol = 6.68 - 2.5 * k, record(name)
        up = 1 if mol.xy[n - 1][1] > min(p[1] for p in mol.xy) + 0.1 else -1
        for x, front, back in zip(at, "HXH", "HHX", strict=True):
            d = draw(c, mol, x, y - 0.1 * up, 0.85)
            groups(c, d, n, up, front, back)
        words(c, 11.7, y + 0.62, label)
        words(c, 11.7, y + 0.06, one, OTHER)
        words(c, 11.7, y - 0.36, two, OTHER)
        if k < 2:
            c.segment((0.2, y - 1.2), (13.2, y - 1.2), color="light", width=0.8)
    assert letter(record("2-bromobutane-s"), 2) == "S"
