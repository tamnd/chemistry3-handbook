"""A2, Chapter 7, fig:shi-lab-moves. The moves of the hydrogens in the two tables of the section, from the first solvent to the second."""

from _a2_07 import ALIEN, FULL, PROTON, STRUT, WIDE, Sheet, figure, page

CARBON = ((9.81, 9.77), (7.04, 6.96), (3.92, 3.84), (6.95, 6.87), (3.91, 3.83), (2.56, 2.50), (7.24, 7.24), (3.94, 3.83), (2.57, 2.53),
          (6.61, 6.59), (6.55, 6.37), (3.85, 3.75), (0.91, 0.82), (9.79, 9.60), (7.76, 7.79), (6.93, 6.90), (9.81, 9.81), (7.15, 7.23), (3.95, 3.91))
OXYGEN = (6.00, 8.22)


@figure("a2-07-lab-moves", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="An axis of moves from plus 2.5 at the left to minus 0.5 ppm at the right. Nineteen dots for hydrogens on carbon lie piled up between minus 0.19 and plus "
            "0.08. One ring for the hydrogen on oxygen stands far to the left at plus 2.22.")
def lab_moves(c):
    page(c, FULL, 2.0)
    s = Sheet(c, (0.6, WIDE - 0.6, 1.1, 4.9), 2.5, -0.5, "proton", (-0.5, 0, 0.5, 1, 1.5, 2, 2.5), "move in ppm, with the larger shift on the left",
              mark=False)
    moves = sorted(round(b - a, 2) for a, b in CARBON)
    assert len(moves) == 19 and moves[:2] == [-0.19, -0.18] and moves[-1] == 0.08
    c.segment((s.x(0), 1.1), (s.x(0), 4.6), color="muted", width=0.7, dash="dashed")
    pile = {}
    for m in moves:
        k = round(m / 0.045)
        n = pile[k] = pile.get(k, 0) + 1
        c.circle((s.x(0.045 * k), 1.0 + 0.27 * n), 0.085, color=PROTON, fill=PROTON)
    c.circle((s.x(round(OXYGEN[1] - OXYGEN[0], 2)), 1.27), 0.11, color=ALIEN, fill="white", width=1.8)
    c.text((s.x(2.22), 1.75), STRUT + "OH  +2.22", color=ALIEN)
    c.text((s.x(0.2), 3.4), STRUT + "19 places of H on carbon", color=PROTON, pos="left", gap=0)
