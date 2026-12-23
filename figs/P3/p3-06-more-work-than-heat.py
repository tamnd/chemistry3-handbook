"""P3, Chapter 6, fig:gib-more-work-than-heat. What goes into the best cell and what comes out, for carbon and for hydrogen."""

from _p3_06 import BIG, GREY, HEAT, STOCK, WORK, ce, flow, lines, page, say, tint

from chb.figlib import FULL, figure

H = 2.9
CO, ROOM, OUT = 110.52, 26.64, 137.17                                 # kJ/mol: enthalpy, T times the entropy, Gibbs energy
H2, LOST = 285.83, 48.69
assert abs(CO + ROOM - OUT) < 0.02
assert round(H2 - LOST, 2) == 237.14


@figure("p3-06-more-work-than-heat", size=(FULL, H), kind="graph",
        alt="Two best cells as bars, in and out. Carbon to carbon monoxide: 110.5 kilojoules from the carbon and 26.6 as heat from the room go in, 137.2 come out as work. Hydrogen to water: 285.8 from the "
            "hydrogen go in, 237.1 come out as work and 48.7 as heat to the room.")
def account(c):
    page(c, FULL, H)
    y0, k, w = 0.75, 0.0175, 1.75
    for x, title, ins, outs in ((1.1, ce("C + 1/2 O2 -> CO"), ((CO, GREY, "from the carbon"), (ROOM, HEAT, "heat from the room")), ((OUT, WORK, "work"),)),
                                (8.0, ce("H2 + 1/2 O2 -> H2O(l)"), ((H2, GREY, "from the hydrogen"),), ((H2 - LOST, WORK, "work"), (LOST, HEAT, "heat to the room")))):
        for a, parts, under in ((x, ins, "in"), (x + 3.6, outs, "out")):
            y = y0
            for v, col, words in parts:
                c.polygon([(a - w / 2, y), (a + w / 2, y), (a + w / 2, y + k * v), (a - w / 2, y + k * v)], fill=tint(col, 0.55), color=col, width=0.9)
                say(c, a, y + k * v / 2, f"{v:.1f}")
                if col == HEAT:
                    lines(c, a + (0 if under == "in" else w / 2 + 0.1), y + k * v + 0.25 if under == "in" else y + k * v / 2, [words], HEAT, pos="center" if under == "in" else "right", gap=0)
                y += k * v
            say(c, a, y0, under, pos="below", gap=3)
        c.segment((x - 0.95, y0), (x + 4.55, y0), color=STOCK, width=0.9)
        flow(c, (x + 1.05, 1.6), (x + 2.55, 1.6), 1, 1, STOCK, 0.1)
        say(c, x + 1.8, 6.95, title, size="large")
    say(c, 1.1, 1.05, "carbon", size="footnotesize")
    say(c, 8.0, 1.05, "hydrogen", size="footnotesize")
    say(c, 4.7, 1.05, "work", WORK)
    say(c, 11.6, 1.05, "work", WORK)
    assert 8.0 + 4.55 < BIG
