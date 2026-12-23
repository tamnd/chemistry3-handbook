"""P4, Chapter 10, fig:whl-account. The heights of one turn, from the table of heats of formation at 25 °C (cox1989)."""

import math

from _p4_10 import FORWARD, HIDDEN, WIDE, np, page

from chb.figlib import figure

BR, H, BR2, HBR = 111.87, 218.00, 30.91, -36.29        # kJ/mol
UP, DOWN = HBR + H - BR, HBR + BR - H - BR2
assert (round(UP, 1), round(DOWN, 1), round(UP + DOWN, 1)) == (69.8, -173.3, -103.5)
LEVELS = (0.0, UP, UP + DOWN)
TOPS = (78.3, 74.0)                                    # the second one is drawn by hand


@figure("p4-10-account-of-one-turn", size=(WIDE, 2.9), kind="energy-profile",
        alt="Three levels of energy in kJ/mol. The start with a bromine atom, hydrogen and bromine is at 0. After the first step, with hydrogen "
            "bromide, a hydrogen atom and bromine, it is 69.8 higher, behind a small hill. After the second step, with two hydrogen bromide and "
            "a bromine atom, it is at minus 103.5. That is a fall of 173.3.")
def account(c):
    page(c, WIDE, 2.9)
    y = lambda e: 3.55 + 0.0235 * e                                            # noqa: E731
    xs = ((0.9, 3.0), (4.4, 6.5), (7.9, 10.0))
    for i in range(2):
        a, b = xs[i][1], xs[i + 1][0]
        top = TOPS[i]
        s = np.linspace(0, 1, 40)
        m = 0.72 if i == 0 else 0.2
        e = [LEVELS[i] + (top - LEVELS[i]) * math.sin(math.pi / 2 * t / m) ** 2 if t < m else
             LEVELS[i + 1] + (top - LEVELS[i + 1]) * math.cos(math.pi / 2 * (t - m) / (1 - m)) ** 2 for t in s]
        c.path([(a + (b - a) * t, y(v)) for t, v in zip(s, e, strict=True)], color=HIDDEN, width=1.2, dash="dashed")
    for (a, b), e, first, second in zip(xs, LEVELS, ("\\mathrm{Br + H_2}", "\\mathrm{HBr + H}", "\\mathrm{2\\,HBr}"),
                                        ("\\mathrm{+\\,Br_2}", "\\mathrm{+\\,Br_2}", "\\mathrm{+\\,Br}"), strict=True):
        c.segment((a, y(e)), (b, y(e)), color=FORWARD, width=2.6)
        c.label(((a + b) / 2, y(e) - 0.35), first, pos="center")
        c.label(((a + b) / 2, y(e) - 0.8), second, pos="center")
    for x, a, b, words, pos in ((1.95, 0, UP, "+69.8", "left"), (8.95, UP, UP + DOWN, "-173.3", "right")):
        c.helper((x - (0.25 if a else 0.0), y(UP)), ((4.4, y(UP)) if not a else (6.5, y(UP))))
        c.arrow((x, y(a) + (0.06 if not a else 0)), (x, y(b) + (0.08 if a else 0)), width=1.2)
        c.label((x, y((a + b) / 2)), words, pos=pos, gap=4)
    c.text((5.4, 6.85), "energy in kJ/mol", pos="center", color="muted")
