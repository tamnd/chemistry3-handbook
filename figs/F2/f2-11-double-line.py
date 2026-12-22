"""F2, Chapter 11, fig:air-double-line. The parts of a double line, as an idea and not as a plan to build one."""

from _f2_11_line import FILL, bubbler, dewar, end, gas_bottle, pipe, pump, station, trap
from _f2_label import number

from chb.figlib import FULL, figure


@figure("f2-11-double-line", size=(FULL, 3.15), kind="drawing",
        alt="A double line. On the left a gas bottle (1) feeds the lower of two long tubes (2). The upper tube (3) goes on the right through a cold trap (6) in a vessel to a pump (7). "
            "Below the tubes hang three flasks (5), each with one tap (4). The first flask is joined to the gas, the second to nothing, the third to the vacuum. "
            "At the left end of the gas tube hangs a bubbler (8), and bubbles leave it.")
def line(c):
    c.view(0, 13.4, 0, 7.97)
    low, high = 6.0, 7.0
    gas, vac = FILL["gas"], FILL["vacuum"]
    gas_bottle(c, 0.85, 0.35, chain=2.4)
    pipe(c, [(1.51, 4.15), (1.95, 4.15), (1.95, low), (10.0, low)], fill=gas)
    pipe(c, [(3.4, high), (11.05, high), (11.05, 5.2)], fill=vac)
    pipe(c, [(3.1, low), (3.1, 4.6)], fill=gas)
    pipe(c, [(1.95, low), (10.0, low)], fill=gas)
    bubbler(c, 3.1, 3.05, s=0.95)
    for x, state, inside in ((5.0, "gas", "gas"), (7.05, "off", "gas"), (9.1, "vacuum", "vacuum")):
        station(c, x, state, low, high, 4.45, flask=1.0, inside=inside)
    pipe(c, [(4.0, low), (10.0, low)], fill=gas)
    pipe(c, [(4.0, high), (10.2, high)], fill=vac)
    for x, state in ((5.0, "gas"), (7.05, "off"), (9.1, "vacuum")):          # the short tube to the vacuum passes in front
        pipe(c, [(x + 0.5, 5.3), (x + 0.5, high - 0.13)], fill=vac if state == "vacuum" else "white", w=7.0)
    dewar(c, 11.05, 2.35, h=2.1, level=1.75)
    trap(c, 11.05, 2.75, 5.0)
    pipe(c, [(11.05, 5.6), (11.05, 3.5)], fill=vac, w=5.6)
    pipe(c, [(11.41, 4.8), (12.55, 4.8), (12.55, 1.42)], fill=vac, w=6.0)
    pump(c, 12.3, 0.35)
    end(c, (3.4, high))
    end(c, (10.0, low))
    for n, p in ((1, (0.3, 5.0)), (2, (2.5, 5.6)), (3, (3.0, high)), (4, (4.3, 4.45)), (5, (4.05, 1.55)), (6, (10.0, 3.3)), (7, (11.05, 0.85)), (8, (2.3, 3.4))):
        number(c, p, n)
    c.text((5.0, 0.55), r"\strut gas", gap=0)
    c.text((7.05, 0.55), r"\strut closed", gap=0)
    c.text((9.1, 0.55), r"\strut vacuum", gap=0)
