"""S14, Chapter 9, fig:gec-halogens-climb. Where the four halogens are a solid, a liquid and a gas."""

from _s14 import page
from _s14_09 import COLD, HOT, celsius, deg

from chb.figlib import FULL, figure, tint

LOW, HIGH, ROOM = -250, 250, 20
# The melting points: fluorine 55.2 K and chlorine 172.2 K (linstrom2026), bromine and iodine from robie1995.
MELT = {"fluorine": 55.2 - 273.15, "chlorine": 172.2 - 273.15, "bromine": -7.2, "iodine": 113.6}
FOUR = (("fluorine", "F$_2$", 18), ("chlorine", "Cl$_2$", 34), ("bromine", "Br$_2$", 70), ("iodine", "I$_2$", 106))
STATES = (("solid", "#475569", 0.45), ("liquid", COLD, 0.6), ("gas", HOT, 0.86))


@figure("s14-09-halogens-climb", size=(FULL, 2.75), kind="graph",
        alt="Four bars on a scale of temperature from -250 to 250 °C, with parts for solid, liquid and gas. Fluorine melts at -218 and boils at -188 °C, chlorine at -101 "
            "and -34, bromine at -7 and 59, iodine at 114 and 185. A line at 20 °C passes through gas, gas, liquid and solid.")
def halogens(c):
    page(c, FULL, 2.75)
    at = lambda t: 2.5 + (t - LOW) * 10.4 / (HIGH - LOW)  # noqa: E731
    for k, (name, colour, tone) in enumerate(STATES):
        x = 3.0 + 2.4 * k
        c.polygon([(x, 6.35), (x + 0.6, 6.35), (x + 0.6, 6.7), (x, 6.7)], fill=tint(colour, tone), color=colour, width=0.8)
        c.text((x + 0.75, 6.52), name, pos="right", gap=0, size="small")
    room = ["gas", "gas", "liquid", "solid"]
    for k, (name, formula, electrons) in enumerate(FOUR):
        y = 5.0 - 1.15 * k
        edges = (LOW, MELT[name], celsius(name), HIGH)
        assert [s for (s, *_), a, b in zip(STATES, edges, edges[1:], strict=False) if a < ROOM < b] == [room[k]]
        for (_, colour, tone), a, b in zip(STATES, edges, edges[1:], strict=False):
            c.polygon([(at(a), y - 0.24), (at(b), y - 0.24), (at(b), y + 0.24), (at(a), y + 0.24)], fill=tint(colour, tone), color=colour, width=0.8)
        c.text((at(edges[1]) + 0.12, y + 0.47), deg(edges[1], False), pos="left", gap=0, size="footnotesize")
        c.text((at(edges[2]) - 0.12, y + 0.47), deg(edges[2], False), pos="right", gap=0, size="footnotesize")
        c.text((0.2, y + 0.18), f"{name}, {formula}", pos="right", gap=0, size="small")
        c.text((0.2, y - 0.24), f"{electrons} electrons", pos="right", gap=0, size="footnotesize", color="muted")
    c.segment((at(LOW), 0.95), (at(HIGH), 0.95), width=0.9)
    for t in range(-200, 201, 100):
        c.segment((at(t), 0.95), (at(t), 0.83), width=0.9)
        c.text((at(t), 0.55), deg(t), size="footnotesize")
    c.segment((at(ROOM), 0.95), (at(ROOM), 5.75), color="ink", width=1.4, dash="dashed")
    c.text((at(ROOM), 5.95), "a room", size="small")
