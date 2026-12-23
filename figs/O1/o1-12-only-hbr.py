"""O1, Chapter 12, fig:rad-only-hbr. The two turning steps of HCl, HBr and HI on ethene."""

from _o1_12 import CENTRE, IN, WRONG, page, table, tint, words

from chb.figlib import FULL, figure

H = 2.7
ROWS = [(r["partner"], float(r["first_step_kj"]), float(r["second_step_kj"])) for r in table("halogen-heats", "additions")]
NAME = {"hydrogen chloride": "HCl", "hydrogen bromide": "HBr", "hydrogen iodide": "HI"}


@figure("o1-12-only-hbr", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars for the two turning steps with ethene, in kilojoules per mole. Hydrogen chloride: minus 78 and plus 9. Hydrogen bromide: minus 21 and "
            "minus 57. Hydrogen iodide: plus 39 and minus 125. Only for hydrogen bromide both bars go down.")
def only_hbr(c):
    page(c, FULL, H)
    zero, k = 4.55, 0.029
    c.segment((1.6, zero), (12.9, zero), color="ink", width=0.9)
    words(c, 1.4, zero, "0", pos="left")
    for i, (name, a, b) in enumerate(ROWS):
        x = 3.4 + 3.8 * i
        words(c, x, 6.35, "$\\mathrm{%s}$" % NAME[name], CENTRE if name == "hydrogen bromide" else "ink")
        for dx, v, colour, t in ((-0.7, a, IN, "1"), (0.7, b, "#64748B", "2")):
            up = v > 0
            c.polygon([(x + dx - 0.55, zero), (x + dx + 0.55, zero), (x + dx + 0.55, zero + k * v), (x + dx - 0.55, zero + k * v)],
                      fill=tint(WRONG, 0.35) if up else tint(colour, 0.6), color="ink", width=0.7)
            words(c, x + dx, zero + k * v + (0.27 if up else -0.27), ("$+%.0f$" if up else "$%.0f$") % v, WRONG if up else "ink")
            words(c, x + dx, zero + (-0.27 if up else 0.27), t, "mutedtext")
    words(c, 1.6, 0.3, "1: the halogen atom joins ethene.   2: the radical takes H from HX.   In kJ/mol.", pos="right")
