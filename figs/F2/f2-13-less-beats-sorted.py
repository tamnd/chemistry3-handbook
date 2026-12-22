"""F2, Chapter 13, fig:was-less. Four ways to rinse three flasks: how much acetone each sends to the waste bottle, and what stays in the flask."""

from _f2_13 import GOOD, SOLVENT, tint, words

from chb.figlib import FULL, figure

R = 0.5                                      # mL that stay in a flask


def chain(n, v):
    """Share of the dirt left in flask n when the second rinse of each flask is the first one of the next. Flasks count from 1."""
    q = 0.0
    for _ in range(n):
        q = (R + v * q) / (R + v) * R / (R + v)
    return q


WAYS = [(["once with 20 mL"], 60, 100 * R / (R + 20)), (["twice with 5 mL"], 30, 100 * (R / (R + 5)) ** 2), (["twice with 5 mL, and the", "second goes on to the next"], 20, 100 * chain(3, 5)),
        (["brush, soap and water"], 0, None)]


@figure("f2-13-less-beats-sorted", size=(FULL, 2.55), kind="graph",
        alt="Bars for four ways to rinse three flasks. Once with 20 millilitres each: 60 millilitres of waste, 2.4 percent of the dirt stay. Twice with 5 millilitres each: 30 "
            "millilitres, 0.8 percent stay. Twice with 5 millilitres, and the second rinse goes on to the next flask: 20 millilitres, at most 0.9 percent stay. Brush, soap and "
            "water: no acetone at all.")
def less(c):
    c.view(0, 13.4, 0, 5.67)
    x0, unit = 4.75, 0.088
    words(c, x0, 5.4, "acetone for the waste bottle", pos="right")
    words(c, 11.75, 5.4, "dirt that stays")
    for i, (name, ml, rest) in enumerate(WAYS):
        y = 4.35 - 1.12 * i
        words(c, 4.5, y + 0.18 * (len(name) - 1), name, pos="left")
        if ml:
            c.polygon([(x0, y - 0.34), (x0 + unit * ml, y - 0.34), (x0 + unit * ml, y + 0.34), (x0, y + 0.34)], fill=tint(SOLVENT, 0.35), color=SOLVENT, width=0.8)
        c.text((x0 + unit * ml + 0.18, y), f"{ml} mL", pos="right", gap=0, size="footnotesize", color=SOLVENT if ml else GOOD)
        if rest is None:
            words(c, 11.75, y, "look at the glass", color=GOOD)
        else:
            c.text((11.75, y), rf"{rest:.1f} \%", gap=0, size="footnotesize")
    c.segment((x0, 0.45), (x0, 4.95), width=0.9)
