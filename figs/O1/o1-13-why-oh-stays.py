"""O1, Chapter 13, fig:oxy-why-stays. Four leaving groups on the scale of the pKa of their acids, from Table A of the volume."""

from _o1_13 import PKA, RIGHT, WRONG, arrow, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.35
X = lambda k: 1.0 + (k + 8) * 11.4 / 26
ROWS = ((PKA["hydrogen chloride"][0], r"\mathrm{Cl^-}", r"\mathrm{HCl}", "-7.0"), (PKA["oxonium"][0], r"\mathrm{H_2O}", r"\mathrm{H_3O^+}", "0.0"),
        (PKA["water"][0], r"\mathrm{HO^-}", r"\mathrm{H_2O}", "14.0"), (PKA["ethanol"][0], r"\mathrm{RO^-}", r"\mathrm{ROH}", r"\approx 16"))
assert PKA["water"][0] - PKA["oxonium"][0] == 14 and PKA["water"][0] - PKA["hydrogen chloride"][0] == 21


@figure("o1-13-why-oh-stays", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line with the numbers of acids from minus 8 to 18. Over it stand the leaving groups, under it their acids. Chloride stands at minus 7, water at 0, "
            "hydroxide at 14 and an alkoxide near 16. An arrow from hydroxide to water says: one proton more, 14 powers of ten.")
def why_oh_stays(c):
    page(c, FULL, H)
    y = 2.5
    n = 26
    for k in range(n):
        a, b = X(-8 + k), X(-7 + k)
        colour, t = (RIGHT, 0.55 + 0.45 * k / 12) if k < 12 else (WRONG, 1 - 0.45 * (k - 12) / 13)
        c.polygon([(a, y - 0.12), (b, y - 0.12), (b, y + 0.12), (a, y + 0.12)], fill=tint(colour, min(t, 0.99)), color=None, layer=FILL)
    c.polygon([(X(-8), y - 0.12), (X(18), y - 0.12), (X(18), y + 0.12), (X(-8), y + 0.12)], color="muted", width=0.7)
    for k, group, acid, say in ROWS:
        ink = RIGHT if k < 7 else WRONG
        c.circle((X(k), y), 0.13, fill=ink, color="white", width=0.8)
        c.label((X(k) + (0.1 if k > 15 else -0.1 if k == 14 else 0), y + 0.62), group, pos="center", color=ink)
        c.label((X(k) + (0.12 if k > 15 else -0.22 if k == 14 else 0), y - 0.55), acid, pos="center")
        c.label((X(k) + (0.12 if k > 15 else -0.22 if k == 14 else 0), y - 1.05), say, pos="center")
    c.path([(X(14) - 0.1, y + 1.0), (X(14) - 0.1, y + 1.45), (X(0), y + 1.45), (X(0), y + 1.0)], color="ink", width=1.0, arrow="->")
    words(c, (X(0) + X(14)) / 2, y + 1.75, "one proton on the OH: 14 powers of ten")
    words(c, X(-8), 0.55, "leaves well", RIGHT, "right")
    words(c, X(18), 0.55, "leaves badly", WRONG, "left")
    words(c, X(5), 0.55, r"$\mathrm{p}K_\mathrm{a}$ of the acid", "mutedtext")
