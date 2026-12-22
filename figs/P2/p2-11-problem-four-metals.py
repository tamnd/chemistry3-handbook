"""P2, Chapter 11, fig:ele-problem-four-metals. Which strip gets a coat in which solution? The names are hidden."""

from _p2_11 import glass, liquid, plate

from chb.figlib import WIDE, figure

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode

ORDER = "RPSQ"                                                               # from the best giver to the worst
SHADE = dict(P="#B9C0C6", Q="#D7B45A", R="#7F8C97", S="#5E6A73")
COATS = {(x, y) for i, x in enumerate(ORDER) for y in ORDER[i + 1:]}         # strip x, ions y
assert len(COATS) == 6 and ("P", "S") in COATS and ("Q", "S") not in COATS


@figure("p2-11-problem-four-metals", size=(WIDE, 3.3), kind="drawing",
        alt="A grid of sixteen glasses. The rows are strips of the metals P, Q, R and S, the columns are solutions of the ions of the "
            "same four metals. Coats grow on P in the solutions of Q and S, on R in those of P, Q and S, and on S in that of Q. "
            "Strip Q never gets a coat.")
def four_metals(c):
    for j, ion in enumerate("PQRS"):
        c.text((j * 2.6 + 0.8, 1.95), f"ions of {ion}")
    for i, metal in enumerate("PQRS"):
        y = -i * 1.95
        c.text((-0.45, y + 0.6), f"strip {metal}", pos="left", gap=0)
        for j, ion in enumerate("PQRS"):
            x = j * 2.6
            liquid(c, x, y, x + 1.6, y + 0.95, "#8895A1", 0.88)
            glass(c, x, y, x + 1.6, y + 1.25)
            plate(c, x + 0.62, y + 0.12, x + 0.98, y + 1.5, SHADE[metal])
            if (metal, ion) in COATS:
                for k in range(5):
                    for side in (0.55, 1.05):
                        c.circle((x + side, y + 0.2 + 0.16 * k), 0.1, color=None, fill="#2B2F33")
