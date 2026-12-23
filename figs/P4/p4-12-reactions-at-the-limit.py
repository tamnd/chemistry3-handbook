"""P4, Chapter 12, fig:cro-real. Twelve measured constants of three wild partners in water (buxton1988), and the limit."""

from _p4_12 import BACK, FORWARD, FULL, HIDDEN, KD, UNDER, frame, math, page, tens, tint

from chb.figlib import figure

DATA = (("electron", BACK, (("oxygen", 1.9e10), ("nitrate ion", 9.7e9), ("dinitrogen oxide", 9.1e9), ("chloroacetate ion", 1.0e9))),
        ("H atom", FORWARD, (("oxygen", 2.1e10), ("hexacyanoferrate(III) ion", 6.3e9), ("ethanol", 1.7e7))),
        ("OH radical", HIDDEN, (("thiocyanate ion", 1.1e10), ("benzoate ion", 5.9e9), ("formate ion", 3.2e9), ("ethanol", 1.9e9), ("hydrogencarbonate ion", 8.5e6))))
STEP = 0.43


@figure("p4-12-reactions-at-the-limit", size=(FULL, 3.1), kind="graph",
        alt="Twelve rows with one measured rate constant each, on an axis with powers of ten. Eight of them stand in a shaded band around the dashed line of "
            "the limit, two of these on the far side of the line at 2 times ten to the tenth. The hydrogen atom with ethanol and the hydroxyl radical with "
            "hydrogencarbonate stand far to the left, near ten to the seventh.")
def real(c):
    page(c, FULL, 3.1)
    f = frame(c, (6.5, 11), (0, 1), (6.95, 1.05, 12.9, 7.45))
    lg = math.log10
    c.polygon([f(lg(KD / 3), 0), f(lg(KD * 3), 0), f(lg(KD * 3), 1), f(lg(KD / 3), 1)], color=None, fill=tint(FORWARD, 0.88), layer=UNDER)
    x, xl = tens(7, 11)
    f.axes("k", "", r"L/(mol\,s)", "", xticks=x, xticklabels=xl, yticks=())
    c.segment(f(lg(KD), 0), f(lg(KD), 1), color=FORWARD, width=1.4, dash="dashed")
    c.text(tuple(f(lg(KD), 1)), "the limit", pos="above", gap=2, color=FORWARD)
    y, inside = 7.1, 0
    for name, colour, rows in DATA:
        c.text((0.0, y - STEP * (len(rows) - 1) / 2), name, pos="right", gap=0, color=colour)
        c.path([(1.95, y + 0.15), (1.8, y + 0.15), (1.8, y - STEP * (len(rows) - 1) - 0.15), (1.95, y - STEP * (len(rows) - 1) - 0.15)], color=colour, width=0.9)
        for who, k in rows:
            c.text((2.05, y), "with " + who, pos="right", gap=0, size="footnotesize")
            c.segment((7.0, y), (f(lg(k), 0)[0], y), color="light", width=0.7)
            c.point((f(lg(k), 0)[0], y), color=colour, r=2.7)
            inside += KD / 3 < k < 3 * KD
            y -= STEP
        y -= 0.26
    assert inside == 8 and sum(len(r) for *_, r in DATA) == 12 and y > 0.9
