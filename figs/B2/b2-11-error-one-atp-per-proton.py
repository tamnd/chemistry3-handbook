"""B2, Chapter 11, fig:mtc-error. A wrong bill and the true one."""

from _b2_11 import COST, PHOSPHATE, PRICE, PROTON, RIGHT, WRONG, Plot, atp, card, cross, page, proton, rect, say, tint
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-11-error-one-atp-per-proton", size=(FULL, H), kind="drawing",
        alt="Left, crossed out: one hydrogen ion falls, and one ATP comes out. Right, two bars on one axis: one hydrogen ion is worth 17.4 "
            "kilojoules per mole, and one ATP in the cell costs 50. Three hydrogen ions reach 52, as a dashed outline shows.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.2, 0.3, 5.9, 6.5)
    say(c, 3.05, 6.05, "one H⁺ gives one ATP", color=WRONG)
    proton(c, 3.05, 5.1, 0.24)
    c.arrow((3.05, 4.7), (3.05, 2.6), color=PROTON, width=2.2)
    atp(c, 3.05, 1.9, 0.42, "")
    say(c, 3.05, 1.1, "ATP")
    cross(c, 3.05, 3.4, 1.3, width=2.4)
    card(c, 6.3, 0.3, 13.35, 6.5)
    say(c, 9.8, 6.05, "what each one is worth, kJ/mol", color=RIGHT)
    p = Plot(c, (7.4, 1.25, 13.0, 5.4), (0, 3), (0, 60))
    p.axes((), range(0, 61, 20), "", "")
    for k, (v, t, ink) in enumerate(((PRICE, "one H⁺", PROTON), (3 * PRICE, "three H⁺", PROTON), (COST, "one ATP", PHOSPHATE))):
        x0, x1 = p.u(k + 0.2), p.u(k + 0.8)
        if k == 1:
            for j in range(3):
                c.polygon([(x0, p.v(j * PRICE)), (x1, p.v(j * PRICE)), (x1, p.v((j + 1) * PRICE)), (x0, p.v((j + 1) * PRICE))],
                          fill="white", color=ink, width=1.2, dash="dashed")
        else:
            rect(c, x0, p.v(0), x1, p.v(v), tint(ink, 0.6), ink, 1.2)
        say(c, (x0 + x1) / 2, p.v(v) + 0.25, ("17.4", "52", "50")[k])
        say(c, (x0 + x1) / 2, 0.85, t)
