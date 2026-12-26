"""I2, Chapter 9, fig:hsb-cross. The first constants of iron(III), chromium(III) and mercury(II) with four halides."""

from _i2_09 import FIRST, HARD, SOFT, STRUT, halides, page, row

from chb.figlib import FULL, figure


@figure("i2-09-two-orders-cross", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph of log K1 for fluoride, chloride, bromide and iodide. The line of mercury(II) rises from 1.6 to 13.4. The lines of iron(III), from 6.0 to 1.5, and of "
            "chromium(III), from 5.2 to minus 4.7, fall. They cross the line of mercury between fluoride and chloride. Three marks of chromium are hollow.")
def cross(c):
    page(c, FULL, 2.75)
    at = halides(c, 1.0, 0.65, 8.4, 5.75, -6, 14.5)
    row(c, at, "Cr3+", "#64748B")
    row(c, at, "Fe3+", HARD, 1.8)
    row(c, at, "Hg2+", SOFT, 1.8)
    assert FIRST["Hg2+"]["F"] < FIRST["Fe3+"]["F"] and FIRST["Hg2+"]["Cl"] > FIRST["Fe3+"]["Cl"]
    for p, words, hue in ((at("I", 13.41), "mercury(II)", SOFT), (at("Cl", 1.48), "iron(III)", HARD), (at("I", -4.74), "chromium(III)", "#475569")):
        c.text((p[0] + 0.25, p[1]), STRUT + words, pos="right", gap=0, color=hue)
    up = [at("I", v)[1] for v in (5, 6)]
    c.arrow((10.2, up[0]), (10.2, up[1]), width=1.0)
    c.segment((10.0, up[0]), (10.4, up[0]), color="muted", width=0.7)
    c.segment((10.0, up[1]), (10.4, up[1]), color="muted", width=0.7)
    c.text((10.55, sum(up) / 2 + 0.2), STRUT + "one step up:", pos="right", gap=0)
    c.text((10.55, sum(up) / 2 - 0.22), STRUT + "ten times", pos="right", gap=0)
