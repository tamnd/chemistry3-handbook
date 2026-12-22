"""P1, Chapter 8, fig:pul-trend-explorer. Five properties along the third row: the still picture."""

from _p1_08 import LEFT, PUSH
from _p1_08_chi import FIVE, ROW3

from chb.figlib import FULL, figure, tint

RISES = (False, True, True, True, True)      # the rule for a row: the radius falls, the four others rise


def against(values, rises):
    """The steps that go against the rule: the places of the second element of each."""
    return [i for i in range(1, len(values)) if None not in values[i - 1:i + 1] and (values[i] < values[i - 1]) == rises]


@figure("p1-08-trend-explorer", size=(FULL, 3.6), kind="graph",
        alt="Five rows of columns for the elements sodium to argon: covalent radius, effective charge by the rules of Slater, "
            "first ionization energy, electron affinity and electronegativity. The columns that go against the rule are in "
            "brown: argon in the radius, aluminium and sulfur in the ionization energy, magnesium, phosphorus and argon in the "
            "electron affinity, and none in the two others.")
def explorer(c):
    marks = [[ROW3[i] for i in against(v, r)] for (_, _, v, _), r in zip(FIVE, RISES, strict=True)]
    assert marks == [["Ar"], [], ["Al", "S"], ["Mg", "P", "Ar"], []]
    for k, (name, unit, values, digits) in enumerate(FIVE):
        y, top = -1.42 * k, max(v for v in values if v)
        if name == "radius":
            c.text((0.0, y + 0.4), "radius (pm)", pos="right")
        else:
            c.label((0.0, y + 0.4), name + (rf"\ (\mathrm{{{unit}}})" if unit else ""), pos="right")
        for i, v in enumerate(values):
            x = 2.6 + 1.2 * i
            if v is None:
                c.text((x, y + 0.25), "no value", pos="center", color="muted", size="footnotesize")
                continue
            h, colour = 0.88 * v / top, PUSH if ROW3[i] in marks[k] else LEFT
            if v:
                c.polygon([(x - 0.4, y), (x + 0.4, y), (x + 0.4, y + h), (x - 0.4, y + h)], fill=tint(colour, 0.35), color=colour, width=0.6)
            c.label((x, y + h), f"{v:.{digits}f}" if v else r"\mathrm{none}", pos="above", gap=1.5, size="footnotesize", tick=True,
                    **({} if v or colour == LEFT else {"color": PUSH}))
        c.segment((2.0, y), (11.6, y), width=0.6)
    for i, s in enumerate(ROW3):
        c.label((2.6 + 1.2 * i, -1.42 * 4), rf"\mathrm{{{s}}}", pos="below", gap=3)
