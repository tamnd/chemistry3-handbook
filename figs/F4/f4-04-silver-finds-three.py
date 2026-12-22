"""F4, Chapter 4, fig:cpx-silver. Three solutions meet silver ions: 3, 2 and 1 formula units of silver chloride."""

from _f4_cobalt import SALTS, page
from _f4_complex import ball, octahedron

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-silver-finds-three", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Three boxes with one complex each and three silver ions coming in. Six ammonia at the cobalt: three pairs of "
            "silver and chloride lie at the bottom. Five ammonia and one chlorine at the cobalt: two pairs, and one silver "
            "ion is left over. Four ammonia and two chlorines: one pair, and two silver ions are left over.")
def silver_finds_three(c):
    page(c, FULL, 2.9)
    for i, (n, word, _, ligands, out) in enumerate(SALTS):
        x0 = 0.15 + 4.45 * i
        c.rounded_rect(x0, 1.0, x0 + 4.2, 6.6, 0.1, fill="#EFF6FF", width=1.0)
        order = {3: ["NH3"] * 6, 2: ["Cl"] + ["NH3"] * 5, 1: ["Cl", "Cl"] + ["NH3"] * 4}[out]
        assert sorted(order) == sorted(ligands) and order.count("NH3") == n and order.count("Cl") + out == 3
        octahedron(c, x0 + 2.1, 4.45, "Co", order, s=1.08, r=0.36, m=0.32, size="scriptsize")
        for k in range(3 - out):                                   # silver that finds nothing
            c.circle((x0 + 0.55 + 3.1 * k, 6.05), 0.33, fill="#E5E7EB", color="#6B7280", width=1.0)
            c.label((x0 + 0.55 + 3.1 * k, 6.05), r"\mathrm{Ag}^{+}", pos="center", size="scriptsize", tick=True)
        for k in range(out):
            x = x0 + 2.1 + 1.3 * (k - (out - 1) / 2)
            c.circle((x - 0.3, 1.55), 0.33, fill="#E5E7EB", color="#6B7280", width=1.0)
            c.label((x - 0.3, 1.55), r"\mathrm{Ag}", pos="center", size="scriptsize", tick=True)
            ball(c, (x + 0.3, 1.55), "Cl", r=0.3, size="scriptsize")
        c.segment((x0 + 0.2, 2.15), (x0 + 4.0, 2.15), color="light", width=0.8, dash="dashed")
        c.text((x0 + 2.1, 0.5), f"the {word} salt: {out} AgCl", color="muted")
