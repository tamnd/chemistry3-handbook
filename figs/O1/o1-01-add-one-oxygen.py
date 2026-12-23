"""O1, Chapter 1, fig:car-add-oxygen. One oxygen atom in each place of the two butanes: four alcohols and three ethers."""

from _o1_01 import CENTRE, OUT, STRUT, page, read, skeleton

from chb.figlib import FULL, figure, tint

ROWS = (("butane", (("butan-1-ol", 1), ("butan-2-ol", 1), ("1-methoxypropane", 0), ("ethoxyethane", 0))),
        ("2-methylpropane", (("2-methylpropan-1-ol", 1), ("2-methylpropan-2-ol", 1), ("2-methoxypropane", 0))))


@figure("o1-01-add-one-oxygen", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two rows. From butane: butan-1-ol, butan-2-ol, 1-methoxypropane and ethoxyethane. From 2-methylpropane: 2-methylpropan-1-ol, "
            "2-methylpropan-2-ol and 2-methoxypropane. The four alcohols stand in teal boxes, the three ethers in amber boxes.")
def add_oxygen(c):
    page(c, FULL, 2.35)
    seen = set()
    for j, (start, made) in enumerate(ROWS):
        y = 4.55 - 2.9 * j
        skeleton(c, read(start), (1.38, y + 0.1), 0.48)
        c.text((1.5, y - 0.85), STRUT + start, color="mutedtext")
        c.arrow((2.35, y + 0.1), (2.95, y + 0.1), width=1.0)
        c.text((2.62, y + 0.45), "+ O")
        for k, (name, alcohol) in enumerate(made):
            mol = read(name)
            o = next(a for a in mol.atoms if a.symbol == "O")
            assert mol.formula == "C4H10O" and o.h == alcohol
            seen.add(mol.smiles)
            x, colour = 4.32 + (2.95 if j else 2.58) * k, CENTRE if alcohol else OUT
            c.rounded_rect(x - 1.22, y - 0.55, x + 1.22, y + 1.05, 0.12, fill=tint(colour, 0.92), color=colour, width=0.9)
            skeleton(c, mol, (x, y + 0.25), 0.46)
            c.text((x, y - 0.88), STRUT + name, size="footnotesize", color=colour)
    assert len(seen) == 7
    c.text((12.5, 1.95), STRUT + "4 alcohols", color=CENTRE)
    c.text((12.5, 1.45), STRUT + "3 ethers", color=OUT)
