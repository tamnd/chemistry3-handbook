"""S14, Chapter 8, fig:met-alloy-is-a-mixture. Three layers of bronze with 48 atoms each, and a layer of a salt."""

from _s14_08 import COPPER, STRUT, TIN, ball, ion, packed, page

from chb.figlib import FULL, figure

D, ROWS, COLS = 0.355, 6, 8
TINS = ((19,), (10, 28, 37), (3, 12, 22, 25, 38, 47))


@figure("s14-08-alloy-is-a-mixture", size=(FULL, 1.6), kind="particles",
        alt="Four layers of 48 particles. The first three are brown copper atoms with one, three and six larger grey tin atoms at places without an order. The fourth has red plus "
            "ions and blue minus ions that take turns, 24 of each.")
def alloy_is_a_mixture(c):
    page(c, FULL, 1.6)
    for k in range(3):
        at = packed(0.28 + 3.35 * k, 1.35, ROWS, COLS, D)
        for m, p in enumerate(at):
            tin = m in TINS[k]
            ball(c, p, D / 2.2 * (1.2 if tin else 1.0), TIN if tin else COPPER, width=0.6)
        n = len(TINS[k])
        c.text((0.28 + 3.35 * k + 3.75 * D, 0.42), STRUT + f"{n} tin, {48 - n} copper")
    for i in range(ROWS):
        for j in range(COLS):
            plus = (i + j) % 2 == 0
            ion(c, 10.52 + 0.365 * j, 1.35 + 0.365 * i, plus, 0.135 if plus else 0.2)
    c.text((10.52 + 3.5 * 0.365, 0.42), STRUT + "salt: 24 and 24")
