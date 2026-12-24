"""I2, Chapter 1, fig:wer-three-drawings. The purple chloride in water, drawn by three people."""

from _i2_01 import AMMONIA, ball, bond, loose, metal, page, panel, strew
from _i2_complex import brackets, hashed, places, plain, wedge

from chb.figlib import FULL, figure

COLOURS = "real"
CHLORINE = "#15803D"


@figure("i2-01-problem-three-drawings", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Three drawings of the same parts, one cobalt, five ammonia, three chlorine. J: five ammonia and one chlorine on the cobalt in "
            "brackets with 2 plus, two chloride ions apart. K: a chain with one chlorine on the cobalt, one ammonia below and four ammonia on "
            "the right, with 2 plus, two chloride ions apart. L: everything apart, a cobalt ion with 3 plus, five ammonia, three chloride ions.")
def problem_three_drawings(c):
    page(c, FULL, 2.7)
    edges = ((0.1, 4.3), (4.45, 9.5), (9.65, 13.36))
    for (x0, x1), title in zip(edges, "JKL", strict=True):
        panel(c, x0, 0.1, x1, 6.75)
        c.text((x0 + 0.35, 6.3), rf"\textbf{{{title}}}", gap=0)
    o = (1.95, 3.9)
    at = places(*o, 1.15)
    for k in (4, 5, 0, 1, 2, 3):
        (hashed if k > 3 else plain if k < 2 else wedge)(c, o, at[k], 0.33, 0.35)
        ball(c, at[k], "Cl" if k == 0 else "NH3", CHLORINE if k == 0 else AMMONIA, 0.35)
        if k == 1:
            metal(c, o, "Co", 0.33)
    brackets(c, *o, "2+", w=1.5, h=1.65)
    for x in (1.4, 2.9):
        ball(c, (x, 1.0), "Cl", CHLORINE, 0.36, charge="-")
    x, y = 5.2, 4.2
    metal(c, (x, y), "Co", 0.33)
    # the chain without its two loose ends
    bond(c, (x, y), (x, y + 0.9), 0.33, 0.35)
    ball(c, (x, y + 0.9), "Cl", CHLORINE, 0.35)
    bond(c, (x, y), (x, y - 0.9), 0.33, 0.35)
    ball(c, (x, y - 0.9), "NH3", AMMONIA, 0.35)
    for k in range(4):
        bond(c, (x + 0.88 * k, y), (x + 0.88 * (k + 1), y), 0.35 if k else 0.33, 0.35)
        ball(c, (x + 0.88 * (k + 1), y), "NH3", AMMONIA, 0.35)
    c.label((9.1, 5.0), "2+", pos="center", gap=0)
    assert loose((0, 1, 4)) == 2
    for dx in (0.9, 2.6):
        ball(c, (x + dx, 1.0), "Cl", CHLORINE, 0.36, charge="-")
    parts = [("Co", "3+")] + [("NH3", "")] * 5 + [("Cl", "-")] * 3
    spots = strew([0.42] + [0.36] * 8, 9.85, 0.3, 13.2, 5.9, seed=5, gap=0.18)
    for (kind, charge), p in zip(parts, spots, strict=True):
        if kind == "Co":
            c.circle(p, 0.42, fill="#CBD5E1", width=1.2)
            c.label(p, r"\mathrm{Co}^{3+}", pos="center", size="footnotesize", tick=True, gap=0)
        else:
            ball(c, p, kind, AMMONIA if kind == "NH3" else CHLORINE, 0.36, charge=charge)
