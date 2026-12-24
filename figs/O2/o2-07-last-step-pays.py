"""O2, Chapter 7, fig:ald-pays. The Claisen condensation as a line of energy: only the last step is known and goes down far."""

from _o2_07 import CENTRE, FULL, figure, page, say, smooth

H = 2.4


@figure("o2-07-last-step-pays", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A line of energy from left to right with four levels and dashed hills between them: two esters and ethoxide, the enolate, the four-bonded middle state, and the 3-oxo ester with ethoxide. These heights are dashed and have no numbers. Then a full line goes far down to the enolate of the product and ethanol: minus 30 kJ/mol.")
def pays(c):
    page(c, FULL, H)
    c.path([(0.35, 0.5), (0.35, 5.85)], color="ink", width=0.9, arrow="->")
    say(c, 0.55, 5.85, "energy", "mutedtext", "right")
    ways = [(0.7, 3.0), (2.3, 3.0), (3.0, 4.7), (3.7, 4.1), (4.6, 4.1), (5.3, 5.2), (6.0, 4.4), (6.9, 4.4), (7.6, 5.1), (8.3, 3.55), (10.1, 3.55)]
    c.path(smooth(ways), color="muted", width=1.2, dash="dashed")
    c.path(smooth([(10.1, 3.55), (11.6, 0.95), (13.2, 0.95)]), color="ink", width=2.0)
    c.path([(12.6, 3.55), (12.6, 1.03)], color=CENTRE, width=1.6, arrow="->")
    c.segment((10.1, 3.55), (13.2, 3.55), color="light", width=0.8, dash="dashed")
    say(c, 12.4, 2.4, "30 kJ/mol", CENTRE, "left")
    say(c, 1.5, 2.65, "two esters")
    say(c, 1.5, 2.2, "and ethoxide")
    say(c, 4.15, 3.75, "enolate")
    say(c, 6.45, 4.05, "O$^-$ and OEt")
    say(c, 6.45, 3.6, "on one carbon")
    say(c, 9.2, 3.2, "3-oxo ester")
    say(c, 9.2, 2.75, "and ethoxide")
    say(c, 10.9, 0.95, "its enolate and ethanol", pos="left")
    say(c, 11.75, 3.9, "the last step", CENTRE)
