"""A1, Chapter 2, fig:sep-salt-stays. The salt in the film after one wash with 60 mL, and after each of three washes with 20 mL."""

from _a1_02 import ANALYTE, STRUT, TITRANT, W, brine, cup, funnel, go, lines, page

from chb.figlib import FULL, figure

H = 2.95
R, SALT = 6, 5.00
A = R / 60
B = [R / 20, R / 20 * R / 26, R / 20 * (R / 26) ** 2]
assert [round(100 * b, 1) for b in B] == [30.0, 6.9, 1.6] and [round(SALT * b, 2) for b in B] == [1.50, 0.35, 0.08]


@figure("a1-02-salt-stays-in-the-gaps", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left, plan A: one funnel with sand after 60 millilitres; its film is light blue and holds 0.50 grams of salt. Right, plan B: three funnels after 20, 40 and 60 millilitres. "
            "The film gets paler: 1.50, 0.35 and 0.08 grams of salt.")
def gaps(c):
    page(c, FULL, H)
    s = W / 4
    c.segment((s + 0.05, 0.75), (s + 0.05, 7.2), color="light", width=1.0)
    c.text((s / 2, 7.0), STRUT + "\\textbf{Plan A}", color=TITRANT)
    c.text((2.5 * s, 7.0), STRUT + "\\textbf{Plan B}", color=ANALYTE)
    for i, (share, name) in enumerate(((A, "1 $\\times$ 60 mL"), (B[0], "first 20 mL"), (B[1], "second 20 mL"), (B[2], "third 20 mL"))):
        x = (i + 0.5) * s + (0.05 if i else 0)
        c.text((x, 6.45), STRUT + name)
        funnel(c, x, 4.0, h=1.95, half=1.3, sand=0.8, film=min(1.0, share / B[0]), seed=6 + i, r=0.1)
        cup(c, x, 2.05, w=1.6, h=1.05, level=0.75 if i == 0 else 0.3, colour=brine((1, 1, 0.45, 0.1)[i]))
        lines(c, x, 1.2, ("left in the sand:", f"\\textbf{{{SALT * share:.2f} g}}, {100 * share:.1f} \\%"), color=TITRANT if i == 0 else ANALYTE)
        if i in (1, 2):
            go(c, (x + 1.35, 4.9), (x + s - 1.35, 4.9), width=1.2)
    c.text((W / 2, 0.3), STRUT + "5.00 g of salt at the start, 6 mL in the film each time", color="mutedtext")
