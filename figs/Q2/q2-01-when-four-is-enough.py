"""Q2, Chapter 1, fig:pln-four. One band of 4 kJ/mol around two gaps."""
from _q2_01 import BAD, FULL, GOOD, INK, STRUT, bar, figure, page


@figure("q2-01-when-four-is-enough", size=(FULL, 2.3), kind="graph",
        alt="Two number lines with the same scale from minus 10 to 60 kilojoules per mole and a line at zero. On the upper one a green band from 46 to 54 around the gap 50, far from zero. "
            "On the lower one a red band from minus 3.5 to 4.5 around the gap 0.5, with zero inside.")
def four(c):
    page(c, FULL, 2.3)
    def X(v):
        return 2.0 + (v + 10) * 11.0 / 70
    for y, gap, colour, name, words in ((4.0, 50, GOOD, "ether − ethanol", "the sign is certain"), (1.75, 0.5, BAD, "bent − straight", "the sign is open")):
        c.segment((X(-10), y), (X(60), y), color="ink", width=1.0)
        bar(c, X(gap - 4), y - 0.28, X(gap + 4), y + 0.28, colour, k=0.65)
        c.segment((X(gap), y - 0.36), (X(gap), y + 0.36), color=colour, width=2.2)
        c.text((0.15, y + 0.75), STRUT + name, pos="right", gap=0)
        c.text((X(6), y + 0.72) if gap < 10 else (X(58), y + 0.72), STRUT + f"{gap} ± 4: {words}", color=colour, pos="right" if gap < 10 else "left", gap=0)
    c.segment((X(0), 1.1), (X(0), 5.35), color=INK, width=1.0, dash="dashed")
    for v in range(-10, 61, 10):
        c.segment((X(v), 1.75 - 0.08), (X(v), 1.75 + 0.08), color="ink", width=0.8)
        c.segment((X(v), 4.0 - 0.08), (X(v), 4.0 + 0.08), color="ink", width=0.8)
        c.text((X(v), 0.95), STRUT + str(v).replace("-", "−"))
    c.text((X(25), 0.4), STRUT + "gap in kJ/mol", color="muted")
