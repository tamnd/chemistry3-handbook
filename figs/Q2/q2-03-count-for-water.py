"""Q2, Chapter 3, fig:bas-count-water. Water in five sets, one dot for each function."""
from _q2_03 import FULL, HYBRID, INK, SET, STRUT, figure, ladder, page

KINDS = {"sto-3g": ("2s1p", "1s"), "6-31g": ("3s2p", "2s"), "6-31g*": ("3s2p1d", "2s"), "cc-pvdz": ("3s2p1d", "2s1p"), "cc-pvtz": ("4s3p2d1f", "3s2p1d")}


def count(word):
    return {word[i + 1]: int(word[i]) * (2 * "spdf".index(word[i + 1]) + 1) for i in range(0, len(word), 2)}


@figure("q2-03-count-for-water", size=(FULL, 2.7), kind="drawing",
        alt="Five rows of dots, one dot for one function, in columns for the kinds s, p, d and f. Filled dots belong to oxygen, open dots to the two hydrogens. STO-3G has 7 dots, 6-31G 13, 6-31G* 18, cc-pVDZ 24, cc-pVTZ 58.")
def dots(c):
    page(c, FULL, 2.7)
    col = {"s": 2.4, "p": 4.35, "d": 7.65, "f": 10.5}
    for k, x in col.items():
        c.text((x, 6.1), STRUT + k, pos="right", gap=0, size="large")
    c.text((12.9, 6.1), STRUT + "all")
    l, y = ladder(), 5.4
    for s, (o, h) in KINDS.items():
        a, b, n, rows = count(o), count(h), 0, 0
        for k, x in col.items():
            row = [True] * a.get(k, 0) + [False] * (2 * b.get(k, 0))
            n += len(row)
            per = 7 if k == "s" else 12 if k == "p" else 10
            for i, own in enumerate(row):
                c.point((x + 0.08 + 0.26 * (i % per), y - 0.3 * (i // per)), color=INK if own else HYBRID, hollow=not own, r=2.3)
                rows = max(rows, i // per)
        assert n == l[s][0]
        c.text((0.1, y - 0.15 * rows), STRUT + SET[s], pos="right", gap=0)
        c.text((12.9, y - 0.15 * rows), STRUT + str(n))
        c.segment((0.1, y - 0.3 * rows - 0.4), (13.2, y - 0.3 * rows - 0.4), color="light", width=0.7)
        y -= 0.85 + 0.3 * rows
    c.point((2.5, 0.4), color=INK, r=2.3)
    c.text((2.65, 0.4), STRUT + "on oxygen", pos="right")
    c.point((6.0, 0.4), color=HYBRID, hollow=True, r=2.3)
    c.text((6.15, 0.4), STRUT + "on the two hydrogen atoms", pos="right")
