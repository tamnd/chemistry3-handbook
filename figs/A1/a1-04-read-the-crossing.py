"""A1, Chapter 4, fig:spc-read-the-crossing. The pH of an acid, of its salt and of a middle form as three crossings."""

from _a1_04 import LINE, STRUT, page, solve
from _a1_04_lines import OH, OX, WATER, height, meet, species, water

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOW, ETH, CARB = -8, (4.757,), (6.352, 10.329)
ACID, SALT, SODA = solve([(ETH, 0.1, 0)]), solve([(ETH, 0.1, 0)], 0.1), solve([(CARB, 0.1, 0)], 0.1)
assert [round(p, 2) for p in (ACID, SALT, SODA)] == [2.88, 8.88, 8.34]
assert abs(height(CARB, 0.1, 0, SODA) + 3) < 0.03 and abs(height(CARB, 0.1, 2, SODA) + 3) < 0.03


@figure("a1-04-read-the-crossing", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two diagrams of the logarithm of the concentration against the pH. Left, ethanoic acid: the falling line of H3O+ meets the rising line of the ion at pH 2.88, and the "
            "falling line of the whole molecule meets the rising line of OH- at pH 8.88. Right, hydrogencarbonate: the lines of CO2 and of the carbonate ion cross at pH 8.34, "
            "two units below the top.")
def cross(c):
    page(c, FULL, 2.9)
    c.text((0.05, 7.05), STRUT + "logarithm of the concentration in mol/L", pos="right", color="mutedtext")
    for x0, pka, marks in ((0.95, ETH, ((ACID, -ACID, "acid: 2.88", 0.35, -0.75, "left"), (SALT, SALT - 14, "salt: 8.88", 0, -0.75, "center"))),
                           (7.75, CARB, ((SODA, height(CARB, 0.1, 0, SODA), "8.34", 0, 0.75, "center"),))):
        f = ph.Frame(c, (0, 14), (LOW, 0), box=(x0, 1.05, x0 + 5.5, 6.2))
        f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=range(LOW, 1, 2), yticklabels=[f"${y}$" for y in range(LOW, 1, 2)], grid=True)
        water(f, c, 0, 14, LOW)
        for k in range(len(pka) + 1):
            species(f, pka, 0.1, k, 0, 14, LOW, 2.3, color=(LINE[0], LINE[3])[k] if len(pka) == 1 else (LINE[0], LINE[1], LINE[3])[k])
        for p, y, words, dx, dy, pos in marks:
            meet(c, f, p, y, 0.12)
            c.text(f(p + dx, y + dy), STRUT + words, color="#B45309", pos=pos)
        c.text((x0 + 2.75, 0.25), "pH", color="mutedtext")
        names = (((1.9, -0.55, r"$\mathrm{CH_3COOH}$", "#4F74C4"), (12.0, -0.55, r"$\mathrm{CH_3COO^-}$", LINE[3]), (6.0, -7.4, OX, WATER), (8.2, -7.4, OH, WATER))
                 if len(pka) == 1 else
                 ((2.0, -0.55, r"$\mathrm{CO_2}$", "#4F74C4"), (8.34, -0.55, r"$\mathrm{HCO_3^-}$", LINE[1]), (12.9, -0.55, r"$\mathrm{CO_3^{2-}}$", LINE[3]),
                  (5.95, -7.4, OX, WATER), (8.15, -7.4, OH, WATER)))
        for x, y, words, ink in names:
            c.text(f(x, y), STRUT + words, color=ink, size="small")
