"""B2, Chapter 11, fig:mtc-threshold. What 14 teeth can pay, against the step in pH."""

from _b2_11 import COST, GREY, LABEL, MV25, TURN, F, Plot, page, say
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-yield-against-ph", size=(FULL, H), kind="graph",
        alt="A straight line from the origin: what fourteen teeth can pay for a mole of ATP goes up by 26.6 kilojoules per mole for each unit of pH. "
            "A grey line lies at 50, and the two meet at 1.9 units. Left of this point is a pale stripe with the words no ATP. At 4 units, the step "
            "of the acid bath, the line has reached 107.")
def draw(c):
    page(c, FULL, H)
    slope = 14 / 3 * F * MV25 / 1000
    p = Plot(c, (1.6, 1.4, 12.6, 6.7), (0, 5), (0, 140))
    p.axes(range(0, 6), range(0, 141, 20), "step in pH between the two waters", "kJ for a mole of ATP", grid=True)
    edge = COST / slope
    p.room(0, edge, GREY, 0.86)
    p.level(COST, width=1.4)
    p.points((0, 5), (0, 5 * slope), TURN, 2.2)
    c.circle(p.at(edge, COST), 0.13, fill="white", color=LABEL, width=1.8)
    say(c, p.u(edge) + 0.2, p.v(COST) - 0.38, f"it begins at {edge:.1f}", "right", LABEL)
    c.circle(p.at(4, 4 * slope), 0.13, fill=TURN, color=TURN)
    say(c, p.u(4) - 0.25, p.v(4 * slope) + 0.32, f"the acid bath: {4 * slope:.0f}", "left", TURN)
    say(c, p.u(edge / 2), p.v(120), "no ATP", color=GREY)
    say(c, p.u(4.95), p.v(COST) + 0.27, "the price of ATP: 50", "left", GREY)
