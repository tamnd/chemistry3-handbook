"""F4, Chapter 7, fig:arr-chlorine. Two half arrows part a chlorine molecule, and what one full arrow would claim.

The energies are for one mole in the gas: the bond 242.6 kJ/mol (cox1989), the first ionization energy of chlorine 12.9676 eV
(kramida2024) and its electron affinity 3.613 eV (linstrom2026).
"""

from _f4_arrows import PT, WRONG, arrow, bent, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.95
KJ = 96.4853                              # kJ/mol for 1 eV
BOND = 242.6
IONS = BOND + (12.9676 - 3.613) * KJ


@figure("f4-07-chlorine-in-light", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above: a chlorine molecule with two half arrows, light, and two chlorine atoms with 7 electrons each; a short bar, 243 "
            "kilojoules per mole. Below: the same molecule with one full arrow and two ions, with 6 and 8 electrons; a bar of 1145 "
            "kilojoules per mole, almost five times as long.")
def chlorine_in_light(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/chlorine-in-light.yaml")
    assert round(IONS) == 1145 and 4.7 < IONS / BOND < 4.75
    c.text((9.35, 4.6), "energy, kJ/mol", pos="right", gap=0, color="muted")
    scale = 2.9 / IONS
    for y, good in ((3.55, True), (1.35, False)):
        d, at = put(c, m, 1, 0.3, y, bond=1.3, arrows=good)
        if not good:
            a, b = at(1), at(2)
            bent(c, (a + b) / 2 + [0, 0.07], b + [-0.08, 0.36], 0.28, WRONG)
        arrow(c, "one-way", (d.box[2] + 0.3, y), 1.1)
        c.label((d.box[2] + 0.85, y + 0.28), r"h\nu" if good else "?", pos="center")
        x = d.box[2] + 2.1
        for k, n in enumerate((7, 7) if good else (6, 8)):
            p = (x + 1.6 * k, y)
            molecules._letters(c, p, "Cl")
            spots = [(0, 1), (0, -1), (-1, 0) if k == 0 else (1, 0), (1, 0) if k == 0 else (-1, 0)]
            left = n
            for ux, uy in spots:
                two = min(2, left)
                left -= two
                r = 0.34 if ux else 0.29
                for s in ((1, -1) if two == 2 else (0,) if two else ()):
                    c.point((p[0] + r * ux + 1.9 * PT * s * abs(uy), p[1] + r * uy + 1.9 * PT * s * abs(ux)),
                            color="accent" if two == 1 else "#15803D", r=1.2 if two == 1 else 0.85)
            assert left == 0
            if not good:
                c.label((p[0] + (0.42 if k == 0 else 0.42), p[1] + 0.33), "+" if k == 0 else "-", pos="center")
            c.text((p[0], y - 0.72), str(n), pos="center", color="ink" if good else WRONG)
        c.text((d.box[0] + 0.95, y - 0.72), "14 electrons", pos="center", color="muted")
        e = BOND if good else IONS
        c.rounded_rect(9.35, y - 0.2, 9.35 + scale * e, y + 0.2, 0.02, fill="accent" if good else WRONG, color=None)
        c.text((9.35 + scale * e + 0.12, y), f"{e:.0f}", pos="right", gap=0)
