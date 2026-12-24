"""O2, Chapter 11, fig:dzn-where-colour. Three dyes and the line around the row of each."""

from _o2 import page
from _o2_11 import CENTRE, OUT, bridge, group, line, minus, pair, row, say, sides

from chb.figlib import FULL, figure

H = 3.6
B = 0.6


@figure("o2-11-where-the-colour-lives", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three molecules, one below the other. Azobenzene: two rings with N=N between them. Butter yellow: the same with N(CH3)2 at one end. The anion of methyl orange: N(CH3)2 at one end and an SO3 group with a minus at the other. "
            "An orange band with a line around it covers both rings and the bridge, and also the nitrogen atom of N(CH3)2. The SO3 group is outside.")
def colour(c):
    page(c, FULL, H)
    for n, (name, note, giver, salt) in enumerate((("azobenzene", "both rings and the bridge", False, False), ("butter yellow", "a giver joins the row", True, False), ("methyl orange", "the sulfur group is outside", True, True))):
        y = 7.2 - 3.0 * n
        r, s, p, q = bridge(c, 3.0, y, B)
        bonds = sides(r) + sides(s) + [(r[2], p), (p, q), (q, s[5])]
        if giver:
            g = r.out(5, 1.12)
            line(c, r[5], r.out(5, 0.8))
            group(c, g, "N(CH3)2", "left", OUT)
            pair(c, g, 90, OUT, 0.185)
            bonds.append((r[5], g - 0.09 * r.unit(5)))
        if salt:
            line(c, s[2], s.out(2, 0.7))
            group(c, s.out(2), "SO3")
            minus(c, s.out(2) + (0.7, 0.2))
        row(c, bonds, fills=(r, s), r=0.24)
        say(c, 9.1, y + 0.55, r"\textbf{" + name + "}", pos="right")
        say(c, 9.1, y + 0.05, note, CENTRE if n < 2 else "ink", pos="right")
