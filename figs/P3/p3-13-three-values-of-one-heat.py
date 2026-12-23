"""P3, Chapter 13, fig:sqz-three-values-of-one-heat. The heat of formation of ammonia from three sources."""

from _p3_13 import HF, LEAF, ROSE, SKY, best, dot, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
FIT = round(HF + best(), 2)
assert FIT == -45.55 and round(HF, 2) == -45.90


@figure("p3-13-three-values-of-one-heat", size=(FULL, 2.1), kind="graph",
        alt="A line of the heat of formation in kilojoules per mole from minus 46.5 to minus 45.3. CODATA stands at minus "
            "45.94 with a bar of 0.35 to each side, the JANAF tables at minus 45.90, and the fit to the yields of 1923 at "
            "minus 45.55, close to the end of the bar.")
def three_values_of_one_heat(c):
    page(c, FULL, 2.1)
    def at(v):
        return 4.4 + 7.0 * (v + 46.5)


    c.segment((at(-46.45), 1.35), (at(-45.35), 1.35), width=1.0)
    for k in range(6):
        v = -46.4 + 0.2 * k
        c.segment((at(v), 1.25), (at(v), 1.45), width=0.9)
        words(c, (at(v), 1.25), f"−{-v:.1f}", pos="below", gap=2)
    words(c, (4.2, 0.95), "kJ/mol", pos="left", color="mutedtext", gap=2)
    for y, name, v, bar, colour in ((4.3, "CODATA", -45.94, 0.35, SKY), (3.3, "JANAF tables", -45.90, 0, LEAF), (2.3, "ammonia of 1923", FIT, 0, ROSE)):
        words(c, (4.2, y), name, pos="left", color=colour, gap=2)
        if bar:
            c.path([(at(v - bar), 1.35), (at(v + bar), 1.35), (at(v + bar), y), (at(v - bar), y)], closed=True, fill=tint(colour, 0.88), color=None)
            c.segment((at(v - bar), y), (at(v + bar), y), color=colour, width=1.6)
            for q in (v - bar, v + bar):
                c.segment((at(q), y - 0.16), (at(q), y + 0.16), color=colour, width=1.6)
        dot(c, (at(v), y), colour, r=0.12)
        words(c, (at(v), y), f"−{-v:.2f}" + (" ± 0.35" if bar else ""), pos="above", color=colour, gap=4)
