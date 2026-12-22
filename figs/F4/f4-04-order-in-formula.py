"""F4, Chapter 4, fig:cpx-orders. The same ion in two formulas and in one name."""

from _f4_complex import HUE
from _f4_tags import page

from chb.figlib import FULL, figure

COLOURS = "real"
NH3, CL = HUE["NH3"], HUE["Cl"]


@figure("f4-04-order-in-formula", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three lines for one ion. This book writes Co, Cl2, then (NH3)4 in the bracket. Many books write Co, (NH3)4, then "
            "Cl2. The name has tetraammine first, dichlorido second and cobalt(III) last. Lines join the same ligands.")
def order_in_formula(c):
    page(c, FULL, 2.0)
    rows = ((4.4, "in this book"), (2.55, "in many books"), (0.7, "the name"))
    for y, words in rows:
        c.text((0.1, y), r"\strut " + words, pos="right", gap=0, color="muted")
    at = {}
    for r, parts in enumerate(((("\\mathrm{[Co}", 5.0, "ink"), (r"\mathrm{Cl_2}", 6.0, CL), (r"\mathrm{(NH_3)_4}", 7.4, NH3), (r"\mathrm{]^+}", 8.5, "ink")),
                               (("\\mathrm{[Co}", 5.0, "ink"), (r"\mathrm{(NH_3)_4}", 6.3, NH3), (r"\mathrm{Cl_2}", 7.65, CL), (r"\mathrm{]^+}", 8.5, "ink")))):
        for words, x, hue in parts:
            c.label((x, rows[r][0]), words, pos="center", color=hue, size="large")
            at[r, hue] = x
    for words, x, hue in (("tetraammine", 5.6, NH3), ("dichlorido", 7.75, CL), ("cobalt(III)", 9.65, "ink")):
        c.text((x, rows[2][0]), r"\strut " + words, color=hue)
        at[2, hue] = x
    for hue in (NH3, CL):
        for r in (0, 1):
            c.segment((at[r, hue], rows[r][0] - 0.4), (at[r + 1, hue], rows[r + 1][0] + 0.4), color=hue, width=0.9)
