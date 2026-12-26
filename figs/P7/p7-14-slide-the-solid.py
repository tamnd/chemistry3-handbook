"""P7, Chapter 14, fig:abs-slide-the-solid. Silicon in three positions beside the two couples of water."""

from _p7 import STRUT, page
from _p7_14 import COUPLES, level, rung, say, solid

from chb.figlib import FULL, figure

EMPTY, GAP, STEP = -4.05, 1.12, 0.6             # eV [wikipediaworkfunction2026, wikipediasilicon2026]; the step is our choice
H, O2 = level(COUPLES["H"]), level(COUPLES["O2"])
COLUMNS = ((0.0, "as in empty space"), (STEP, "0.6 V up"), (-STEP, "0.6 V down"))
CAN = [(EMPTY + s > H, EMPTY - GAP + s < O2) for s, _ in COLUMNS]
assert CAN == [(True, False), (True, False), (False, True)] and GAP < H - O2


@figure("p7-14-slide-the-solid", size=(FULL, 3.35), kind="graph",
        alt="Silicon three times beside two lines, hydrogen at -4.44 and oxygen with water at -5.67 electronvolts. As in empty space: edges -4.05 and -5.17, hydrogen yes, oxygen no. "
            "Moved up by 0.6: -3.45 and -4.57, hydrogen yes, oxygen no. Moved down by 0.6: -4.65 and -5.77, hydrogen no, oxygen yes.")
def slide(c):
    page(c, FULL, 3.35)

    def y(e):
        return 7.0 + 1.45 * (e + 2.9)

    c.arrow((1.3, y(-6.65)), (1.3, y(-2.85)), width=0.9)
    for e in (-6, -5, -4, -3):
        c.segment((1.2, y(e)), (1.3, y(e)), width=0.7)
        say(c, (1.2, y(e)), f"−{-e}", pos="left", gap=2)
    say(c, (0.75, 7.45), "eV", gap=0)
    for k, ((s, title), (hydrogen, oxygen)) in enumerate(zip(COLUMNS, CAN, strict=True)):
        x = 2.2 + 3.1 * k
        a, b = EMPTY + s, EMPTY - GAP + s
        solid(c, x, x + 1.5, y(-6.6), y(-2.95), y(a), y(b))
        c.text((x + 0.75, 7.45), STRUT + r"\textbf{" + title + "}")
        say(c, (x + 0.75, y(a) - 0.26), f"−{-a:.2f}", pos="center", gap=0)
        say(c, (x + 0.75, y(b) - 0.26), f"−{-b:.2f}", pos="center", gap=0)
        c.text((x + 0.75, 1.1), STRUT + "hydrogen: " + ("yes" if hydrogen else "no"))
        c.text((x + 0.75, 0.62), STRUT + "oxygen: " + ("yes" if oxygen else "no"))
        for e in (H, O2):
            for p, q in ((x - 0.5, x), (x + 1.5, x + 2.1)):
                rung(c, p, q, y(e), color="accent", width=1.2)
            c.segment((x, y(e)), (x + 1.5, y(e)), color="accent", width=0.7, dash="dashed")
    say(c, (10.6, y(H) + 0.2), r"$\mathrm{H^+}$, $\mathrm{H_2}$", color="accent", gap=2)
    say(c, (10.6, y(H) - 0.25), "−4.44", color="accent", gap=2)
    say(c, (10.6, y(O2) + 0.2), r"$\mathrm{O_2}$, $\mathrm{H_2O}$", color="accent", gap=2)
    say(c, (10.6, y(O2) - 0.25), "−5.67", color="accent", gap=2)
