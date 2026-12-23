"""S14, Chapter 11, fig:gia-why-no-sio2-molecule. Two double bonds against four single ones, for carbon and for silicon."""

from _s14_11 import GIANT, LONE, MOLECULAR, STRUT, page, tint

from chb.figlib import FULL, figure

ROWS = (("O=C=O", "two double bonds", 2 * 8.34, MOLECULAR, "for carbon the molecule wins"), ("C in a net", "four single bonds", 4 * 3.39, GIANT, ""),
        ("O=Si=O", "two double bonds", 13.0, MOLECULAR, "for silicon the net wins"), ("Si in quartz", "four single bonds", 4 * 4.83, GIANT, ""))
assert [round(r[2], 1) for r in ROWS] == [16.7, 13.6, 13.0, 19.3]


@figure("s14-11-why-no-sio2-molecule", size=(FULL, 2.3), kind="graph",
        alt="Four bars of energy in eV for one atom with its bonds. Carbon: the molecule with two double bonds 16.7, four single bonds 13.6. "
            "Silicon: the molecule with two double bonds 13.0, four single bonds in quartz 19.3.")
def why_no_molecule(c):
    page(c, FULL, 2.3)
    x0, k = 4.9, 0.36
    for (name, kind, e, colour, words), y in zip(ROWS, (4.7, 4.0, 2.2, 1.5), strict=True):
        best = (e > 16)
        c.polygon([(x0, y - 0.26), (x0 + k * e, y - 0.26), (x0 + k * e, y + 0.26), (x0, y + 0.26)], fill=colour if best else tint(colour, 0.72), color=colour, width=0.9)
        c.text((x0 - 0.15, y), STRUT + name, pos="left")
        c.text((x0 + 0.15, y), STRUT + kind, pos="right", color="white" if best else "ink", size="footnotesize")
        c.text((x0 + k * e + 0.1, y), STRUT + f"{e:.1f} eV", pos="right", color=LONE if best else "ink")
        if words:
            c.text((x0, y + 0.62), STRUT + words, pos="right", color="mutedtext", gap=0)
    c.segment((x0, 1.0), (x0, 5.2), color="muted", width=1.0)
    c.text((x0, 0.6), STRUT + "energy to pull the atoms apart, for one atom C or Si", pos="right", gap=0, size="footnotesize")
