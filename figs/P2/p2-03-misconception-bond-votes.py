"""P2, Chapter 3, fig:hea-bond-votes. The numbers of the methane flame with the wrong rule and with the right one, to scale."""

from _p2_03 import HEAT_IN, HEAT_OUT, step
from _p2_03_atoms import DOWN, UP

from chb.figlib import FULL, figure

UNIT = 1000.0            # kJ/mol for one centimetre of the drawing


@figure("p2-03-misconception-bond-votes", size=(FULL, 3.1), panels=2, kind="energy-profile",
        alt="Two ladders with the numbers of the methane flame. Left, the wrong rule: down by 2660 when the old bonds break, up by "
            "3462 when the new ones form, so the end is 802 above the start and the flame would be cold. Right, the measured "
            "rule: up by 2660, down by 3462, and the end is 802 below the start.")
def bond_votes(left, right):
    for c, s, title in ((left, -1, "breaking pays: false"), (right, 1, "breaking costs: measured")):
        # The start lies high in the wrong ladder and low in the right one, so that both fill the same frame.
        start = 1.86 if s < 0 else 0.0
        turn, end = start + s * UP / UNIT, start + s * (UP - DOWN) / UNIT
        c.view(-0.1, 7.0, -1.5, 4.0)
        c.text((3.0, 3.75), title, pos="center")
        step(c, 0, 1.7, start)
        c.text((0.85, start), "fuel, oxygen", pos="above" if s < 0 else "below", gap=3, size="footnotesize")
        step(c, 1.1, 4.9, turn)
        c.text((3.0, turn), "single atoms", pos="below" if s < 0 else "above", gap=3, size="footnotesize")
        step(c, 4.3, 6.1, end)
        c.text((5.2, end), "new molecules", pos="above" if s < 0 else "below", gap=3, size="footnotesize")
        up, down = ("+", HEAT_IN), ("-", HEAT_OUT)
        (a, ca), (b, cb) = (up, down) if s > 0 else (down, up)
        c.arrow((1.4, start), (1.4, turn), color=ca, width=1.8)
        c.label((1.5, (start + turn) / 2), f"{a}{UP:.0f}", pos="right", color=ca, gap=1)
        c.arrow((4.6, turn), (4.6, end), color=cb, width=1.8)
        c.label((4.5, (start + turn) / 2), f"{b}{DOWN:.0f}", pos="left", color=cb, gap=1)
        c.helper((1.7, start), (6.1, start))
        c.label((6.1, (start + end) / 2), f"{'+' if s < 0 else '-'}{DOWN - UP:.0f}", pos="right", color=cb, gap=2)
