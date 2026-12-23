"""O1, Chapter 1, fig:car-two-butanes. The heats of burning of butane and 2-methylpropane (NIST Chemistry WebBook, Pittam and Pilcher)."""

from _o1_01 import CENTRE, OUT, STRUT, page, read, skeleton

from chb.figlib import FULL, figure

CHAIN, BRANCH = 2877.5, 2869.0                    # kJ/mol, gas, to liquid water


@figure("o1-01-heat-of-two-butanes", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two levels at the top and one at the bottom. Butane lies 8.5 kilojoules for one mole higher than 2-methylpropane. From butane an arrow with 2877.5 goes down, "
            "from 2-methylpropane one with 2869.0. Both end at the same level, 4 CO2 and 5 H2O.")
def two_butanes(c):
    page(c, FULL, 2.6)
    low, k = 1.0, 4.0 / 2869.0
    a, b = low + k * BRANCH + 60 * k * (CHAIN - BRANCH), low + k * BRANCH
    assert round(CHAIN - BRANCH, 1) == 8.5 and round(100 * (CHAIN - BRANCH) / CHAIN, 1) == 0.3
    c.segment((0.6, low), (10.4, low), width=1.8)
    c.text((5.6, 0.5), r"$\mathrm{4\,CO_2 + 5\,H_2O}$")
    for x, y, name, colour, heat in ((2.1, a, "butane", OUT, CHAIN), (7.4, b, "2-methylpropane", CENTRE, BRANCH)):
        c.segment((x - 1.8, y), (x + 1.8, y), color=colour, width=1.8)
        c.arrow((x, y - 0.05), (x, low + 0.06), color=colour, width=1.4)
        c.text((x + 0.2, 2.75), STRUT + f"{heat} kJ/mol", pos="right", gap=0, color=colour)
        c.text((x - 0.95, y + 0.28), STRUT + name, color=colour)
        skeleton(c, read(name), (x + 1.15, y + 0.42), 0.42)
    c.segment((3.9, a), (10.7, a), color="muted", width=0.7, dash="dashed")
    c.segment((9.2, b), (10.7, b), color="muted", width=0.7, dash="dashed")
    c.arrow((10.55, b + 0.02), (10.55, a - 0.02), color="ink", width=1.1, both=True)
    c.text((10.75, (a + b) / 2 + 0.05), STRUT + "8.5 kJ/mol", pos="right", gap=0)
    c.text((10.75, b - 0.55), STRUT + "drawn 60 times", pos="right", gap=0, color="mutedtext", size="footnotesize")
    c.text((10.75, b - 0.95), STRUT + "too large", pos="right", gap=0, color="mutedtext", size="footnotesize")
