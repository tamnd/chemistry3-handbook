"""P2, Chapter 6, fig:fas-rare-meetings. Of five billion meetings a second, only nine have the energy."""

import math

from _p2_06 import IODINE, MARK, R, ZERO_C

from chb.figlib import WIDE, figure

NA, KB, BAR, DIAMETER, MASS = 6.02214076e23, 1.380649e-23, 1e5, 0.45e-9, 0.10801     # the diameter is assumed
Z = 5e9                                                # meetings of one molecule in one second, rounded
EA_50 = 50.0                                           # kJ/mol


def meetings(t):
    """The meetings of one N2O5 molecule with others in one second, at 1 bar."""
    speed = math.sqrt(8 * KB * t / (math.pi * MASS / NA))
    return math.sqrt(2) * math.pi * DIAMETER ** 2 * speed * BAR / (KB * t)


def enough(celsius):
    """How many of the Z meetings have 50 kJ/mol or more along the line of centres."""
    return Z * math.exp(-EA_50 / (R * (ZERO_C + celsius)))


assert abs(meetings(298.15) / Z - 1) < 0.1 and round(enough(25)) == 9 and round(enough(35)) == 17


@figure("p2-06-rare-meetings", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Three points on a log axis from 1 to ten billion, where each mark is 1000 times the one before. All meetings of one molecule in one second: 5 billion. "
            "Those with 50 kJ/mol or more: 9 at 25 degrees Celsius and 17 at 35 degrees.")
def rare_meetings(c):
    c.view(0, 10.6, 0, 6.6)
    ticks = (0, 3, 6, 9)
    c.path([(0, 0), (10.2, 0)], width=0.5)
    for k in ticks:
        c.tick((k, 0), (0, 1), 5, width=0.5)
        c.label((k, 0), f"10^{{{k}}}" if k else "1", pos="below", tick=True)
    for y, value, colour, words, number in (
            (4.6, Z, IODINE, "all meetings of one molecule in one second", r"5 \times 10^9"),
            (2.7, enough(25), MARK, "those with 50 kJ/mol or more, at 25 °C", "9"),
            (0.8, enough(35), MARK, "the same at 35 °C", "17")):
        x = math.log10(value)
        c.path([(0, y), (10.2, y)], color="light", width=0.5)
        c.point((x, y), color=colour, r=3.2)
        c.text((0, y + 0.95), words, pos="right", gap=0, color=colour)
        c.label((x, y), rf"\mathbf{{{number}}}" if number.isdigit() else number, pos="right", gap=6)
    c.text((10.2, -1.75), "each mark is 1000 times the one before", pos="left", gap=0, color="muted")
