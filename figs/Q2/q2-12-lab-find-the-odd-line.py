"""Q2, Chapter 12, fig:err-lab-sheet. The sheet of the paper lab: twenty lines, three of them changed."""
from _q2_12 import FULL, STRUT, figure, num, one, page


@figure("q2-12-lab-find-the-odd-line", size=(FULL, 3.55), kind="drawing",
        alt="A sheet with twenty molecules in two columns and one energy beside each. The order is mixed.")
def chart(c):
    page(c, FULL, 3.55)
    left = (("hexan-1-ol", -18.4), ("propene", 5.5), ("acetone", -15.9), ("ethane", 7.7), ("butan-1-ol", -17.9), ("hexan-2-one", -13.7), ("pentane", 9.6), ("methanol", -21.3), ("oct-1-ene", 1.9), ("propane", 8.4))
    right = (("pentan-2-one", -14.7), ("hexane", 10.4), ("ethanol", -20.9), ("hex-1-ene", 6.6), ("heptane", -11.2), ("pentan-1-ol", -19.1), ("butane", 8.8), ("heptan-2-one", -12.7), ("but-1-ene", 5.8), ("propan-1-ol", -20.3))
    changed = {"heptane": 11.2, "butan-1-ol": -19.7, "oct-1-ene": 8.0}
    ALIAS = {"propene": "prop-1-ene", "butane": "n-butane", "pentane": "n-pentane"}
    assert len({n for n, _ in left + right}) == 20
    for n, v in left + right:
        assert abs(one(ALIAS.get(n, n))["measured"] - changed.get(n, v)) < 0.06, (n, one(ALIAS.get(n, n))["measured"])
    for j, col in enumerate((left, right)):
        x = 0.2 + 6.9 * j
        c.text((x + 0.1, 8.55), STRUT + "molecule", pos="right", gap=0, color="muted")
        c.text((x + 6.0, 8.55), STRUT + "energy, kJ/mol", pos="left", gap=0, color="muted")
        c.segment((x, 8.2), (x + 6.1, 8.2), color="muted", width=0.8)
        for i, (n, v) in enumerate(col):
            y = 7.8 - 0.8 * i
            c.text((x + 0.1, y), STRUT + n, pos="right", gap=0)
            c.text((x + 5.5, y), STRUT + num(v, 1), pos="left", gap=0)
            c.segment((x, y - 0.4), (x + 6.1, y - 0.4), color="light", width=0.6)
